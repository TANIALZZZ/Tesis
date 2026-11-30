# Capítulo 2. Marco Teórico

> **Borrador v1** — elaborado a partir de `Indice Marco Teorico.docx`, del protocolo (`Entregable- Protocolo Tesis.docx.md`) y de los criterios de `Contexto.md`.
>
> **Convenciones del borrador**
> - Los recuadros **«Nota del revisor»** son observaciones críticas (lo que un sinodal preguntaría). No forman parte del texto final; se eliminan o se resuelven antes de entregar.
> - Las marcas **[verificar]** señalan datos que deben contrastarse con la fuente primaria (en particular, cifras y detalles metodológicos de Banxico) antes de la versión final.
> - Se reordenó la numeración del índice original, que tenía dos secciones 2.4 y una 2.6 que mezclaba interpretabilidad con evaluación de pronósticos. La correspondencia se detalla al final del documento.

---

## Notación general

A lo largo del capítulo se emplea la siguiente notación:

| Símbolo | Significado |
| :--- | :--- |
| $t = 1, \dots, T$ | Índice temporal mensual ($T \approx 240$, enero 2005 – diciembre 2024) |
| $x_{i,t}$ | Variable de mercado $i$ en el mes $t$, con $i = 1, \dots, N$ |
| $\mathbf{z}_t \in \mathbb{R}^N$ | Vector de variables estandarizadas en $t$ |
| $S_t$ | Índice de estrés financiero (IEF-Mx o IEMF) en $t$ |
| $h \in \{3, 6\}$ | Horizonte de pronóstico en meses |
| $\hat{S}_{t+h \mid t}$ | Pronóstico de $S_{t+h}$ con información disponible en $t$ |
| $\mathcal{F}_t$ | Conjunto de información disponible al cierre de $t$ |
| $e_{t+h} = S_{t+h} - \hat{S}_{t+h \mid t}$ | Error de pronóstico a horizonte $h$ |
| $L$ | Operador de rezago, $L^k y_t = y_{t-k}$ |

---

## 2.1 El estrés financiero y la estabilidad financiera

### 2.1.1 Definición económica de estrés, contagio e incertidumbre sistémica

**Estrés financiero.** No hay una definición única, pero la literatura coincide en un núcleo común. Illing y Liu (2006) definen el estrés financiero como la *fuerza ejercida sobre los agentes económicos por la incertidumbre y por cambios en las expectativas de pérdida en los mercados y las instituciones financieras*. Para ellos es una variable continua: el estrés extremo es lo que se denomina crisis. Hakkio y Keeton (2009) lo caracterizan como una *interrupción del funcionamiento normal de los mercados financieros* y le atribuyen cinco rasgos observables:

1. aumento de la incertidumbre sobre el valor fundamental de los activos;
2. aumento de la incertidumbre sobre el comportamiento de otros inversionistas;
3. mayor asimetría de información entre prestamistas y prestatarios;
4. menor disposición a mantener activos riesgosos (*flight to quality*);
5. menor disposición a mantener activos ilíquidos (*flight to liquidity*).

Cada rasgo deja una huella medible. Hay mayor volatilidad implícita y realizada, se amplían los diferenciales de crédito y de liquidez (*spreads* entre instrumentos de distinto riesgo o liquidez), cae el precio de los activos riesgosos, se deprecia la moneda en economías emergentes y aumenta la correlación entre mercados. En esa huella se apoyan los índices de estrés (sección 2.1.2).

**Incertidumbre sistémica.** Conviene distinguir entre *riesgo*, en el que la distribución de los resultados es conocida, e *incertidumbre*, en la que esa distribución misma es desconocida (Knight, 1921). Los choques de incertidumbre tienen efectos reales: elevan el valor de esperar y deprimen la inversión y el empleo (Bloom, 2009). La incertidumbre es *sistémica* cuando no afecta a un activo o a una institución aislada, sino a la valuación del conjunto del sistema. En esos casos los agentes revisan simultáneamente sus expectativas sobre muchos mercados, y eso explica por qué el estrés se manifiesta como un movimiento común.

**Contagio.** Forbes y Rigobon (2002) definen el contagio como un *aumento significativo de los vínculos entre mercados después de un choque en un país o grupo de países*. Lo distinguen de la *interdependencia*, que son vínculos elevados en todo momento. La distinción tiene un problema estadístico: la correlación incondicional se sesga al alza en periodos de alta volatilidad, así que comparar correlaciones entre periodos tranquilos y de crisis exagera el contagio si no se corrige la heterocedasticidad. Los canales teóricos son de tres tipos:

- **Fundamentales:** comercio, exposición común a un acreedor.
- **Financieros:** espirales de liquidez y de fondeo (Brunnermeier y Pedersen, 2009), redes de exposiciones interbancarias (Allen y Gale, 2000).
- **Informacionales:** reevaluación de riesgo de mercados percibidos como similares.

En economías emergentes como México, buena parte del estrés es *importado*: Balakrishnan, Danninger, Elekdag y Tytell (2011) documentan que el estrés de economías avanzadas se transmite con rapidez a las emergentes, con mayor intensidad en aquellas con vínculos financieros más profundos.

**Estrés, riesgo sistémico y crisis: tres conceptos distintos.** El estrés es frecuente que se confunda con dos conceptos vecinos, y el capítulo los usa con significados diferentes:

| Concepto | Naturaleza | Horizonte | Ejemplo de medición |
| :--- | :--- | :--- | :--- |
| **Riesgo sistémico** | Probabilidad o vulnerabilidad *ex ante* de que una perturbación afecte la provisión de servicios financieros con consecuencias graves para la economía real (IMF, BIS y FSB, 2009; De Bandt y Hartmann, 2000) | Prospectivo | Brechas de crédito/PIB, apalancamiento, medidas de interconexión |
| **Estrés financiero** | Tensión *contemporánea* observada en los mercados; variable continua | Presente | Índices de estrés (FSI), IEMF |
| **Crisis financiera** | Evento discreto y extremo: quiebras, intervenciones públicas, pérdidas severas (Laeven y Valencia, 2013) | *Ex post* | Bases de datos de crisis (variable binaria) |

En términos sencillos, el riesgo sistémico es la *vulnerabilidad acumulada*, el estrés es la *materialización contemporánea* de tensiones, y la crisis es el *extremo* de esa materialización cuando los mecanismos de mercado dejan de funcionar. En esta tesis la variable objetivo es el estrés: una variable continua y observable cada mes. No es una variable binaria de crisis, que en México tendría muy pocos eventos para estimar un modelo.

> **Nota del revisor.** Un sinodal preguntará por qué pronosticar el *nivel* del estrés y no la *ocurrencia* de episodios de estrés. Conviene responderlo aquí. Con 240 observaciones mensuales y dos o tres episodios graves, un enfoque de clasificación tendría muy pocos eventos positivos, y la variable continua aprovecha toda la información de la serie. Aun así, es recomendable reportar como métrica complementaria la capacidad de los pronósticos para anticipar el cruce de un umbral (sección 2.7).

### 2.1.2 Los índices de estrés financiero (FSI) como herramientas de agregación de información

Un índice de estrés financiero (FSI, por sus siglas en inglés) resume en un escalar $S_t$ la información de $N$ indicadores de tensión $\{x_{i,t}\}_{i=1}^N$ que provienen de distintos segmentos del sistema financiero. Después de la crisis de 2007–2009, los bancos centrales y los organismos internacionales adoptaron ampliamente estos índices (Kliesen, Owyang y Vermann, 2012). Los más conocidos son:

- **Índice de Canadá:** Illing y Liu (2006).
- **KCFSI** de la Reserva Federal de Kansas City: Hakkio y Keeton (2009).
- **STLFSI** de la Reserva Federal de San Luis.
- **CISS** del Banco Central Europeo: Holló, Kremer y Lo Duca (2012).
- **Índices del FMI** para economías avanzadas y emergentes: Cardarelli, Elekdag y Lall (2011); Balakrishnan et al. (2011).

**Paso 1: transformación y estandarización.** Cada variable se orienta de modo que valores más altos signifiquen más estrés. Después se estandariza:

$$
z_{i,t} = \frac{x_{i,t} - \bar{x}_i}{s_i}, \qquad \bar{x}_i = \frac{1}{T}\sum_{t=1}^{T} x_{i,t}, \quad s_i = \sqrt{\frac{1}{T-1}\sum_{t=1}^{T}(x_{i,t}-\bar{x}_i)^2}.
$$

Una alternativa más robusta ante colas pesadas es la transformación por función de distribución empírica (Holló et al., 2012), que mapea cada variable a su rango relativo:

$$
z_{i,t} = \hat{F}_i(x_{i,t}) = \frac{\operatorname{rango}(x_{i,t})}{T} \in (0, 1].
$$

**Paso 2: agregación.** Los métodos de agregación más comunes son:

1. **Ponderación igual (*variance-equal weighting*):** $S_t = \frac{1}{N}\sum_i z_{i,t}$. Es transparente, pero trata igual a variables redundantes y a variables informativas.
2. **Ponderación por importancia económica**, por ejemplo por el tamaño de cada mercado o por el efecto estimado sobre la actividad real.
3. **Componentes principales (PCA):** $S_t$ es la primera componente principal, es decir, la combinación lineal que explica la mayor varianza común (detalle en la sección 2.2.1). Es el método del IEMF de Banxico.
4. **Agregación tipo portafolio (CISS):** primero se forman subíndices por segmento, $\mathbf{s}_t = (s_{1,t}, \dots, s_{K,t})^\top$, y después se agregan con su matriz de correlaciones variable en el tiempo $\mathbf{C}_t$:
   $$
   \text{CISS}_t = (\mathbf{w} \circ \mathbf{s}_t)^\top \, \mathbf{C}_t \, (\mathbf{w} \circ \mathbf{s}_t).
   $$
   El índice aumenta más cuando el estrés es simultáneo en varios segmentos. Así incorpora explícitamente la dimensión *sistémica* (el contagio) que un promedio simple ignora.
5. **Métodos no lineales de reducción de dimensionalidad**, como el *Kernel PCA* (Schölkopf, Smola y Müller, 1998), que es la segunda especificación del IEF-Mx. Se presenta de forma resumida a continuación; su implementación corresponde al Capítulo 3.

**Kernel PCA.** Sea $\phi: \mathbb{R}^N \to \mathcal{H}$ un mapeo implícito a un espacio de características de alta dimensión. La idea es aplicar PCA en $\mathcal{H}$ sin calcular $\phi$, mediante la matriz de Gram $\mathbf{K} \in \mathbb{R}^{T \times T}$. Con el núcleo gaussiano (RBF) sus elementos son:

$$
K_{ts} = k(\mathbf{z}_t, \mathbf{z}_s) = \exp\!\left(-\gamma \, \lVert \mathbf{z}_t - \mathbf{z}_s \rVert^2\right), \qquad \gamma > 0.
$$

Primero se centra la matriz en el espacio de características: $\tilde{\mathbf{K}} = \mathbf{K} - \mathbf{1}_T \mathbf{K} - \mathbf{K}\mathbf{1}_T + \mathbf{1}_T \mathbf{K} \mathbf{1}_T$, donde $\mathbf{1}_T$ es la matriz $T\times T$ con entradas $1/T$. Después se resuelve el problema de valores propios $\tilde{\mathbf{K}}\boldsymbol{\alpha}_k = T\lambda_k \boldsymbol{\alpha}_k$. La $k$-ésima componente no lineal de la observación $t$ es

$$
y_{k,t} = \sum_{s=1}^{T} \alpha_{k,s} \, \tilde{k}(\mathbf{z}_s, \mathbf{z}_t).
$$

El Kernel PCA permite que el índice responda de forma no proporcional a combinaciones de tensiones, por ejemplo cuando dos segmentos se estresan al mismo tiempo. A cambio, tiene tres costos:

- **Interpretación:** no hay cargas $\mathbf{v}$ por variable como en el PCA lineal.
- **Calibración:** el resultado depende del hiperparámetro $\gamma$.
- **Signo:** como en el PCA lineal, el signo de la componente es arbitrario.

> **Nota del revisor (crítica previsible).** El Kernel PCA no tiene un criterio natural de "varianza explicada" en las unidades originales, y el índice resultante cambia según $\gamma$. El jurado preguntará cómo se eligió $\gamma$ y si los resultados de pronóstico se sostienen ante distintos valores. Conviene anticipar en el Capítulo 3 una regla explícita (por ejemplo, la heurística de la mediana de las distancias, $\gamma = 1/\operatorname{med}(\lVert \mathbf{z}_t - \mathbf{z}_s\rVert^2)$) y un análisis de sensibilidad. También debe explicarse cómo se proyectan las observaciones nuevas (fuera de muestra), porque $\mathbf{K}$ depende de toda la muestra de estimación.

**Propiedades deseables de un FSI.** Kliesen et al. (2012) e Illing y Liu (2006) proponen criterios de evaluación:

- **Coincidencia con episodios conocidos:** el índice debe tomar valores altos en los eventos que la narrativa histórica reconoce como estrés.
- **Bajo número de falsas alarmas.**
- **Relación con la actividad económica:** el estrés alto suele preceder o acompañar contracciones (Cardarelli et al., 2011).
- **Estabilidad** ante cambios en la muestra.

Estos criterios son la base de la validación del IEF-Mx contra el IEMF (Capítulo 3).

### 2.1.3 La medición predictiva (alerta temprana) frente a la simulación regulatoria estática (pruebas de estrés)

Las autoridades financieras usan dos familias de herramientas con propósitos distintos, y conviene no confundirlas.

**Sistemas de alerta temprana (*early warning systems*, EWS).** Buscan anticipar, con información disponible hoy, la probabilidad o la intensidad de un episodio futuro. Son *pronósticos incondicionales*: no suponen un escenario, se basan en la dinámica observada. La literatura arranca con el enfoque de señales de Kaminsky, Lizondo y Reinhart (1998). Un indicador $x_{i,t}$ "emite una señal" cuando cruza un umbral $\tau_i$, y el umbral se elige para minimizar la razón ruido/señal:

$$
\omega_i(\tau_i) = \frac{\Pr(\text{señal} \mid \text{no hay crisis en } t+1{:}t+H)}{\Pr(\text{señal} \mid \text{hay crisis en } t+1{:}t+H)}.
$$

Después vinieron los modelos *logit/probit* multivariados, y más recientemente los métodos de aprendizaje automático (sección 2.5.4). Borio y Drehmann (2009) mostraron que las brechas de crédito y de precios de activos tienen poder predictivo a horizontes largos.

**Pruebas de estrés (*stress testing*).** Responden a una pregunta *condicional*: si ocurriera un escenario adverso dado (por ejemplo, una caída del PIB, una depreciación cambiaria o un aumento de tasas), ¿cuál sería el efecto sobre la solvencia y la liquidez de las instituciones? Los principios del Comité de Supervisión Bancaria de Basilea (BCBS, 2018) establecen su papel en la gestión de riesgos y en la supervisión. En México, el Banco de México publica en sus Reportes de Estabilidad Financiera ejercicios de pruebas de estrés sobre la banca, y la CNBV conduce ejercicios de evaluación de suficiencia de capital bajo escenarios supervisores [verificar denominación vigente]. Las pruebas de estrés tienen tres limitaciones relevantes (Borio, Drehmann y Tsatsaronis, 2014):

1. dependen del escenario elegido;
2. suelen suponer balances estáticos y no capturan bien las retroalimentaciones entre agentes;
3. históricamente han tenido poca capacidad para anticipar crisis: el escenario adverso rara vez se parece a la crisis que finalmente ocurre.

**Posición de esta tesis.** El trabajo se ubica en la familia de *medición predictiva*. Pronostica de forma incondicional el nivel de un índice de estrés a 3 y 6 meses, sin suponer escenarios. Este enfoque es *complementario* a las pruebas de estrés, no un sustituto. El pronóstico indica *cuándo* es probable que aumente la tensión; la prueba de estrés indica *qué tan dañino* sería un escenario dado para las instituciones.

> **Nota del revisor.** El título del índice dice "Pruebas de Estrés de Basilea". Las pruebas de estrés no son un instrumento exclusivo de Basilea: el BCBS emite *principios*, y los ejercicios los diseñan los supervisores nacionales. Se sugiere titular la sección "simulación regulatoria por escenarios (pruebas de estrés supervisoras)" para evitar una objeción de precisión.

---

## 2.2 El IEMF del Banco de México: arquitectura y medición

### 2.2.1 Metodología: extracción de varianza latente mediante análisis de componentes principales

El Índice de Estrés de los Mercados Financieros (IEMF) del Banco de México agrega alrededor de 36 variables en seis segmentos: mercado de deuda, mercado accionario, mercado cambiario, derivados, instituciones de crédito y riesgo país [verificar en el Reporte de Estabilidad Financiera más reciente]. La lista completa de variables y los detalles de cálculo no se han publicado, por lo que la exposición siguiente describe el **marco metodológico estándar del PCA aplicado a un FSI**, coherente con la descripción pública de Banxico, y no una réplica de su procedimiento interno.

Sea $\mathbf{Z} \in \mathbb{R}^{T \times N}$ la matriz de variables estandarizadas, con matriz de covarianzas (igual a la de correlaciones, por la estandarización):

$$
\boldsymbol{\Sigma} = \frac{1}{T-1}\mathbf{Z}^\top \mathbf{Z}.
$$

El PCA resuelve, para la primera componente:

$$
\mathbf{v}_1 = \arg\max_{\lVert \mathbf{v} \rVert = 1} \; \mathbf{v}^\top \boldsymbol{\Sigma} \mathbf{v},
$$

cuya solución es el vector propio asociado al mayor valor propio de la descomposición espectral $\boldsymbol{\Sigma} = \mathbf{V}\boldsymbol{\Lambda}\mathbf{V}^\top$, con $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_N \ge 0$ (Jolliffe, 2002). La primera componente principal y la proporción de varianza que explica son:

$$
PC_{1,t} = \mathbf{v}_1^\top \mathbf{z}_t = \sum_{i=1}^{N} v_{1,i}\, z_{i,t}, \qquad \text{VE}_1 = \frac{\lambda_1}{\sum_{j=1}^{N}\lambda_j}.
$$

**Interpretación como factor latente.** El PCA se justifica en un FSI bajo un supuesto implícito: las variables de tensión comparten un factor común $f_t$ (el "estrés sistémico") más componentes idiosincrásicos,

$$
\mathbf{z}_t = \boldsymbol{\lambda} f_t + \boldsymbol{\varepsilon}_t, \qquad \mathbb{E}[\boldsymbol{\varepsilon}_t] = \mathbf{0}, \quad \operatorname{Cov}(f_t, \boldsymbol{\varepsilon}_t) = \mathbf{0}.
$$

$PC_{1,t}$ es un estimador consistente (salvo escala y signo) de $f_t$ cuando $N$ y $T$ crecen. El factor latente es exactamente lo que el índice pretende medir: el movimiento común de tensión en todos los mercados. Las cargas $v_{1,i}$ indican cuánto contribuye cada variable, y su signo permite verificar la orientación económica (todas deberían ser del mismo signo si cada variable se orientó para que "más alto = más estrés").

> **Nota del revisor.** Tres puntos que el jurado cuestionará:
> 1. **Signo arbitrario.** $\mathbf{v}_1$ y $-\mathbf{v}_1$ son soluciones equivalentes. Hay que normalizar el signo (por ejemplo, exigir que la carga del tipo de cambio o del VIX sea positiva) y hacerlo en *cada* reestimación de la ventana móvil, o el índice "saltará".
> 2. **Inestabilidad de las cargas.** En crisis las correlaciones aumentan y $\text{VE}_1$ sube; las cargas estimadas en distintas submuestras pueden diferir. Hay que reportar las cargas por submuestra.
> 3. **Fuga de información.** Si $\bar{x}_i$, $s_i$ y $\mathbf{v}_1$ se estiman con toda la muestra 2005–2024, el valor del índice en 2008 contiene información de 2020. Para la *construcción histórica* del índice esto es aceptable, pero para el *pronóstico* la variable objetivo y los predictores deben construirse en tiempo real (ventana expansiva), o al menos hay que demostrar que los resultados no cambian. Se retoma en la sección 2.7.2.

### 2.2.2 Consolidación lineal y escalamiento Min-Max para la definición del nivel de estrés contemporáneo

La primera componente no tiene unidades interpretables. Para comunicarla, el IEMF se reescala a un intervalo acotado en el que valores más altos indican mayor estrés [verificar el intervalo exacto publicado por Banxico]. El escalamiento Min-Max es:

$$
\text{IEMF}_t = \frac{PC_{1,t} - \min_{\tau \le T} PC_{1,\tau}}{\max_{\tau \le T} PC_{1,\tau} - \min_{\tau \le T} PC_{1,\tau}} \in [0, 1].
$$

La transformación es afín y monótona, así que no altera el orden temporal ni las correlaciones con otras variables. Sí tiene dos consecuencias metodológicas importantes:

1. **Dependencia de los extremos muestrales.** El valor de cada mes depende del máximo y del mínimo de toda la serie. Si aparece un episodio más severo que los anteriores, toda la serie histórica se reescala. Un índice Min-Max no es, por tanto, estrictamente "en tiempo real".
2. **Variable acotada.** Como $S_t \in [0,1]$, los modelos que suponen errores gaussianos sin restricción (como el ARIMA) pueden producir pronósticos fuera del intervalo. Una alternativa es modelar una transformación logística, $\tilde{S}_t = \log\!\big(S_t/(1-S_t)\big)$, previo ajuste de los extremos para evitar $\log 0$, o modelar $PC_{1,t}$ antes del escalamiento.

> **Nota del revisor.** Se recomienda que la variable objetivo de los modelos sea el índice *antes* del Min-Max (o el índice estandarizado con media y varianza de la ventana de entrenamiento). Así se evitan las dos consecuencias anteriores, y el Min-Max se reserva para la presentación gráfica. Si se mantiene el Min-Max, debe calcularse solo con la información de la ventana de entrenamiento.

### 2.2.3 Relación con otros indicadores de Banxico: el ICF y su diferencia conceptual con el IEMF

Además del IEMF, el Banco de México da seguimiento a un Índice de Condiciones Financieras (ICF) [verificar nombre oficial, periodicidad y publicación en el REF o en el Informe Trimestral]. Su naturaleza conceptual es distinta:

| Dimensión | IEMF | ICF |
| :--- | :--- | :--- |
| Pregunta que responde | ¿Qué tan tensos están hoy los mercados? | ¿Qué tan holgadas o restrictivas son las condiciones de financiamiento para la economía? |
| Objeto medido | Estrés contemporáneo (dislocación de mercados) | Postura financiera agregada, transmisión a la actividad y a la política monetaria |
| Simetría | Asimétrico: capta sobre todo los episodios de tensión | Simétrico: relajamiento y restricción |
| Método reportado | PCA + escalamiento | Modelo de factores dinámicos estimado con filtro de Kalman [verificar] |

**El filtro de Kalman en un modelo de factores dinámicos.** Un ICF de este tipo suele plantearse en forma estado-espacio (Harvey, 1989). La *ecuación de medida* relaciona las $N$ variables observadas con un factor latente común $f_t$:

$$
\mathbf{x}_t = \boldsymbol{\Lambda} f_t + \boldsymbol{\varepsilon}_t, \qquad \boldsymbol{\varepsilon}_t \sim \mathcal{N}(\mathbf{0}, \mathbf{R}),
$$

y la *ecuación de transición* da dinámica al factor:

$$
f_t = \phi f_{t-1} + \eta_t, \qquad \eta_t \sim \mathcal{N}(0, q).
$$

El filtro de Kalman (Kalman, 1960) estima recursivamente $f_{t \mid t} = \mathbb{E}[f_t \mid \mathcal{F}_t]$ con dos pasos. El de **predicción** es

$$
f_{t\mid t-1} = \phi f_{t-1\mid t-1}, \qquad P_{t\mid t-1} = \phi^2 P_{t-1\mid t-1} + q,
$$

y el de **actualización** es

$$
f_{t\mid t} = f_{t\mid t-1} + \mathbf{G}_t\,(\mathbf{x}_t - \boldsymbol{\Lambda} f_{t\mid t-1}), \qquad \mathbf{G}_t = P_{t\mid t-1}\boldsymbol{\Lambda}^\top (\boldsymbol{\Lambda} P_{t\mid t-1}\boldsymbol{\Lambda}^\top + \mathbf{R})^{-1}.
$$

Los parámetros $(\boldsymbol{\Lambda}, \phi, \mathbf{R}, q)$ se estiman por máxima verosimilitud.

Frente al PCA estático, el filtro de Kalman tiene tres ventajas: incorpora dinámica (persistencia del factor), maneja datos faltantes y frecuencias mixtas, y produce estimaciones filtradas que solo usan información pasada. Esto último lo hace naturalmente compatible con el tiempo real.

**Relevancia para la tesis.** El protocolo usa el ICF como *referencia para seleccionar variables* del IEF-Mx, complementado con series del SIE. La diferencia conceptual importa: muchas variables del ICF (tasas de interés, crédito, agregados) miden la *postura* financiera, y la mayor parte del tiempo no indican estrés. Al usarlas como insumo del IEF-Mx se debe justificar que cada una refleja tensión (volatilidad, diferenciales, caídas abruptas) y no solo el ciclo de política monetaria.

> **Nota del revisor.** Hay que tener cuidado con una variable como la tasa de política monetaria. En 2022–2023 Banxico subió su tasa objetivo a niveles históricamente altos por inflación, no por estrés de mercado. Si esa variable entra al IEF-Mx, el índice podría señalar "estrés" donde hubo restricción monetaria. Es preferible usar *diferenciales* (por ejemplo, TIIE frente a la tasa objetivo, o el diferencial de bonos corporativos frente a gubernamentales) en lugar de niveles.

---

## 2.3 Naturaleza de las series de tiempo financieras

### 2.3.1 Estacionariedad, volatilidad agrupada y colas pesadas en episodios de crisis

**Estacionariedad.** Un proceso $\{y_t\}$ es *débilmente estacionario* si su media y su función de autocovarianza no dependen de $t$:

$$
\mathbb{E}[y_t] = \mu, \qquad \operatorname{Cov}(y_t, y_{t-k}) = \gamma(k) \quad \forall\, t, k.
$$

La estacionariedad es necesaria para que los momentos estimados en el pasado sean informativos del futuro, y es un supuesto de los modelos ARMA. Los índices de estrés, al construirse con variables estandarizadas de tensión (diferenciales, volatilidades), suelen ser *persistentes pero revertir a la media*. En las pruebas es común que no se rechace la raíz unitaria en muestras cortas, aunque la serie sea estacionaria de largo plazo. Por eso se recomienda combinar dos pruebas con hipótesis nulas opuestas:

- **Dickey-Fuller aumentada (ADF)** (Dickey y Fuller, 1979), con $H_0$: raíz unitaria ($\gamma = 0$):
  $$
  \Delta y_t = \alpha + \beta t + \gamma y_{t-1} + \sum_{j=1}^{p} \delta_j \Delta y_{t-j} + u_t.
  $$
- **KPSS** (Kwiatkowski, Phillips, Schmidt y Shin, 1992), con $H_0$: estacionariedad alrededor de un nivel o tendencia. El estadístico es
  $$
  \text{KPSS} = \frac{1}{T^2 \hat{\sigma}^2_{\infty}} \sum_{t=1}^{T} \hat{U}_t^2, \qquad \hat{U}_t = \sum_{s=1}^{t} \hat{u}_s,
  $$
  donde $\hat{u}_s$ son los residuos de la regresión sobre constante (o tendencia) y $\hat{\sigma}^2_\infty$ es un estimador de la varianza de largo plazo.

Si la ADF no rechaza y la KPSS sí rechaza, hay evidencia de raíz unitaria. Si ocurre lo contrario, hay evidencia de estacionariedad. Los resultados contradictorios son frecuentes en series persistentes y deben discutirse, no ignorarse.

**Hechos estilizados.** Los rendimientos y los indicadores de tensión financiera presentan regularidades empíricas bien documentadas (Mandelbrot, 1963; Cont, 2001):

1. **Colas pesadas.** La curtosis supera la de la normal ($\kappa > 3$): los eventos extremos son mucho más frecuentes de lo que predice una distribución gaussiana.
2. **Volatilidad agrupada (*volatility clustering*).** A periodos de alta volatilidad les siguen periodos de alta volatilidad. Se modela con la familia ARCH/GARCH (Engle, 1982; Bollerslev, 1986):
   $$
   \varepsilon_t = \sigma_t \, \eta_t, \quad \eta_t \overset{iid}{\sim} (0,1), \qquad \sigma_t^2 = \omega + \alpha\, \varepsilon_{t-1}^2 + \beta\, \sigma_{t-1}^2, \quad \alpha + \beta < 1.
   $$
3. **Asimetría.** Las caídas de precios elevan la volatilidad más que las subidas de igual magnitud (efecto apalancamiento).
4. **Correlaciones que aumentan en crisis.** Las correlaciones entre mercados son mayores en las caídas extremas que en los periodos normales (Longin y Solnik, 2001). Es el sustento empírico del contagio.

En un índice de estrés, estos hechos se traducen en una serie con **picos abruptos, de corta duración y de magnitud muy superior a su variación normal**, y en una distribución con sesgo positivo. Para el pronóstico, la varianza del error no es constante: los errores son mucho mayores en episodios de estrés, que son precisamente los que más interesan.

### 2.3.2 Limitaciones de los modelos lineales frente a las asimetrías del contagio financiero

Un modelo lineal con parámetros constantes, como el $\text{AR}(p)$, impone que la respuesta del estrés futuro ante un choque sea **proporcional** al tamaño del choque y **la misma** en cualquier estado del sistema:

$$
\frac{\partial\, \mathbb{E}[S_{t+h} \mid \mathcal{F}_t]}{\partial S_t} = \text{constante}.
$$

La teoría y la evidencia sugieren al menos tres tipos de no linealidad:

1. **Dependencia del estado (*state dependence*).** Un mismo choque tiene efectos mayores cuando el sistema ya está tensionado, porque operan espirales de liquidez y restricciones de margen (Brunnermeier y Pedersen, 2009).
2. **Cambios de régimen.** La dinámica del estrés alterna entre regímenes de calma (baja media, baja volatilidad, alta persistencia) y de crisis. Un modelo de cambio de régimen markoviano (Hamilton, 1989; Ang y Timmermann, 2012) lo formaliza como
   $$
   S_t = \mu_{s_t} + \phi_{s_t} S_{t-1} + \sigma_{s_t}\varepsilon_t, \qquad s_t \in \{0, 1\}, \quad \Pr(s_t = j \mid s_{t-1} = i) = p_{ij}.
   $$
3. **Umbrales e interacciones.** El efecto de una variable puede depender de que otra rebase un umbral; por ejemplo, la depreciación cambiaria es más estresante cuando coincide con salidas de capital.

Los modelos de aprendizaje automático de la sección 2.5 (árboles y redes neuronales) se justifican teóricamente porque pueden aproximar este tipo de relaciones **sin especificar su forma funcional a priori**. La no linealidad tiene un costo: más parámetros efectivos, más varianza de estimación y más riesgo de sobreajuste con 240 observaciones. Por eso la ganancia predictiva no está garantizada y debe demostrarse empíricamente fuera de muestra.

> **Nota del revisor.** Existe un benchmark *no lineal paramétrico* (Markov-switching o un modelo de umbral, TAR) que el jurado podría echar de menos. Si el ML supera al ARIMA, la pregunta natural será si la ganancia viene del "aprendizaje automático" o simplemente de permitir no linealidad. Se sugiere, al menos, mencionarlo como alternativa y justificar por qué no se incluye; idealmente, incluir un modelo de cambio de régimen como benchmark adicional.

---

## 2.4 Pronóstico de series de tiempo: modelos base (econométricos clásicos)

### 2.4.1 Modelos de referencia elementales: paseo aleatorio, AR y ARIMAX

**Paseo aleatorio (pronóstico ingenuo).** El benchmark mínimo supone que el mejor pronóstico es el último valor observado:

$$
S_t = S_{t-1} + \varepsilon_t \quad \Rightarrow \quad \hat{S}_{t+h \mid t} = S_t.
$$

Meese y Rogoff (1983) mostraron que en tipos de cambio el paseo aleatorio es muy difícil de superar fuera de muestra. Cualquier modelo propuesto debe demostrar primero que supera este benchmark, y en series persistentes como un índice de estrés el umbral es alto.

**Modelo autorregresivo AR(p).**

$$
S_t = c + \sum_{j=1}^{p} \phi_j S_{t-j} + \varepsilon_t, \qquad \varepsilon_t \overset{iid}{\sim} (0, \sigma^2).
$$

Es estacionario si las raíces de $\phi(z) = 1 - \phi_1 z - \dots - \phi_p z^p$ están fuera del círculo unitario. Su pronóstico converge a la media incondicional $\mu = c/(1 - \sum_j \phi_j)$ conforme $h$ crece.

**ARIMAX (ARIMA con regresores exógenos).** Agrega predictores rezagados $\mathbf{x}_{t-1}$ a la estructura ARIMA:

$$
\phi(L)(1-L)^d S_t = c + \boldsymbol{\beta}^\top \mathbf{x}_{t-1} + \theta(L)\varepsilon_t.
$$

### 2.4.2 El enfoque univariado: modelos ARIMA y SARIMA como benchmark de parsimonia

**ARIMA(p, d, q)** (Box, Jenkins, Reinsel y Ljung, 2015):

$$
\phi(L)(1-L)^d S_t = c + \theta(L)\varepsilon_t, \qquad \phi(L) = 1 - \sum_{j=1}^{p}\phi_j L^j, \quad \theta(L) = 1 + \sum_{j=1}^{q}\theta_j L^j,
$$

con $\varepsilon_t$ ruido blanco. La extensión estacional **SARIMA(p,d,q)(P,D,Q)$_s$** con periodo $s = 12$ es:

$$
\phi_p(L)\,\Phi_P(L^{s})\,(1-L)^d (1-L^{s})^D S_t = c + \theta_q(L)\,\Theta_Q(L^{s})\,\varepsilon_t.
$$

**Metodología de Box-Jenkins.**

1. **Identificación.** Determinar $d$ (y $D$) mediante las pruebas ADF/KPSS; proponer los órdenes $p$ y $q$ a partir de la función de autocorrelación (ACF) y la autocorrelación parcial (PACF).
2. **Estimación.** Estimar por máxima verosimilitud.
3. **Selección.** Elegir el modelo con el menor criterio de información de Akaike (Akaike, 1974), preferentemente en su versión corregida para muestras pequeñas:
   $$
   \text{AIC} = -2\ln \hat{\mathcal{L}} + 2k, \qquad \text{AIC}_c = \text{AIC} + \frac{2k(k+1)}{T - k - 1},
   $$
   donde $k$ es el número de parámetros estimados.
4. **Diagnóstico.** Comprobar que los residuos no tienen autocorrelación con la prueba de Ljung-Box:
   $$
   Q(m) = T(T+2)\sum_{k=1}^{m}\frac{\hat{\rho}_k^2}{T-k} \;\overset{a}{\sim}\; \chi^2_{m - p - q}.
   $$

Hyndman y Athanasopoulos (2021) sistematizan el procedimiento y su automatización. El ARIMA es el benchmark natural por **parsimonia**: pocos parámetros, supuestos explícitos e inferencia bien establecida. En la literatura de pronóstico es un competidor difícil; en la competencia M4, por ejemplo, los métodos estadísticos simples superaron a varios métodos de ML puros en series univariadas (Makridakis, Spiliotis y Assimakopoulos, 2018).

> **Nota del revisor.** Dos objeciones probables:
> 1. **Estacionalidad.** No hay una razón económica clara para que el estrés financiero mensual tenga estacionalidad de periodo 12. Se debe *probar* (ACF en rezagos 12 y 24, o una prueba formal), no suponer. Si no se detecta, el benchmark es ARIMA y no SARIMA, y así debe decirse.
> 2. **Comparación de información desigual.** El ARIMA es univariado; los modelos de ML usarán el índice rezagado *y* variables de mercado. Si el ML gana, no se sabrá si la ganancia proviene de la *forma funcional* (no linealidad) o del *conjunto de información* (más variables). Para separar ambos efectos se recomienda incluir un benchmark lineal con las mismas variables (ARIMAX, VAR o regresión lineal penalizada) y entrenar los modelos de ML también en versión solo con rezagos del índice. Es probablemente la crítica metodológica más fuerte que puede recibir la tesis.

### 2.4.3 Modelos multivariados (VAR/VECM) como estándar de interacciones lineales

**VAR(p)** (Sims, 1980; Lütkepohl, 2005). Para un vector $\mathbf{y}_t \in \mathbb{R}^K$, por ejemplo el índice y sus subíndices por segmento o variables macro clave:

$$
\mathbf{y}_t = \mathbf{c} + \sum_{j=1}^{p}\mathbf{A}_j\, \mathbf{y}_{t-j} + \mathbf{u}_t, \qquad \mathbf{u}_t \sim (\mathbf{0}, \boldsymbol{\Sigma}_u).
$$

El VAR captura interacciones dinámicas *lineales* entre segmentos: el estrés cambiario de hoy puede anticipar el estrés de deuda de mañana. Su principal limitación es la **maldición de la dimensionalidad**: el número de parámetros es $K(Kp + 1)$, lo que con $T \approx 240$ obliga a mantener $K$ y $p$ pequeños o a usar contracción (VAR bayesiano, penalizaciones).

**VECM.** Si las variables son $I(1)$ y están cointegradas (Johansen, 1991), el VAR se reescribe en forma de corrección de errores:

$$
\Delta \mathbf{y}_t = \boldsymbol{\alpha}\boldsymbol{\beta}^\top \mathbf{y}_{t-1} + \sum_{j=1}^{p-1}\boldsymbol{\Gamma}_j \Delta \mathbf{y}_{t-j} + \mathbf{u}_t,
$$

donde $\boldsymbol{\beta}^\top \mathbf{y}_{t-1}$ son las relaciones de equilibrio de largo plazo y $\boldsymbol{\alpha}$ las velocidades de ajuste. Para índices de estrés, que suelen ser estacionarios, el VECM rara vez es necesario. Se menciona por completitud y como justificación de por qué se trabaja en niveles.

### 2.4.4 Pronóstico directo frente a iterado y horizontes múltiples

Para pronosticar $h > 1$ pasos adelante existen dos estrategias (Marcellino, Stock y Watson, 2006).

**Pronóstico iterado (recursivo).** Se estima un modelo a un paso y se aplica recursivamente, sustituyendo los valores futuros desconocidos por sus pronósticos:

$$
\hat{S}_{t+h\mid t} = \hat{c} + \sum_{j=1}^{p}\hat{\phi}_j\, \hat{S}_{t+h-j\mid t}, \qquad \hat{S}_{t+k\mid t} = S_{t+k} \ \text{si } k \le 0.
$$

Es eficiente si el modelo está bien especificado, pero los errores de especificación se acumulan con $h$.

**Pronóstico directo.** Se estima un modelo distinto para cada horizonte, proyectando directamente $S_{t+h}$ sobre la información en $t$:

$$
S_{t+h} = \alpha_h + \sum_{j=1}^{p}\beta_{h,j}\, S_{t-j+1} + \boldsymbol{\gamma}_h^\top \mathbf{x}_t + u_{t+h}.
$$

Es más robusto a errores de especificación, pero menos eficiente. Además, **los errores $u_{t+h}$ siguen un proceso MA($h-1$)** aun con el modelo correcto, porque los periodos de pronóstico se solapan. Esto tiene consecuencias directas para la inferencia (sección 2.7.4).

**Implicación para la tesis.** El ARIMA produce pronósticos iterados de forma natural. Los modelos de ML (RF, XGBoost, MLP) se entrenan casi siempre con la estrategia directa: un modelo por horizonte, con objetivo $S_{t+h}$. La comparación es válida, pero debe declararse explícitamente. Como verificación de robustez, conviene estimar también un AR directo, de modo que el benchmark lineal comparta la estrategia de pronóstico.

---

## 2.5 Aprendizaje automático en la predicción financiera

### Marco común: aprendizaje supervisado con dependencia temporal

El problema de pronóstico se formula como aprendizaje supervisado. Para cada horizonte $h$ se construye el par $(\mathbf{w}_t, y_t^{(h)})$, con

$$
y_t^{(h)} = S_{t+h}, \qquad \mathbf{w}_t = \big(S_t, S_{t-1}, \dots, S_{t-p+1}, \mathbf{x}_t^\top, \mathbf{x}_{t-1}^\top, \dots\big)^\top \in \mathcal{F}_t,
$$

y se busca $\hat{f}_h$ que minimice el riesgo esperado bajo pérdida cuadrática:

$$
\hat{f}_h = \arg\min_{f \in \mathcal{G}} \; \frac{1}{n}\sum_{t} \big(y_t^{(h)} - f(\mathbf{w}_t)\big)^2 + \text{Pen}(f).
$$

Aquí $\mathcal{G}$ es la clase de funciones (árboles, ensambles, redes) y $\text{Pen}(f)$ una penalización de complejidad. El error esperado se descompone en sesgo, varianza y ruido irreducible (Hastie, Tibshirani y Friedman, 2009):

$$
\mathbb{E}\big[(y - \hat{f}(\mathbf{w}))^2\big] = \underbrace{\big(f(\mathbf{w}) - \mathbb{E}[\hat{f}(\mathbf{w})]\big)^2}_{\text{sesgo}^2} + \underbrace{\operatorname{Var}\big(\hat{f}(\mathbf{w})\big)}_{\text{varianza}} + \sigma^2.
$$

Los modelos lineales tienen bajo riesgo de varianza y potencialmente alto sesgo si la relación verdadera es no lineal. Los modelos de ML reducen el sesgo a cambio de mayor varianza, y cada uno usa un mecanismo distinto para controlarla: promediar (RF), contraer paso a paso (XGBoost) o regularizar los pesos (MLP).

**Inferencia frente a predicción.** El objetivo de estos modelos es **predictivo**, no inferencial. No se busca estimar parámetros con interpretación causal ni probar hipótesis sobre coeficientes, sino minimizar el error fuera de muestra (Breiman, 2001b; Shmueli, 2010). La interpretabilidad (sección 2.6) es un análisis complementario *del modelo*, no una identificación de relaciones causales en la economía.

### 2.5.1 Métodos de ensamble basados en árboles: Random Forest y control de varianza

**Árbol de regresión (CART).** Un árbol particiona el espacio de predictores en $M$ regiones rectangulares $\{R_m\}$ y asigna una constante a cada una:

$$
f(\mathbf{w}) = \sum_{m=1}^{M} c_m\, \mathbb{1}\{\mathbf{w} \in R_m\}, \qquad c_m = \frac{1}{|R_m|}\sum_{\mathbf{w}_t \in R_m} y_t.
$$

Las particiones se eligen de forma codiciosa (*greedy*): en cada nodo se busca la variable $j$ y el punto de corte $s$ que minimizan la suma de cuadrados residual en los dos hijos. Los árboles capturan interacciones y umbrales de forma natural, pero un árbol profundo tiene **varianza muy alta**: pequeños cambios en los datos producen árboles muy distintos.

**Bagging y Random Forest** (Breiman, 1996, 2001a). El bagging promedia $B$ árboles entrenados sobre muestras *bootstrap*. Si cada árbol tiene varianza $\sigma^2$ y la correlación entre pares de árboles es $\rho$, la varianza del promedio es:

$$
\operatorname{Var}\!\left(\frac{1}{B}\sum_{b=1}^{B}\hat{f}_b(\mathbf{w})\right) = \rho\,\sigma^2 + \frac{1-\rho}{B}\,\sigma^2.
$$

El segundo término desaparece al aumentar $B$, pero el primero no. Random Forest reduce $\rho$ **eligiendo al azar un subconjunto de $m_{\text{try}} < P$ predictores en cada partición**, lo que decorrelaciona los árboles. El pronóstico es:

$$
\hat{f}^{\text{RF}}(\mathbf{w}) = \frac{1}{B}\sum_{b=1}^{B} T_b(\mathbf{w}; \Theta_b),
$$

donde $\Theta_b$ recoge la aleatoriedad de la muestra bootstrap y de la selección de variables. Los hiperparámetros principales son $B$, $m_{\text{try}}$, la profundidad máxima y el tamaño mínimo de hoja.

**Extensión cuantílica.** Meinshausen (2006) muestra que el bosque puede estimar la distribución condicional completa, no solo la media. Basta con conservar las observaciones de cada hoja en lugar de su promedio. Es la variante que utilizan Aldasoro et al. (2025) para pronosticar la distribución del estrés futuro.

> **Nota del revisor (dos limitaciones de los árboles que el jurado conoce bien).**
> 1. **No extrapolan.** Un árbol solo puede predecir valores dentro del rango observado en entrenamiento (promedios de hojas). Si en la ventana de prueba ocurre un episodio más severo que todos los anteriores (por ejemplo, 2020 con una ventana de entrenamiento que incluye 2008, o 2008 si la muestra de entrenamiento empieza en 2005), RF y XGBoost subestimarán el pico de forma sistemática. Debe discutirse y verificarse en los resultados.
> 2. **El error *out-of-bag* no es válido con dependencia temporal.** El bootstrap i.i.d. rompe la estructura temporal y mezcla futuro con pasado. Los hiperparámetros deben ajustarse con validación temporal (sección 2.7.1), no con el error OOB.

### 2.5.2 Gradient Boosting: formulación matemática de XGBoost

El *boosting* construye el modelo de forma **aditiva y secuencial**: cada nuevo árbol corrige los errores del ensamble anterior (Friedman, 2001). XGBoost (Chen y Guestrin, 2016) formaliza el procedimiento con una función objetivo regularizada. El modelo tras $K$ árboles es:

$$
\hat{y}_t = \sum_{k=1}^{K} f_k(\mathbf{w}_t), \qquad f_k \in \mathcal{G}_{\text{árboles}},
$$

y la función objetivo es:

$$
\mathcal{L} = \sum_{t} \ell(y_t, \hat{y}_t) + \sum_{k=1}^{K}\Omega(f_k), \qquad \Omega(f) = \gamma\, T_f + \frac{1}{2}\lambda \sum_{j=1}^{T_f} w_j^2,
$$

donde $T_f$ es el número de hojas del árbol y $w_j$ el valor (peso) de la hoja $j$. En la iteración $k$ se aproxima la pérdida con una **expansión de Taylor de segundo orden** alrededor del pronóstico actual:

$$
\mathcal{L}^{(k)} \approx \sum_{t}\Big[g_t\, f_k(\mathbf{w}_t) + \tfrac{1}{2} h_t\, f_k(\mathbf{w}_t)^2\Big] + \Omega(f_k),
$$
$$
g_t = \frac{\partial \ell(y_t, \hat{y}^{(k-1)}_t)}{\partial \hat{y}^{(k-1)}_t}, \qquad h_t = \frac{\partial^2 \ell(y_t, \hat{y}^{(k-1)}_t)}{\partial \big(\hat{y}^{(k-1)}_t\big)^2}.
$$

Para una estructura de árbol fija, con $I_j$ el conjunto de observaciones en la hoja $j$, $G_j = \sum_{t \in I_j} g_t$ y $H_j = \sum_{t\in I_j} h_t$, el peso óptimo de cada hoja y el valor de la función objetivo son:

$$
w_j^{*} = -\frac{G_j}{H_j + \lambda}, \qquad \mathcal{L}^{*} = -\frac{1}{2}\sum_{j=1}^{T_f}\frac{G_j^2}{H_j + \lambda} + \gamma T_f.
$$

Una partición de un nodo en hijos izquierdo ($L$) y derecho ($R$) se acepta si su ganancia es positiva:

$$
\text{Ganancia} = \frac{1}{2}\left[\frac{G_L^2}{H_L+\lambda} + \frac{G_R^2}{H_R+\lambda} - \frac{(G_L+G_R)^2}{H_L+H_R+\lambda}\right] - \gamma.
$$

Con pérdida cuadrática, $g_t = \hat{y}_t - y_t$ y $h_t = 1$: cada árbol se ajusta a los residuos. La actualización se amortigua con una tasa de aprendizaje $\eta \in (0, 1]$, $\hat{y}^{(k)} = \hat{y}^{(k-1)} + \eta f_k$. Un $\eta$ pequeño junto con muchos árboles reduce la varianza (contracción o *shrinkage*).

**Control de la complejidad.** XGBoost tiene varios mecanismos de regularización explícitos: $\lambda$ (penalización L2 de los pesos), $\gamma$ (costo por hoja), la profundidad máxima, el submuestreo de observaciones y de columnas, y el número de árboles con parada temprana. Con muestras pequeñas, estos hiperparámetros determinan el desempeño mucho más que el algoritmo en sí.

**Sobre la "captura de asimetrías".** El boosting de árboles captura asimetrías y efectos de umbral porque su función aproximante es constante por tramos: la respuesta a un aumento del estrés puede diferir de la respuesta a una disminución, y puede cambiar abruptamente al cruzar ciertos valores. Esto no es una propiedad exclusiva de XGBoost (también la tiene RF). Lo que lo distingue es la **reducción secuencial del sesgo**: puede capturar patrones finos que un promedio de árboles independientes suaviza. Lo hace a costa de mayor riesgo de sobreajuste si no se regulariza.

> **Nota del revisor.** El título del índice ("captura de asimetrías") podría dar a entender que XGBoost modela asimetrías por construcción. Se sugiere redactarlo como "capacidad para aproximar respuestas asimétricas y efectos de umbral" y respaldarlo empíricamente en el Capítulo 5 con gráficas de dependencia parcial o SHAP.

### 2.5.3 Redes neuronales multicapa (MLP) y aproximación de funciones no lineales

Un perceptrón multicapa con $L$ capas ocultas transforma el vector de entrada $\mathbf{h}^{(0)} = \mathbf{w}_t$ mediante composiciones de transformaciones afines y funciones de activación no lineales (Goodfellow, Bengio y Courville, 2016):

$$
\mathbf{h}^{(l)} = \sigma\!\left(\mathbf{W}^{(l)}\mathbf{h}^{(l-1)} + \mathbf{b}^{(l)}\right), \quad l = 1, \dots, L, \qquad \hat{y}_t = \mathbf{W}^{(L+1)}\mathbf{h}^{(L)} + b^{(L+1)}.
$$

Las activaciones más usadas son $\sigma(u) = \max(0, u)$ (ReLU) y $\tanh(u)$, y la salida es lineal para regresión. Los parámetros $\boldsymbol{\theta} = \{\mathbf{W}^{(l)}, \mathbf{b}^{(l)}\}$ se estiman minimizando la pérdida regularizada

$$
\mathcal{L}(\boldsymbol{\theta}) = \frac{1}{n}\sum_t \big(y_t - \hat{y}_t(\boldsymbol{\theta})\big)^2 + \lambda \sum_{l} \lVert \mathbf{W}^{(l)}\rVert_F^2,
$$

mediante descenso de gradiente estocástico o Adam (Kingma y Ba, 2015). Los gradientes se calculan por retropropagación (*backpropagation*).

**Teorema de aproximación universal.** Una red con una sola capa oculta y suficientes neuronas puede aproximar cualquier función continua en un compacto con precisión arbitraria (Cybenko, 1989; Hornik, Stinchcombe y White, 1989). El teorema garantiza *capacidad de representación*, no *capacidad de aprendizaje* con datos finitos. Con $T \approx 240$, una red con decenas de neuronas puede tener más parámetros que observaciones.

**La dimensión temporal.** Un MLP no tiene memoria: trata cada vector de entrada como independiente. La dinámica temporal se introduce **explícitamente a través de los rezagos** incluidos en $\mathbf{w}_t$, con lo que el modelo es un autorregresivo no lineal con regresores exógenos (NARX). Las arquitecturas recurrentes (LSTM, GRU) modelan la memoria de forma endógena, pero requieren muchas más observaciones. Por eso el protocolo opta deliberadamente por una arquitectura simple.

**Regularización con muestras pequeñas.** Además de la penalización L2, se recomiendan:

- *dropout* (Srivastava et al., 2014);
- parada temprana con un conjunto de validación *temporal* (el último tramo de la ventana de entrenamiento, nunca observaciones aleatorias);
- estandarizar las entradas con los parámetros de la ventana de entrenamiento;
- promediar varias semillas de inicialización, porque el resultado de una red varía con la semilla.

> **Nota del revisor.** La evidencia reciente indica que en datos tabulares de tamaño moderado los ensambles de árboles suelen superar a las redes neuronales (Grinsztajn, Oyallon y Varoquaux, 2022). Si el MLP resulta el peor modelo, no es un fracaso de la tesis sino un resultado coherente con la literatura, y debe presentarse así. Lo que *sí* se cuestionará es reportar el MLP con una sola semilla: hay que reportar la media y la dispersión entre semillas.

### 2.5.4 Evidencia empírica: qué se ha predicho, con qué modelos, horizontes y datos

La literatura sobre predicción de estrés y crisis financieras con aprendizaje automático puede organizarse según la variable objetivo:

| Estudio | Variable objetivo | Datos / horizonte | Modelos | Resultado principal frente a benchmarks |
| :--- | :--- | :--- | :--- | :--- |
| Aldasoro, Hördahl, Schrimpf y Zhu (2025) | Indicadores de condiciones de mercado de EE. UU. (Treasury, cambiario, monetario) | Mensual; 3 a 12 meses | Random forest cuantílico, otros ML; benchmarks de series de tiempo | El ML basado en árboles mejora el pronóstico de la distribución del estrés futuro, con ganancias de hasta 27 % [verificar métrica exacta] |
| Holopainen y Sarlin (2017) | Crisis bancarias (binaria), Europa | Trimestral; horizonte de varios trimestres | Logit, árboles, RF, redes, SVM, ensambles | Varios métodos de ML superan al logit, pero los resultados son sensibles a la especificación; los ensambles de modelos son más robustos |
| Beutel, List y von Schweinitz (2019) | Crisis bancarias sistémicas (binaria), panel de países | Anual/trimestral; fuera de muestra | Logit frente a RF, SVM, redes, etc. | **El logit es igual o mejor** que el ML fuera de muestra; el ML tiende a sobreajustar |
| Bluwstein, Buckmann, Joseph, Kapadia y Şimşek (2023) | Crisis financieras (binaria), 17 países, 1870–2016 | Anual; 1–2 años | Árboles, RF, boosting, redes, frente a logit | El ML (especialmente los ensambles) supera al logit; el crecimiento del crédito y la pendiente de la curva de rendimiento son los predictores clave (identificados con valores de Shapley) |
| Medeiros, Vasconcelos, Veiga y Zilberman (2021) | Inflación de EE. UU. (continua) | Mensual; 1–12 meses | RF, LASSO, redes, frente a AR y modelos de factores | RF obtiene sistemáticamente los menores errores, atribuidos a la captura de no linealidades |
| Gu, Kelly y Xiu (2020) | Rendimientos de acciones (continua) | Mensual; 1 mes | Árboles, redes, métodos penalizados | Árboles y redes duplican el desempeño de la regresión lineal en primas de riesgo |
| Adrian, Boyarchenko y Giannone (2019) | Distribución del crecimiento del PIB condicionado a condiciones financieras | Trimestral; 1–4 trimestres | Regresión cuantílica | Las condiciones financieras afectan sobre todo la cola izquierda del crecimiento (*growth at risk*) |

Tres conclusiones de esta revisión orientan el diseño de la tesis:

1. **La evidencia a favor del ML no es unánime.** Cuando la variable objetivo es una crisis rara (binaria) y la muestra es pequeña, modelos simples como el logit compiten bien (Beutel et al., 2019). Las ganancias del ML son más claras con variables continuas y relaciones no lineales (Medeiros et al., 2021; Aldasoro et al., 2025). La tesis se ubica en este segundo caso.
2. **Los métodos basados en árboles son los que mejor desempeño muestran** de forma recurrente en datos tabulares macrofinancieros de tamaño moderado.
3. **La interpretabilidad con valores de Shapley se ha vuelto estándar** para identificar los predictores de las crisis (Bluwstein et al., 2023), lo que justifica el uso de SHAP en esta tesis.

**Brecha que atiende la tesis.** La evidencia se concentra en economías avanzadas, sobre todo en Estados Unidos y Europa. Para economías emergentes, y en particular para México, la literatura de pronóstico de índices de estrés con ML es escasa [completar con una búsqueda en Banxico Working Papers, CEMLA y revistas latinoamericanas, por ejemplo *El Trimestre Económico*, *Estudios Económicos* y *Latin American Journal of Central Banking*]. El caso mexicano tiene rasgos propios: alta sensibilidad al estrés externo, un tipo de cambio flexible que absorbe choques, y un mercado de deuda gubernamental con alta participación de inversionistas extranjeros. Estos rasgos hacen la pregunta relevante y no trivialmente transferible desde la evidencia de economías avanzadas.

> **Nota del revisor.** La revisión de literatura mexicana es la laguna más visible de este borrador. Un sinodal de Banxico o de la academia local preguntará qué se ha hecho en México. Prioridad alta: localizar al menos 3 a 5 trabajos sobre índices de estrés o de condiciones financieras en México y América Latina, aunque no usen ML.

---

## 2.6 Interpretabilidad de los modelos

### 2.6.1 El problema de la "caja negra" en la ciencia de datos financieros

Un modelo lineal tiene interpretación directa: $\partial \hat{y}/\partial w_j = \beta_j$. Un ensamble de cientos de árboles o una red neuronal no la tiene: la función $\hat{f}$ es una composición opaca de miles de parámetros. En aplicaciones de estabilidad financiera la opacidad es problemática por tres razones:

1. **Rendición de cuentas.** Una autoridad no puede justificar una acción de política con base en una señal que no puede explicar.
2. **Detección de errores.** Un modelo puede alcanzar buen desempeño apoyándose en relaciones espurias o en fugas de información. La interpretabilidad es una herramienta de diagnóstico.
3. **Valor económico.** Más allá del pronóstico, interesa saber *qué variables anticipan* el estrés: las señales tempranas.

Existen dos posturas en la literatura. Una propone usar modelos interpretables por construcción cuando el costo en precisión es pequeño (Rudin, 2019). La otra propone métodos *post hoc* que explican modelos complejos ya entrenados (Molnar, 2022). Esta tesis adopta la segunda, con SHAP como herramienta principal, y reconoce sus limitaciones (sección 2.6.4).

### 2.6.2 Teoría de juegos cooperativos: fundamentación de los valores de Shapley

Considere un juego cooperativo con un conjunto de jugadores $\mathcal{N} = \{1, \dots, P\}$ y una función característica $v: 2^{\mathcal{N}} \to \mathbb{R}$ que asigna a cada coalición $\mathcal{S} \subseteq \mathcal{N}$ el valor que obtiene cooperando, con $v(\varnothing) = 0$. El **valor de Shapley** (Shapley, 1953) del jugador $j$ es su contribución marginal promedio sobre todos los órdenes posibles de formación de la coalición:

$$
\phi_j(v) = \sum_{\mathcal{S} \subseteq \mathcal{N}\setminus\{j\}} \frac{|\mathcal{S}|!\,(P - |\mathcal{S}| - 1)!}{P!}\Big[v(\mathcal{S}\cup\{j\}) - v(\mathcal{S})\Big].
$$

Es la **única** regla de reparto que satisface simultáneamente cuatro axiomas:

1. **Eficiencia:** $\sum_{j=1}^{P}\phi_j = v(\mathcal{N})$. Todo el valor se reparte.
2. **Simetría:** si $v(\mathcal{S}\cup\{i\}) = v(\mathcal{S}\cup\{j\})$ para toda $\mathcal{S}$ que no contiene a $i$ ni a $j$, entonces $\phi_i = \phi_j$.
3. **Jugador nulo:** si $v(\mathcal{S}\cup\{j\}) = v(\mathcal{S})$ para toda $\mathcal{S}$, entonces $\phi_j = 0$.
4. **Aditividad:** $\phi_j(v + w) = \phi_j(v) + \phi_j(w)$.

### 2.6.3 Valores SHAP: descomposición de las contribuciones a cada pronóstico

Lundberg y Lee (2017) trasladan el valor de Shapley a la explicación de predicciones. Los "jugadores" son los predictores, el "juego" es la predicción de una observación $\mathbf{w}$, y la función característica es el valor esperado de la predicción cuando solo se conocen los predictores de $\mathcal{S}$:

$$
v_{\mathbf{w}}(\mathcal{S}) = \mathbb{E}\big[\hat{f}(\mathbf{W}) \mid \mathbf{W}_{\mathcal{S}} = \mathbf{w}_{\mathcal{S}}\big].
$$

La predicción se descompone de forma **aditiva** y exacta:

$$
\hat{f}(\mathbf{w}) = \phi_0 + \sum_{j=1}^{P}\phi_j(\mathbf{w}), \qquad \phi_0 = \mathbb{E}[\hat{f}(\mathbf{W})].
$$

Para la tesis, $\phi_j(\mathbf{w}_t)$ responde a la pregunta: *¿cuánto movió la variable $j$ el pronóstico del estrés a $t+h$, respecto del pronóstico promedio?* A partir de los valores individuales se construyen medidas globales, como la importancia media absoluta $\bar{I}_j = \frac{1}{n}\sum_t |\phi_j(\mathbf{w}_t)|$, y gráficas de dependencia de $\phi_j$ contra $w_j$, que revelan no linealidades y umbrales.

**TreeSHAP.** El cálculo exacto requiere evaluar $2^P$ coaliciones. Para modelos de árboles, Lundberg et al. (2020) desarrollan un algoritmo exacto en tiempo polinomial, $O(T_{\text{árb}}\, L\, D^2)$ (número de árboles × máximo de hojas × profundidad²), aplicable directamente a RF y XGBoost. Para el MLP se usan aproximaciones (KernelSHAP o DeepSHAP), que son más costosas y menos precisas.

**Uso en el análisis de episodios.** Al descomponer los pronósticos emitidos *antes* de cada episodio de estrés (por ejemplo, el pronóstico emitido en mediados de 2008 para finales de 2008), se puede identificar qué variables impulsaron la señal en cada caso. Así se compara si los detonantes fueron cambiarios, de deuda o externos, y se vincula el análisis con la narrativa histórica (sección 2.8).

### 2.6.4 Limitaciones de SHAP: variables correlacionadas, agrupación y no causalidad

1. **Predictores correlacionados.** Calcular $v_{\mathbf{w}}(\mathcal{S})$ exige suponer cómo se distribuyen las variables ausentes. La versión *intervencional*, que usa TreeSHAP por defecto,
   $$
   v_{\mathbf{w}}^{\text{int}}(\mathcal{S}) = \mathbb{E}_{\mathbf{W}_{\bar{\mathcal{S}}}}\big[\hat{f}(\mathbf{w}_{\mathcal{S}}, \mathbf{W}_{\bar{\mathcal{S}}})\big],
   $$
   rompe las correlaciones y evalúa el modelo en combinaciones que nunca ocurren en los datos. La versión *observacional* (condicional) respeta la dependencia, pero es difícil de estimar (Aas, Jullum y Løland, 2021). En esta tesis el problema es agudo: **los rezagos del índice están fuertemente correlacionados entre sí**, y las variables de mercado lo están con el propio índice, porque lo componen.
2. **Agrupación de variables.** Una solución práctica, aprovechando la aditividad, es sumar los valores SHAP por grupos económicamente coherentes: "rezagos del IEF-Mx", "segmento cambiario", "segmento de deuda", "riesgo país". Se reporta la contribución del grupo, $\phi_G = \sum_{j \in G}\phi_j$, que es mucho más estable que las contribuciones individuales.
3. **No causalidad.** SHAP explica *el modelo*, no *la economía*. Que una variable tenga un valor SHAP alto significa que el modelo la usa para pronosticar, no que cause el estrés. La interpretación debe formularse en términos predictivos ("señal temprana"), nunca causales.
4. **Inestabilidad entre ventanas.** En un esquema *walk-forward* el modelo se reestima en cada paso, y la importancia de las variables puede cambiar entre ventanas. Conviene reportar SHAP por subperiodo.

> **Nota del revisor.** El índice habla de "análisis forense de los detonantes de crisis". La palabra "forense" sugiere atribución causal, que SHAP no permite. Se recomienda "análisis de las señales que anticiparon cada episodio". Además, si el modelo usa como predictores las mismas variables con las que se construyó el IEF-Mx, una parte de la importancia SHAP será mecánica. Hay que discutirlo.

---

## 2.7 Validación y evaluación de pronósticos

### 2.7.1 Validación temporal: esquemas *walk-forward*

La validación cruzada con particiones aleatorias (*k-fold*) supone observaciones intercambiables. Con series de tiempo esto viola la dependencia y permite que el modelo "vea el futuro" (Bergmeir y Benítez, 2012). La evaluación debe simular el uso real del modelo: **estimar solo con el pasado y pronosticar el futuro** (Tashman, 2000).

Sea $R$ el tamaño de la ventana inicial de estimación y $P$ el número de pronósticos fuera de muestra, con $R + P + h - 1 = T$. En cada origen $t = R, \dots, T-h$:

- **Ventana expansiva (recursiva):** se estima con $\{1, \dots, t\}$. Usa toda la información disponible y es la más eficiente si el proceso es estable.
- **Ventana móvil (*rolling*):** se estima con $\{t - R + 1, \dots, t\}$. Se adapta a cambios estructurales, pero usa menos datos.
- **Ventana fija:** se estima una sola vez con $\{1, \dots, R\}$.

**Ajuste de hiperparámetros sin contaminar la prueba.** Dentro de cada ventana de entrenamiento se reserva su último tramo como validación (validación anidada temporal). Los hiperparámetros se eligen ahí, y el periodo de prueba no se usa nunca para elegir nada.

**Separación entre entrenamiento y prueba (*gap*).** Con objetivo $S_{t+h}$, el último par de entrenamiento utilizable en el origen $t$ es $(\mathbf{w}_{t-h}, S_t)$. Incluir $(\mathbf{w}_{t-h+1}, S_{t+1})$ sería usar información futura. Las etiquetas del entrenamiento deben estar observadas en $t$.

### 2.7.2 Fuga de información (*data leakage*)

Hay fuga de información cuando el modelo usa, durante el entrenamiento o la evaluación, información que no estaría disponible en el momento de pronosticar (Kaufman, Rosset, Perlich y Stitelman, 2012). Sus efectos son resultados fuera de muestra optimistas que no se replican en la práctica. En esta tesis las fuentes concretas son:

| Fuente | Mecanismo | Mitigación |
| :--- | :--- | :--- |
| Construcción del índice | Media, desviación, cargas del PCA/Kernel PCA y extremos Min-Max estimados con 2005–2024 | Reconstruir el IEF-Mx en cada origen con ventana expansiva, o demostrar que los resultados no cambian |
| Estandarización de predictores | Escalar con estadísticos de toda la muestra | Ajustar el escalador solo en la ventana de entrenamiento (`Pipeline` de scikit-learn) |
| Etiquetas solapadas | Usar pares cuyo objetivo $S_{t+k}$, $k \ge 1$, aún no se observa | Separación de $h$ periodos (sección 2.7.1) |
| Selección de hiperparámetros o de modelo | Elegir con base en el desempeño en prueba | Validación anidada; prueba "intocable" |
| Selección de variables | Elegir las variables con correlaciones calculadas en toda la muestra | Selección dentro de cada ventana o definida *a priori* por teoría |
| Disponibilidad de datos | Usar datos publicados con rezago como si estuvieran disponibles en $t$ | Alinear cada serie a su fecha de publicación |

> **Nota del revisor.** La primera fila es la más delicada y la más fácil de pasar por alto. Si el IEF-Mx se construye una sola vez con toda la muestra y después se pronostica, tanto el objetivo como los predictores rezagados contienen información del futuro, a través de las cargas y de la estandarización. Esto beneficia por igual a todos los modelos, pero infla los niveles de desempeño reportados. Se recomienda al menos un ejercicio de robustez con el índice construido en tiempo real.

### 2.7.3 Métricas de error de pronóstico

Para cada modelo $m$ y horizonte $h$, con errores $e_{m,t+h}$ en los $P$ orígenes de pronóstico:

$$
\text{RMSE}_m = \sqrt{\frac{1}{P}\sum_{t} e_{m,t+h}^2}, \qquad \text{MAE}_m = \frac{1}{P}\sum_t |e_{m,t+h}|.
$$

Para comparar modelos conviene usar **métricas relativas al benchmark** $b$:

$$
U_m = \frac{\text{RMSE}_m}{\text{RMSE}_b} \quad (\text{tipo Theil}), \qquad R^2_{OOS} = 1 - \frac{\sum_t e_{m,t+h}^2}{\sum_t e_{b,t+h}^2}.
$$

El $R^2$ fuera de muestra (Campbell y Thompson, 2008) es positivo si el modelo supera al benchmark. Si el interés está en los episodios de estrés, conviene complementar con:

- **Métricas condicionales al régimen:** el RMSE calculado solo en los meses en que $S_{t+h}$ supera un umbral (por ejemplo, su percentil 80 de la ventana de entrenamiento).
- **Capacidad de clasificación:** convertir el pronóstico en una señal binaria $\mathbb{1}\{\hat{S}_{t+h\mid t} > \tau\}$ y evaluar la tasa de aciertos, la de falsas alarmas y el área bajo la curva ROC.
- **Pérdida cuantílica** (Koenker y Bassett, 1978), si se pronostican cuantiles en la línea de Aldasoro et al. (2025):
  $$
  \rho_\alpha(e) = e\,\big(\alpha - \mathbb{1}\{e < 0\}\big).
  $$

### 2.7.4 Comparación estadística de pronósticos: la prueba de Diebold-Mariano

Una diferencia en el RMSE puede deberse al azar muestral. Diebold y Mariano (1995) proponen contrastar la igualdad de la precisión esperada. Se define el diferencial de pérdida entre el modelo $m$ y el benchmark $b$:

$$
d_t = \ell(e_{m,t+h}) - \ell(e_{b,t+h}), \qquad H_0: \mathbb{E}[d_t] = 0.
$$

El estadístico es

$$
\text{DM} = \frac{\bar{d}}{\sqrt{\hat{\sigma}^2_{LR}/P}} \;\overset{a}{\sim}\; \mathcal{N}(0,1), \qquad \bar{d} = \frac{1}{P}\sum_t d_t,
$$

donde $\hat{\sigma}^2_{LR}$ es un estimador de la varianza de largo plazo de $d_t$. Como los pronósticos a $h$ pasos se solapan, $d_t$ tiene autocorrelación hasta el rezago $h-1$ aun bajo $H_0$ (sección 2.4.4), y la varianza de largo plazo debe incluir esas autocovarianzas:

$$
\hat{\sigma}^2_{LR} = \hat{\gamma}_0 + 2\sum_{k=1}^{h-1}\hat{\gamma}_k, \qquad \hat{\gamma}_k = \frac{1}{P}\sum_{t=k+1}^{P}(d_t - \bar{d})(d_{t-k} - \bar{d}).
$$

Si este estimador resulta negativo en muestras pequeñas, se usa el núcleo de Bartlett (Newey y West, 1987).

**Corrección para muestras pequeñas y horizontes solapados.** Harvey, Leybourne y Newbold (1997) muestran que la prueba DM rechaza en exceso cuando $P$ es pequeño y $h > 1$. Proponen el estadístico corregido

$$
\text{DM}^{*} = \text{DM}\cdot\sqrt{\frac{P + 1 - 2h + h(h-1)/P}{P}} \;\sim\; t_{P-1},
$$

que se compara con la distribución $t$ de Student con $P-1$ grados de libertad. **Esta es la versión que debe usarse en la tesis**, dado el tamaño de muestra.

**Extensiones relevantes.**

- **Modelos anidados.** Si el modelo alternativo anida al benchmark (por ejemplo, un AR frente a un ARX), la prueba DM no tiene la distribución estándar bajo $H_0$. Clark y West (2007) proponen un ajuste.
- **Incertidumbre de estimación.** Giacomini y White (2006) formulan una prueba de *habilidad predictiva condicional* válida con ventanas móviles, que incorpora la incertidumbre de estimación.
- **Comparaciones múltiples.** Al comparar cuatro modelos, dos horizontes y dos índices hay 16 pares contra el benchmark, y algunos "rechazos" pueden ser falsos positivos. El *Model Confidence Set* (Hansen, Lunde y Nason, 2011) identifica el subconjunto de modelos estadísticamente indistinguibles del mejor.

> **Nota del revisor (potencia estadística).** Con $T = 240$, una ventana inicial de, por ejemplo, 120 meses y $h = 6$, se obtienen alrededor de $P \approx 115$ pronósticos, pero los efectivamente independientes son muchos menos por el solapamiento y la persistencia del índice. Además, el periodo de prueba contendrá quizá uno o dos episodios graves (2020 y, según la definición, 2022–2023). Es muy posible que la prueba DM **no rechace** aunque el ML tenga menor RMSE. Conviene anticiparlo: la tesis debe presentar el "no rechazo" como resultado honesto y complementarlo con análisis por episodio, en lugar de forzar la conclusión de superioridad. Además, la hipótesis del protocolo ("los modelos de ML superan...") debería formularse en términos contrastables: por ejemplo, "$\text{RMSE}_{ML} < \text{RMSE}_{ARIMA}$ con significancia según DM-HLN al 5 %".

---

## 2.8 Contexto histórico de los episodios de estrés en México

Esta sección vincula el análisis cuantitativo con la narrativa económica. Sirve para la validación del IEF-Mx (¿identifica los episodios conocidos?) y para la interpretación de los pronósticos y de los valores SHAP. Las cifras deben confirmarse con los Reportes de Estabilidad Financiera (REF) y los Informes Trimestrales del Banco de México de cada periodo.

### 2.8.1 La crisis financiera global (2008–2009)

**Origen.** El estrés fue externo: la crisis hipotecaria de Estados Unidos y la quiebra de Lehman Brothers en septiembre de 2008 provocaron una contracción global de la liquidez y una huida hacia activos seguros.

**Transmisión a México.**
- **Mercado cambiario.** El peso se depreció abruptamente en el último trimestre de 2008 [verificar magnitud; aproximadamente de 10–11 a más de 14 pesos por dólar].
- **Derivados cambiarios.** Varias empresas no financieras registraron pérdidas cuantiosas en posiciones de derivados cambiarios [verificar casos citados en el REF].
- **Liquidez.** Hubo un deterioro de la liquidez en los mercados de deuda gubernamental y corporativa.
- **Mercado accionario.** El índice accionario cayó.

**Respuesta de las autoridades.** Hubo subastas de dólares de la Comisión de Cambios y una línea *swap* con la Reserva Federal por hasta 30 mil millones de dólares (octubre de 2008), además de medidas de liquidez en moneda nacional y apoyos para el mercado de deuda corporativa de corto plazo [verificar].

**Huella esperada en los segmentos del IEMF.** Estrés alto y simultáneo en los segmentos cambiario, de derivados, accionario y de riesgo país; estrés moderado en las instituciones de crédito.

### 2.8.2 La pandemia de COVID-19 (2020)

**Origen.** El choque sanitario global de marzo de 2020 provocó una huida generalizada de activos de mercados emergentes. En México se sumaron el desplome de los precios del petróleo y la reducción de la calificación crediticia soberana y de Pemex [verificar fechas y agencias].

**Transmisión.**
- **Mercado cambiario.** El peso tuvo una de sus mayores depreciaciones en pocas semanas [verificar; aproximadamente de 19 a más de 24 pesos por dólar].
- **Deuda.** Los inversionistas extranjeros vendieron valores gubernamentales, las tasas de interés de largo plazo subieron, la curva se empinó y aumentaron los diferenciales de compra-venta.

**Respuesta.** La Reserva Federal reactivó la línea *swap* por hasta 60 mil millones de dólares. Banxico redujo su tasa y anunció en abril de 2020 un paquete de medidas para proveer liquidez y promover el buen funcionamiento de los mercados [verificar].

**Huella esperada.** Pico muy pronunciado y de corta duración en los segmentos cambiario, de deuda y de riesgo país. Como la normalización fue relativamente rápida, el episodio pone a prueba la capacidad de los modelos para anticipar choques abruptos.

### 2.8.3 Restricción monetaria global e inflación (2022–2023)

**Origen.** La inflación global posterior a la pandemia llevó a un ciclo de alzas de tasas sin precedentes recientes en la Reserva Federal. Banxico elevó su tasa objetivo hasta 11.25 % [verificar fecha]. En marzo de 2023 se sumó la tensión bancaria en Estados Unidos (Silicon Valley Bank) y en Europa (Credit Suisse).

**Transmisión a México.** El episodio se caracterizó por aumentos de tasas de interés y volatilidad en los mercados de deuda. En cambio, el peso mostró fortaleza relativa durante buena parte de 2023, favorecida por el diferencial de tasas. El contagio de la tensión bancaria de 2023 al sistema bancario mexicano fue limitado [verificar con el REF del primer semestre de 2023].

**Huella esperada.** Estrés *moderado* y concentrado en el segmento de deuda, no un episodio sistémico comparable con 2008 o 2020. Es un caso útil para evaluar falsas alarmas: un índice que incorpore tasas en niveles podría sobrestimar el estrés de este periodo (ver la nota de la sección 2.2.3).

### 2.8.4 Otros episodios a considerar

Para la validación del IEF-Mx y el análisis de falsas alarmas conviene revisar también episodios de estrés moderado:

- el *taper tantrum* (mayo–junio de 2013);
- la caída de los precios del petróleo (2014–2016);
- la elección presidencial de Estados Unidos y la incertidumbre comercial por el TLCAN (noviembre de 2016 – 2017);
- la cancelación del aeropuerto de Texcoco (octubre de 2018).

> **Nota del revisor.** Con 240 observaciones, la muestra contiene solo dos episodios sistémicos (2008 y 2020). Si la ventana inicial de entrenamiento abarca 2005–2014, el modelo aprenderá de un solo episodio grave (2008) y se evaluará esencialmente en otro (2020). Es la debilidad muestral central de la tesis. Debe declararse abiertamente en la sección de alcance y discutirse en las conclusiones como límite a la generalización de los resultados.

---

## Síntesis del capítulo y vínculo con la metodología

| Elemento teórico | Implicación metodológica (capítulos 3–5) |
| :--- | :--- |
| El estrés es continuo, contemporáneo y distinto del riesgo sistémico y de las crisis | La variable objetivo es el nivel del IEF-Mx; se reportan además métricas por episodio |
| El PCA extrae un factor común; el Kernel PCA permite no linealidad | Dos especificaciones del IEF-Mx, con normalización de signo y sensibilidad a $\gamma$ |
| El Min-Max depende de los extremos muestrales | Se modela el índice antes del escalamiento o se escala con la ventana de entrenamiento |
| Las series financieras tienen colas pesadas, volatilidad agrupada y regímenes | Se justifica la no linealidad del ML; se reportan errores por régimen |
| El ARIMA es un benchmark parsimonioso; el paseo aleatorio es el umbral mínimo | Benchmarks: paseo aleatorio, AR/ARIMA y, recomendado, un lineal con las mismas variables (ARX/VAR) |
| Pronóstico directo frente a iterado | Modelos por horizonte; errores MA($h-1$) considerados en la inferencia |
| RF, XGBoost y MLP controlan la varianza con mecanismos distintos; los árboles no extrapolan | Ajuste de hiperparámetros con validación temporal; discusión de los picos fuera de rango |
| SHAP descompone los pronósticos de forma aditiva, pero sufre con predictores correlacionados | SHAP agrupado por segmento; interpretación predictiva, no causal |
| La evaluación exige *walk-forward*, ausencia de fuga y pruebas formales | Ventana expansiva, DM con corrección HLN, Clark-West para modelos anidados |

---

## Lista de pendientes para la versión 2

1. **[Alta]** Verificar con el REF de Banxico: número de variables y segmentos del IEMF, escala publicada y fecha de inicio de la serie.
2. **[Alta]** Confirmar la existencia, la metodología (¿filtro de Kalman?) y la fuente oficial del ICF de Banxico.
3. **[Alta]** Revisión de literatura sobre índices de estrés y condiciones financieras en México y América Latina (sección 2.5.4).
4. **[Alta]** Decidir si se incorpora un benchmark lineal con las mismas variables (ARX/VAR) además del ARIMA. Si se incorpora, actualizar los objetivos y la hipótesis del protocolo.
5. **[Media]** Verificar las cifras de los episodios (tipos de cambio, montos de las líneas *swap*, fechas de las medidas) en los REF correspondientes.
6. **[Media]** Revisar la métrica exacta de mejora reportada por Aldasoro et al. (2025).
7. **[Media]** Redactar la hipótesis en forma contrastable (métrica y prueba estadística).
8. **[Baja]** Homogeneizar la terminología: "aprendizaje automático" frente a "machine learning" (elegir uno y usarlo de forma consistente).

### Correspondencia con el índice original

| Índice original | Este borrador |
| :--- | :--- |
| 2.1.1–2.1.3 y viñeta "Definición de estrés sistémico..." | 2.1.1 (la viñeta se integró ahí), 2.1.2 (se añadió el Kernel PCA), 2.1.3 |
| 2.2.1–2.2.3 y "2.2.1 Relación con otros indicadores (ICF)" | 2.2.1, 2.2.2; el ICF y la divergencia IEMF–ICF se fusionaron en 2.2.3 |
| 2.3.1–2.3.2 | 2.3.1–2.3.2 |
| "Modelos econométricos clásicos" (2.4.1, 2.4.2 y viñeta) | 2.4.1 (paseo aleatorio, AR, ARIMAX), 2.4.2 (ARIMA/SARIMA), 2.4.3 (VAR/VECM), 2.4.4 (directo frente a iterado) |
| "2.4 Aprendizaje automático" (2.5.1–2.5.3 y viñeta de literatura) | 2.5.1–2.5.3 y 2.5.4 (evidencia empírica) |
| "2.6 Validación y evaluación" (2.6.1–2.6.3 y viñetas) | Se dividió en **2.6 Interpretabilidad** (2.6.1–2.6.4) y **2.7 Validación y evaluación** (2.7.1–2.7.4) |
| "9. Contexto de los episodios de estrés" | 2.8 |

---

## Referencias

Aas, K., Jullum, M., & Løland, A. (2021). Explaining individual predictions when features are dependent: More accurate approximations to Shapley values. *Artificial Intelligence, 298*, Artículo 103502. https://doi.org/10.1016/j.artint.2021.103502

Adrian, T., Boyarchenko, N., & Giannone, D. (2019). Vulnerable growth. *American Economic Review, 109*(4), 1263–1289. https://doi.org/10.1257/aer.20161923

Akaike, H. (1974). A new look at the statistical model identification. *IEEE Transactions on Automatic Control, 19*(6), 716–723. https://doi.org/10.1109/TAC.1974.1100705

Aldasoro, I., Hördahl, P., Schrimpf, A., & Zhu, S. (2025). *Predicting financial market stress with machine learning* (BIS Working Papers No. 1250). Bank for International Settlements. https://www.bis.org/publ/work1250.htm

Allen, F., & Gale, D. (2000). Financial contagion. *Journal of Political Economy, 108*(1), 1–33. https://doi.org/10.1086/262109

Ang, A., & Timmermann, A. (2012). Regime changes and financial markets. *Annual Review of Financial Economics, 4*, 313–337. https://doi.org/10.1146/annurev-financial-110311-101808

Balakrishnan, R., Danninger, S., Elekdag, S., & Tytell, I. (2011). The transmission of financial stress from advanced to emerging economies. *Emerging Markets Finance and Trade, 47*(sup2), 40–68. https://doi.org/10.2753/REE1540-496X4703S203

Banco de México. (s. f.). *Reporte de Estabilidad Financiera* [Publicación semestral]. https://www.banxico.org.mx [completar con las ediciones específicas citadas]

Basel Committee on Banking Supervision. (2018). *Stress testing principles*. Bank for International Settlements. https://www.bis.org/bcbs/publ/d450.htm

Bergmeir, C., & Benítez, J. M. (2012). On the use of cross-validation for time series predictor evaluation. *Information Sciences, 191*, 192–213. https://doi.org/10.1016/j.ins.2011.12.028

Beutel, J., List, S., & von Schweinitz, G. (2019). Does machine learning help us predict banking crises? *Journal of Financial Stability, 45*, Artículo 100693. https://doi.org/10.1016/j.jfs.2019.100693

Bloom, N. (2009). The impact of uncertainty shocks. *Econometrica, 77*(3), 623–685. https://doi.org/10.3982/ECTA6248

Bluwstein, K., Buckmann, M., Joseph, A., Kapadia, S., & Şimşek, Ö. (2023). Credit growth, the yield curve and financial crisis prediction: Evidence from a machine learning approach. *Journal of International Economics, 145*, Artículo 103773. https://doi.org/10.1016/j.jinteco.2023.103773

Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics, 31*(3), 307–327. https://doi.org/10.1016/0304-4076(86)90063-1

Borio, C., & Drehmann, M. (2009). Assessing the risk of banking crises – revisited. *BIS Quarterly Review*, marzo, 29–46.

Borio, C., Drehmann, M., & Tsatsaronis, K. (2014). Stress-testing macro stress testing: Does it live up to expectations? *Journal of Financial Stability, 12*, 3–15. https://doi.org/10.1016/j.jfs.2013.06.001

Box, G. E. P., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). *Time series analysis: Forecasting and control* (5.ª ed.). Wiley.

Breiman, L. (1996). Bagging predictors. *Machine Learning, 24*(2), 123–140. https://doi.org/10.1007/BF00058655

Breiman, L. (2001a). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/10.1023/A:1010933404324

Breiman, L. (2001b). Statistical modeling: The two cultures. *Statistical Science, 16*(3), 199–231. https://doi.org/10.1214/ss/1009213726

Brunnermeier, M. K., & Pedersen, L. H. (2009). Market liquidity and funding liquidity. *The Review of Financial Studies, 22*(6), 2201–2238. https://doi.org/10.1093/rfs/hhn098

Campbell, J. Y., & Thompson, S. B. (2008). Predicting excess stock returns out of sample: Can anything beat the historical average? *The Review of Financial Studies, 21*(4), 1509–1531. https://doi.org/10.1093/rfs/hhm055

Cardarelli, R., Elekdag, S., & Lall, S. (2011). Financial stress and economic contractions. *Journal of Financial Stability, 7*(2), 78–97. https://doi.org/10.1016/j.jfs.2010.01.005

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. En *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). ACM. https://doi.org/10.1145/2939672.2939785

Clark, T. E., & West, K. D. (2007). Approximately normal tests for equal predictive accuracy in nested models. *Journal of Econometrics, 138*(1), 291–311. https://doi.org/10.1016/j.jeconom.2006.05.023

Cont, R. (2001). Empirical properties of asset returns: Stylized facts and statistical issues. *Quantitative Finance, 1*(2), 223–236. https://doi.org/10.1080/713665670

Cybenko, G. (1989). Approximation by superpositions of a sigmoidal function. *Mathematics of Control, Signals and Systems, 2*(4), 303–314. https://doi.org/10.1007/BF02551274

De Bandt, O., & Hartmann, P. (2000). *Systemic risk: A survey* (ECB Working Paper No. 35). European Central Bank.

Dickey, D. A., & Fuller, W. A. (1979). Distribution of the estimators for autoregressive time series with a unit root. *Journal of the American Statistical Association, 74*(366a), 427–431. https://doi.org/10.1080/01621459.1979.10482531

Diebold, F. X., & Mariano, R. S. (1995). Comparing predictive accuracy. *Journal of Business & Economic Statistics, 13*(3), 253–263. https://doi.org/10.1080/07350015.1995.10524599

Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. *Econometrica, 50*(4), 987–1007. https://doi.org/10.2307/1912773

Forbes, K. J., & Rigobon, R. (2002). No contagion, only interdependence: Measuring stock market comovements. *The Journal of Finance, 57*(5), 2223–2261. https://doi.org/10.1111/0022-1082.00494

Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. *The Annals of Statistics, 29*(5), 1189–1232. https://doi.org/10.1214/aos/1013203451

Giacomini, R., & White, H. (2006). Tests of conditional predictive ability. *Econometrica, 74*(6), 1545–1578. https://doi.org/10.1111/j.1468-0262.2006.00718.x

Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep learning*. MIT Press.

Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? En *Advances in Neural Information Processing Systems 35* (Datasets and Benchmarks Track).

Gu, S., Kelly, B., & Xiu, D. (2020). Empirical asset pricing via machine learning. *The Review of Financial Studies, 33*(5), 2223–2273. https://doi.org/10.1093/rfs/hhaa009

Hakkio, C. S., & Keeton, W. R. (2009). Financial stress: What is it, how can it be measured, and why does it matter? *Economic Review, Federal Reserve Bank of Kansas City, 94*(2), 5–50.

Hamilton, J. D. (1989). A new approach to the economic analysis of nonstationary time series and the business cycle. *Econometrica, 57*(2), 357–384. https://doi.org/10.2307/1912559

Hansen, P. R., Lunde, A., & Nason, J. M. (2011). The model confidence set. *Econometrica, 79*(2), 453–497. https://doi.org/10.3982/ECTA5771

Harvey, A. C. (1989). *Forecasting, structural time series models and the Kalman filter*. Cambridge University Press.

Harvey, D., Leybourne, S., & Newbold, P. (1997). Testing the equality of prediction mean squared errors. *International Journal of Forecasting, 13*(2), 281–291. https://doi.org/10.1016/S0169-2070(96)00719-4

Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning: Data mining, inference, and prediction* (2.ª ed.). Springer.

Holló, D., Kremer, M., & Lo Duca, M. (2012). *CISS – A composite indicator of systemic stress in the financial system* (ECB Working Paper No. 1426). European Central Bank.

Holopainen, M., & Sarlin, P. (2017). Toward robust early-warning models: A horse race, ensembles and model uncertainty. *Quantitative Finance, 17*(12), 1933–1963. https://doi.org/10.1080/14697688.2017.1357972

Hornik, K., Stinchcombe, M., & White, H. (1989). Multilayer feedforward networks are universal approximators. *Neural Networks, 2*(5), 359–366. https://doi.org/10.1016/0893-6080(89)90020-8

Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and practice* (3.ª ed.). OTexts. https://otexts.com/fpp3/

Illing, M., & Liu, Y. (2006). Measuring financial stress in a developed country: An application to Canada. *Journal of Financial Stability, 2*(3), 243–265. https://doi.org/10.1016/j.jfs.2006.06.002

International Monetary Fund, Bank for International Settlements, & Financial Stability Board. (2009). *Guidance to assess the systemic importance of financial institutions, markets and instruments: Initial considerations* [Informe a los ministros de finanzas y gobernadores de bancos centrales del G20].

Johansen, S. (1991). Estimation and hypothesis testing of cointegration vectors in Gaussian vector autoregressive models. *Econometrica, 59*(6), 1551–1580. https://doi.org/10.2307/2938278

Jolliffe, I. T. (2002). *Principal component analysis* (2.ª ed.). Springer.

Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering, 82*(1), 35–45. https://doi.org/10.1115/1.3662552

Kaminsky, G., Lizondo, S., & Reinhart, C. M. (1998). Leading indicators of currency crises. *IMF Staff Papers, 45*(1), 1–48. https://doi.org/10.2307/3867328

Kaufman, S., Rosset, S., Perlich, C., & Stitelman, O. (2012). Leakage in data mining: Formulation, detection, and avoidance. *ACM Transactions on Knowledge Discovery from Data, 6*(4), Artículo 15. https://doi.org/10.1145/2382577.2382579

Kingma, D. P., & Ba, J. (2015). Adam: A method for stochastic optimization. En *3rd International Conference on Learning Representations (ICLR)*. https://arxiv.org/abs/1412.6980

Kliesen, K. L., Owyang, M. T., & Vermann, E. K. (2012). Disentangling diverse measures: A survey of financial stress indexes. *Federal Reserve Bank of St. Louis Review, 94*(5), 369–397.

Knight, F. H. (1921). *Risk, uncertainty and profit*. Houghton Mifflin.

Koenker, R., & Bassett, G. (1978). Regression quantiles. *Econometrica, 46*(1), 33–50. https://doi.org/10.2307/1913643

Kwiatkowski, D., Phillips, P. C. B., Schmidt, P., & Shin, Y. (1992). Testing the null hypothesis of stationarity against the alternative of a unit root. *Journal of Econometrics, 54*(1–3), 159–178. https://doi.org/10.1016/0304-4076(92)90104-Y

Laeven, L., & Valencia, F. (2013). Systemic banking crises database. *IMF Economic Review, 61*(2), 225–270. https://doi.org/10.1057/imfer.2013.12

Longin, F., & Solnik, B. (2001). Extreme correlation of international equity markets. *The Journal of Finance, 56*(2), 649–676. https://doi.org/10.1111/0022-1082.00340

Lundberg, S. M., Erion, G., Chen, H., DeGrave, A., Prutkin, J. M., Nair, B., Katz, R., Himmelfarb, J., Bansal, N., & Lee, S.-I. (2020). From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence, 2*(1), 56–67. https://doi.org/10.1038/s42256-019-0138-9

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. En *Advances in Neural Information Processing Systems 30* (pp. 4765–4774).

Lütkepohl, H. (2005). *New introduction to multiple time series analysis*. Springer.

Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2018). Statistical and machine learning forecasting methods: Concerns and ways forward. *PLoS ONE, 13*(3), Artículo e0194889. https://doi.org/10.1371/journal.pone.0194889

Mandelbrot, B. (1963). The variation of certain speculative prices. *The Journal of Business, 36*(4), 394–419. https://doi.org/10.1086/294632

Marcellino, M., Stock, J. H., & Watson, M. W. (2006). A comparison of direct and iterated multistep AR methods for forecasting macroeconomic time series. *Journal of Econometrics, 135*(1–2), 499–526. https://doi.org/10.1016/j.jeconom.2005.07.020

Medeiros, M. C., Vasconcelos, G. F. R., Veiga, Á., & Zilberman, E. (2021). Forecasting inflation in a data-rich environment: The benefits of machine learning methods. *Journal of Business & Economic Statistics, 39*(1), 98–119. https://doi.org/10.1080/07350015.2019.1637745

Meese, R. A., & Rogoff, K. (1983). Empirical exchange rate models of the seventies: Do they fit out of sample? *Journal of International Economics, 14*(1–2), 3–24. https://doi.org/10.1016/0022-1996(83)90017-X

Meinshausen, N. (2006). Quantile regression forests. *Journal of Machine Learning Research, 7*, 983–999.

Molnar, C. (2022). *Interpretable machine learning: A guide for making black box models explainable* (2.ª ed.). https://christophm.github.io/interpretable-ml-book/

Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica, 55*(3), 703–708. https://doi.org/10.2307/1913610

Rudin, C. (2019). Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. *Nature Machine Intelligence, 1*(5), 206–215. https://doi.org/10.1038/s42256-019-0048-x

Schölkopf, B., Smola, A., & Müller, K.-R. (1998). Nonlinear component analysis as a kernel eigenvalue problem. *Neural Computation, 10*(5), 1299–1319. https://doi.org/10.1162/089976698300017467

Shapley, L. S. (1953). A value for n-person games. En H. W. Kuhn & A. W. Tucker (Eds.), *Contributions to the theory of games* (Vol. 2, pp. 307–317). Princeton University Press.

Shmueli, G. (2010). To explain or to predict? *Statistical Science, 25*(3), 289–310. https://doi.org/10.1214/10-STS330

Sims, C. A. (1980). Macroeconomics and reality. *Econometrica, 48*(1), 1–48. https://doi.org/10.2307/1912017

Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I., & Salakhutdinov, R. (2014). Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research, 15*, 1929–1958.

Tashman, L. J. (2000). Out-of-sample tests of forecasting accuracy: An analysis and review. *International Journal of Forecasting, 16*(4), 437–450. https://doi.org/10.1016/S0169-2070(00)00065-0

> **Nota sobre las referencias.** Las referencias corresponden a obras reales y ampliamente citadas, pero los DOI, las páginas y los volúmenes deben verificarse uno por uno antes de la entrega (por ejemplo, con Google Scholar o Crossref). Las fuentes de Banxico deben citarse con la edición específica del Reporte de Estabilidad Financiera que se consulte.
