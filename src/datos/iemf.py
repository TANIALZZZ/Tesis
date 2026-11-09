"""
Extracción y preparación del Índice de Estrés de los Mercados Financieros (IEMF)
publicado por el Banco de México.

Contexto
--------
El IEMF es un indicador de **frecuencia semanal**, calculado por Banxico mediante
componentes principales sobre 36 variables estandarizadas y escalado a [0, 1].
No existe (al momento de escribir esto) una serie documentada del IEMF en el SIE;
los datos numéricos se publican como **tablas HTML complementarias** a las gráficas
de los Reportes de Estabilidad Financiera (REF), por ejemplo:

    https://www.banxico.org.mx/apps/ref/2022/g-iemf-a-1.html

Como el periodo es largo, Banxico parte la serie en varias tablas (p. ej. tres
tablas por subperiodo). Este módulo:

1. Lee esas tablas (URL o archivo HTML/CSV/XLSX guardado localmente).
2. Detecta automáticamente la columna de fecha y la del índice.
3. Une los subperiodos, elimina duplicados y valida el rango [0, 1].
4. Agrega la serie semanal a frecuencia mensual (promedio, fin de mes o máximo).
5. Ofrece una función de validación por comportamiento IEF-Mx vs IEMF
   (correlaciones en niveles y diferencias + coincidencia de episodios).

Advertencia metodológica (vintages)
-----------------------------------
Banxico re-estima el PCA en cada REF, por lo que los valores históricos del IEMF
**cambian entre reportes**. Nunca mezcle tablas de reportes distintos: use todas
las tablas de UN solo REF (el más reciente que cubra 2005-2024) y registre su fecha
como "vintage" en la tesis.

Uso por línea de comandos
-------------------------
    python -m src.datos.iemf --fuente URL1 URL2 URL3 --vintage 2025-12 \
        --salida data/raw/iemf_semanal.csv --salida-mensual data/processed/iemf_mensual.csv
"""

from __future__ import annotations

import argparse
import logging
import re
from dataclasses import dataclass
from io import StringIO
from pathlib import Path
from typing import Iterable, Literal

import numpy as np
import pandas as pd

log = logging.getLogger(__name__)

USER_AGENT = "Mozilla/5.0 (tesis-academica; extraccion IEMF)"
SIE_URL = "https://www.banxico.org.mx/SieAPIRest/service/v1/series/{serie}/datos/{ini}/{fin}"

_MESES_ES = {
    "ene": "01", "feb": "02", "mar": "03", "abr": "04", "may": "05", "jun": "06",
    "jul": "07", "ago": "08", "sep": "09", "sept": "09", "oct": "10", "nov": "11",
    "dic": "12",
}


# --------------------------------------------------------------------------- #
# Lectura de fuentes
# --------------------------------------------------------------------------- #
def _leer_html(fuente: str, timeout: int = 60) -> list[pd.DataFrame]:
    """Devuelve todas las tablas <table> de una URL o archivo HTML."""
    if re.match(r"^https?://", fuente):
        import requests

        resp = requests.get(fuente, headers={"User-Agent": USER_AGENT}, timeout=timeout)
        resp.raise_for_status()
        resp.encoding = resp.apparent_encoding or "utf-8"
        html = resp.text
    else:
        html = Path(fuente).read_text(encoding="utf-8", errors="replace")
    # decimal/thousands: Banxico usa punto decimal en las tablas web.
    return pd.read_html(StringIO(html), decimal=".", thousands=",")


def _leer_fuente(fuente: str) -> list[pd.DataFrame]:
    suf = Path(fuente.split("?")[0]).suffix.lower()
    if suf in {".csv", ".txt"}:
        return [pd.read_csv(fuente)]
    if suf in {".xlsx", ".xls"}:
        return list(pd.read_excel(fuente, sheet_name=None).values())
    return _leer_html(fuente)


def _parsear_fecha(s: pd.Series) -> pd.Series:
    """Convierte fechas en formatos típicos de Banxico (dd/mm/aaaa, 'ene-2005', ISO)."""
    txt = s.astype(str).str.strip().str.lower()

    def _mes_es(x: str) -> str:
        # Ej.: '07-ene-2005', 'ene 2005', 'sep.-08', '15/sept/2010'
        m = re.match(r"^(\d{1,2})?[\s\-/]*([a-z]{3,4})\.?[\s\-/]*(\d{2,4})$", x)
        if not m:
            return x
        mes = _MESES_ES.get(m.group(2)) or _MESES_ES.get(m.group(2)[:3])
        if mes is None:
            return x
        anio = m.group(3) if len(m.group(3)) == 4 else "20" + m.group(3)
        return f"{anio}-{mes}-{(m.group(1) or '01').zfill(2)}"

    txt = txt.map(_mes_es)
    iso = txt.str.match(r"^\d{4}-\d{2}-\d{2}")
    out = pd.Series(pd.NaT, index=s.index, dtype="datetime64[ns]")
    out[iso] = pd.to_datetime(txt[iso].str[:10], format="%Y-%m-%d", errors="coerce")
    resto = txt[~iso]
    dmy = pd.to_datetime(resto, format="%d/%m/%Y", errors="coerce")
    falt = dmy.isna() & resto.str.contains(r"\d", regex=True)
    if falt.any():
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            dmy[falt] = pd.to_datetime(resto[falt], dayfirst=True, errors="coerce")
    out[~iso] = dmy
    return out


def _normalizar_tabla(df: pd.DataFrame) -> pd.Series | None:
    """
    Extrae (fecha -> IEMF) de una tabla. Devuelve None si la tabla no parece
    contener la serie (p. ej. tablas de navegación o notas).
    """
    if df.empty or df.shape[1] < 2:
        return None
    df = df.copy()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [" ".join(map(str, c)).strip() for c in df.columns]
    df.columns = [str(c).strip() for c in df.columns]

    # Columna de fecha: la que mejor se parsea como fecha.
    mejor_col, mejor_tasa, fechas = None, 0.0, None
    for c in df.columns:
        f = _parsear_fecha(df[c])
        tasa = f.notna().mean()
        if tasa > mejor_tasa:
            mejor_col, mejor_tasa, fechas = c, tasa, f
    if mejor_col is None or mejor_tasa < 0.8:
        return None

    # Columna del índice: preferir nombre con 'iemf'/'índice'/'estrés'; si no, 1a numérica.
    candidatas = [c for c in df.columns if c != mejor_col]
    num = {c: pd.to_numeric(df[c].astype(str).str.replace(",", "", regex=False),
                            errors="coerce") for c in candidatas}
    num = {c: v for c, v in num.items() if v.notna().mean() >= 0.8}
    if not num:
        return None
    patron = re.compile(r"iemf|[íi]ndice|estr[ée]s", re.IGNORECASE)
    preferidas = [c for c in num if patron.search(c)]
    col_val = preferidas[0] if preferidas else next(iter(num))
    if len(num) > 1:
        log.info("Tabla con varias columnas numéricas %s; se usa '%s'.", list(num), col_val)

    s = pd.Series(num[col_val].to_numpy(), index=pd.DatetimeIndex(fechas), name="iemf")
    return s[s.index.notna() & s.notna()]


def extraer_iemf(fuentes: Iterable[str]) -> pd.Series:
    """
    Lee una o varias fuentes (URLs de tablas del REF, HTML/CSV/XLSX locales) y
    devuelve la serie semanal del IEMF ordenada y sin duplicados.

    Parameters
    ----------
    fuentes : iterable de str
        Todas deben provenir del MISMO Reporte de Estabilidad Financiera.

    Returns
    -------
    pd.Series
        Índice DatetimeIndex (semanal), valores en [0, 1], nombre 'iemf'.
    """
    partes: list[pd.Series] = []
    for f in fuentes:
        tablas = _leer_fuente(f)
        encontradas = [s for s in map(_normalizar_tabla, tablas) if s is not None and len(s)]
        if not encontradas:
            raise ValueError(f"No se encontró una tabla fecha/IEMF en: {f}")
        log.info("%s: %d tabla(s) útiles, %d observaciones.", f,
                 len(encontradas), sum(map(len, encontradas)))
        partes.extend(encontradas)

    s = pd.concat(partes).sort_index()
    dup = s.index.duplicated(keep="last")
    if dup.any():
        # Traslapes entre tablas complementarias: deben coincidir; si no, avisar.
        d = s[s.index.duplicated(keep=False)].groupby(level=0).agg(["min", "max"])
        if (d["max"] - d["min"]).abs().max() > 1e-6:
            log.warning("Fechas traslapadas con valores distintos; ¿tablas de vintages diferentes?")
        s = s[~dup]
    validar_serie(s)
    return s.rename("iemf")


def descargar_sie(serie: str, token: str, inicio: str = "2005-01-01",
                  fin: str = "2024-12-31") -> pd.Series:
    """
    Descarga una serie del SIE (API REST v1). Útil si identifica en el catálogo del
    SIE una serie del IEMF o para las variables del IEF-Mx. Token gratuito en:
    https://www.banxico.org.mx/SieAPIRest/service/v1/token
    """
    import requests

    url = SIE_URL.format(serie=serie, ini=inicio, fin=fin)
    r = requests.get(url, headers={"Bmx-Token": token, "Accept": "application/json"},
                     timeout=60)
    r.raise_for_status()
    datos = r.json()["bmx"]["series"][0]["datos"]
    df = pd.DataFrame(datos)
    idx = pd.to_datetime(df["fecha"], format="%d/%m/%Y")
    val = pd.to_numeric(df["dato"].str.replace(",", "", regex=False), errors="coerce")
    return pd.Series(val.to_numpy(), index=idx, name=serie).dropna().sort_index()


# --------------------------------------------------------------------------- #
# Control de calidad y transformación
# --------------------------------------------------------------------------- #
def validar_serie(s: pd.Series, tol: float = 1e-6) -> None:
    """Chequeos mínimos de integridad. Lanza ValueError si algo es inconsistente."""
    if s.empty:
        raise ValueError("Serie vacía.")
    if not s.index.is_monotonic_increasing:
        raise ValueError("Índice de fechas no ordenado.")
    if (s < -tol).any() or (s > 1 + tol).any():
        raise ValueError(
            f"Valores fuera de [0,1] (min={s.min():.4f}, max={s.max():.4f}): "
            "revise que se tomó la columna correcta."
        )
    gaps = s.index.to_series().diff().dt.days.dropna()
    if (gaps > 14).any():
        log.warning("Huecos > 2 semanas en: %s", list(gaps[gaps > 14].index.date)[:10])


MetodoMensual = Literal["promedio", "fin_de_mes", "maximo"]


def a_mensual(s: pd.Series, metodo: MetodoMensual = "promedio") -> pd.Series:
    """
    Agrega la serie semanal a mensual (índice = último día del mes).

    - 'promedio'  : media de las observaciones del mes (recomendado si las variables
                    del IEF-Mx también son promedios mensuales).
    - 'fin_de_mes': última observación del mes (consistente con variables a cierre).
    - 'maximo'    : pico de estrés del mes (útil como robustez para episodios).

    Use el MISMO criterio de agregación que en el IEF-Mx; si no, la correlación de
    validación queda sesgada por el desfase intra-mes.
    """
    r = s.resample("ME")
    out = {"promedio": r.mean, "fin_de_mes": r.last, "maximo": r.max}[metodo]()
    return out.rename(f"iemf_{metodo}")


# --------------------------------------------------------------------------- #
# Validación por comportamiento IEF-Mx vs IEMF
# --------------------------------------------------------------------------- #
@dataclass
class ResultadoValidacion:
    n: int
    pearson_niveles: float
    spearman_niveles: float
    pearson_diferencias: float
    cuantil_episodio: float
    tasa_acierto_episodios: float  # P(IEF en episodio | IEMF en episodio)
    falsas_alarmas: float          # P(IEF en episodio | IEMF NO en episodio)
    kappa_cohen: float

    def to_frame(self) -> pd.DataFrame:
        return pd.DataFrame([self.__dict__]).T.rename(columns={0: "valor"})


def validar_contra_iemf(ief: pd.Series, iemf: pd.Series,
                        cuantil: float = 0.90) -> ResultadoValidacion:
    """
    Compara el IEF-Mx con el IEMF (ambos mensuales, mismo criterio de agregación).

    Se reportan correlaciones en niveles y en primeras diferencias: dos índices
    persistentes pueden correlacionar en niveles sólo por tendencia común
    (correlación espuria), por lo que la correlación en diferencias es la prueba
    más exigente. Los episodios se definen como observaciones por encima del
    cuantil `cuantil` de cada índice (umbral calculado sobre la muestra completa;
    esto es aceptable porque es validación descriptiva, NO un insumo predictivo).

    Kappa de Cohen:
        kappa = (p_o - p_e) / (1 - p_e)
    donde p_o es el acuerdo observado y p_e el acuerdo esperado por azar.
    """
    df = pd.concat({"ief": ief, "iemf": iemf}, axis=1).dropna()
    if len(df) < 24:
        raise ValueError(f"Sólo {len(df)} meses en común; revise fechas/frecuencias.")
    d = df.diff().dropna()

    e_ief = df["ief"] > df["ief"].quantile(cuantil)
    e_iemf = df["iemf"] > df["iemf"].quantile(cuantil)
    p_o = (e_ief == e_iemf).mean()
    p_e = e_ief.mean() * e_iemf.mean() + (1 - e_ief.mean()) * (1 - e_iemf.mean())
    kappa = (p_o - p_e) / (1 - p_e) if p_e < 1 else np.nan

    return ResultadoValidacion(
        n=len(df),
        pearson_niveles=df["ief"].corr(df["iemf"]),
        spearman_niveles=df["ief"].rank().corr(df["iemf"].rank()),  # sin scipy
        pearson_diferencias=d["ief"].corr(d["iemf"]),
        cuantil_episodio=cuantil,
        tasa_acierto_episodios=e_ief[e_iemf].mean(),
        falsas_alarmas=e_ief[~e_iemf].mean(),
        kappa_cohen=kappa,
    )


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description="Extrae el IEMF de Banxico (tablas del REF).")
    p.add_argument("--fuente", nargs="+", required=True,
                   help="URLs o archivos (HTML/CSV/XLSX) de las tablas de UN mismo REF.")
    p.add_argument("--vintage", required=True,
                   help="Fecha del REF de donde salen los datos, p. ej. 2025-12.")
    p.add_argument("--salida", default="data/raw/iemf_semanal.csv")
    p.add_argument("--salida-mensual", default="data/processed/iemf_mensual.csv")
    p.add_argument("--inicio", default="2005-01-01")
    p.add_argument("--fin", default="2024-12-31")
    a = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    s = extraer_iemf(a.fuente)
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    s.to_frame().assign(vintage=a.vintage).to_csv(a.salida, index_label="fecha")

    s_rec = s.loc[a.inicio:a.fin]
    mensual = pd.concat([a_mensual(s_rec, m) for m in ("promedio", "fin_de_mes", "maximo")],
                        axis=1)
    Path(a.salida_mensual).parent.mkdir(parents=True, exist_ok=True)
    mensual.assign(vintage=a.vintage).to_csv(a.salida_mensual, index_label="fecha")
    log.info("Semanal: %d obs (%s a %s). Mensual: %d meses.",
             len(s), s.index.min().date(), s.index.max().date(), len(mensual))


if __name__ == "__main__":
    main()
