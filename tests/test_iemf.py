"""Pruebas del extractor del IEMF con tablas sintéticas tipo REF (sin red)."""
import numpy as np
import pandas as pd
import pytest

from src.datos.iemf import _parsear_fecha, a_mensual, extraer_iemf, validar_contra_iemf


def _html(fechas, valores, fmt="%d/%m/%Y", col="IEMF"):
    filas = "".join(f"<tr><td>{f.strftime(fmt)}</td><td>{v:.4f}</td></tr>"
                    for f, v in zip(fechas, valores))
    return (f"<html><body><table><tr><td>menu</td></tr></table>"
            f"<table><thead><tr><th>Fecha</th><th>{col}</th></tr></thead>"
            f"<tbody>{filas}</tbody></table></body></html>")


@pytest.fixture
def serie():
    rng = np.random.default_rng(0)
    f = pd.date_range("2005-01-07", "2024-12-27", freq="W-FRI")
    v = np.clip(0.3 + np.cumsum(rng.normal(0, 0.01, len(f))), 0, 1)
    return pd.Series(v, index=f)


def test_extraer_tres_tablas_con_traslape(tmp_path, serie):
    cortes = [(0, 400), (395, 800), (795, len(serie))]  # traslapes como en el REF
    rutas = []
    for i, (a, b) in enumerate(cortes):
        p = tmp_path / f"t{i}.html"
        p.write_text(_html(serie.index[a:b], serie.values[a:b]), encoding="utf-8")
        rutas.append(str(p))
    s = extraer_iemf(rutas)
    assert len(s) == len(serie)
    assert s.index.is_unique and s.index.is_monotonic_increasing
    np.testing.assert_allclose(s.values, serie.round(4).values)


def test_fuera_de_rango_falla(tmp_path, serie):
    p = tmp_path / "t.html"
    p.write_text(_html(serie.index[:50], serie.values[:50] * 100), encoding="utf-8")
    with pytest.raises(ValueError, match=r"\[0,1\]"):
        extraer_iemf([str(p)])


def test_fechas_espanol():
    f = _parsear_fecha(pd.Series(["07-ene-2005", "sep 2008", "15/10/2010", "2020-03-20"]))
    assert list(f.dt.strftime("%Y-%m-%d")) == ["2005-01-07", "2008-09-01",
                                               "2010-10-15", "2020-03-20"]


def test_mensual_y_validacion(serie):
    m = a_mensual(serie, "promedio")
    assert len(m) == 240 and m.index.freqstr == "ME"
    ief = m + np.random.default_rng(1).normal(0, 0.01, len(m))
    r = validar_contra_iemf(ief, m)
    assert r.n == 240 and r.pearson_niveles > 0.9 and r.kappa_cohen > 0.5
