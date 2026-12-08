# Informe técnico del Proyecto Integrador de Aula

**Asignatura:** Inteligencia Artificial 1  
**Título:** CanastaIA Colombia: sistema inteligente de análisis de inflación de alimentos  
**Tecnologías:** Python, Streamlit, scikit-learn, Plotly, TF-IDF y agente con herramientas  
**Fecha de corte del proyecto:** 4 de diciembre de 2026  
**Autores:** [Completar con los nombres de los integrantes]

## Resumen ejecutivo

El proyecto propone una aplicación web para consultar el comportamiento histórico de la inflación de alimentos en Colombia y experimentar con técnicas de inteligencia artificial. Se construyó con 93 observaciones mensuales de la serie de variación interanual de alimentos y bebidas no alcohólicas difundida a partir de estadísticas del Fondo Monetario Internacional, entre enero de 2019 y septiembre de 2026. La aplicación usa aprendizaje supervisado, redes neuronales, agrupamiento no supervisado y un asistente que combina recuperación documental con ejecución de herramientas. Su principal aporte es ofrecer información accesible e indicar claramente las limitaciones de los modelos.

## 1. Planteamiento del problema e impacto social (20%)

En Colombia, el aumento del costo de los alimentos se refleja en el presupuesto de millones de hogares. Sin embargo, es común confundir una variación de precios de un mes a otro con una variación respecto al mismo mes del año anterior, o confundir el índice general de precios con el componente alimentario. Un tablero académico que presente la información de manera comprensible puede ayudar a explicar conceptos, visualizar cambios históricos y fomentar el pensamiento crítico sobre las estimaciones de IA.

**Pregunta de investigación:** ¿Es posible construir un prototipo interactivo que analice la serie nacional de inflación de alimentos de Colombia, aplique modelos de aprendizaje automático, identifique periodos con comportamientos similares y responda dudas usando fuentes trazables?

**Objetivo general:** diseñar y validar un prototipo web, reproducible y orientado al contexto colombiano, que integre modelos predictivos y un asistente con herramientas.

**Objetivos específicos:** normalizar el dataset, entrenar y evaluar modelos supervisados y una red neuronal, agrupar meses mediante K-Means, implementar recuperación documental y aplicar principios de IA responsable.

**Población beneficiaria potencial:** estudiantes y personas interesadas en interpretar estadísticas nacionales, sin personalización demográfica ni afirmaciones de impacto causal.

## 2. Desarrollo técnico, GitHub y dataset (30%)

### 2.1. Datos

Los datos provienen de la serie FMI `IMF.CPI.FOOD.YOY.M` para Colombia, consultable en https://statisticsoftheworld.com/series/IMF.CPI.FOOD.YOY.M/colombia. Se descargaron conceptualmente de la tabla pública y se transcribieron al archivo CSV del proyecto, verificando 93 periodos consecutivos. No se generaron valores sintéticos ni se interpolaron faltantes.

El archivo tiene dos campos: `mes` en formato `YYYY-MM` e `inflacion_alimentos_yoy_pct` expresada como porcentaje. La función `cargar_datos` comprueba columnas, continuidad, duplicados, faltantes, valores numéricos y rangos plausibles. El corte final es 2026-09 y no se presenta como dato en vivo.

### 2.2. Ingeniería de características

Para cada observación en el mes `t` se usa la tasa conocida de ese mes y rezagos en `t-1`, `t-2`, `t-3`, `t-6` y `t-12`, además de cambio de tasa frente al mes anterior y transformaciones seno/coseno del mes objetivo `t+1`. La etiqueta es la tasa interanual reportada en el mes siguiente. Es una tarea de predicción un paso adelante, no de inferencia causal.

### 2.3. Aprendizaje supervisado y red neuronal

Se comparan tres modelos:

- **Regresión Ridge:** modelo lineal regularizado, útil como estimador interpretable y sensible a tendencias históricas.
- **Random Forest:** ensamble de árboles que modela relaciones no lineales sin requerir escalar variables.
- **MLP:** red neuronal con dos capas ocultas (24 y 12 neuronas), activación ReLU, datos escalados y regularización.

Los algoritmos se entrenan con el primer 80% de muestras útiles y se evalúan con el 20% final, sin barajar fechas. Se incorporó una **referencia ingenua**: suponer que la tasa del siguiente mes será igual a la última observada. Además se hace un backtesting en cuatro pliegues de fechas con `TimeSeriesSplit`. Los valores de ajuste son ilustrativos, no el resultado de una búsqueda extensa de hiperparámetros.

### 2.4. Aprendizaje no supervisado

K-Means recibe dos variables: tasa de inflación alimentaria interanual y variación de esa tasa frente al mes anterior. Los datos se estandarizan y se agrupan en tres conjuntos. Los nombres `Patron 1`, `Patron 2`, `Patron 3` se ordenan por el centro de tasa. Son patrones internos y no equivalen a una escala oficial de riesgo.

### 2.5. RAG y agente con herramientas

La base documental es un archivo JSON con fragmentos redactados a partir del DANE, el Banco de la República, el FMI, fuentes jurídicas colombianas y notas metodológicas propias. El módulo RAG convierte pregunta y documentos en vectores TF-IDF, calcula similitud del coseno y muestra los documentos relevantes con URLs. Sin credenciales genera una síntesis extractiva. Si se registra una clave privada de OpenAI en Streamlit Secrets, activa un modelo generativo que recibe solamente los fragmentos recuperados y exige citas. No se afirma que el modo local use un LLM.

El agente interpreta objetivos como "comparar 2022 y 2025", "estimar el mes siguiente", "mostrar patrones" o "explicar el IPC". Puede ejecutar varias herramientas en secuencia: `consultar_historico`, `pronosticar_con_ml`, `agrupar_kmeans` y `recuperar_documentos_y_responder`. Tiene autonomía acotada a reglas y funciones autorizadas; no ejecuta código arbitrario enviado por el usuario.

## 3. Demo funcional de la aplicación web (30%)

La interfaz está desarrollada en `app.py` con Streamlit y Plotly. Presenta cinco secciones: datos históricos, estimación, clustering, asistente y evaluación/ética. Incluye selección de modelos, modificación hipotética del último dato, comparación de errores, visualizaciones, tabla descargable y trazas de herramientas.

Para ejecutar la aplicación:

```bash
pip install -r requirements.txt
streamlit run app.py
```

La configuración de publicación está preparada para Streamlit Community Cloud (`app.py` en la raíz, `requirements.txt`, `.streamlit/config.toml`). **El alojamiento público debe conectarse a una cuenta de GitHub del estudiante; no está realizado en este documento.** El despliegue debe probarse manualmente antes de entregar los enlaces.

## 4. Resultados comprobados

Se ejecutó la rutina de análisis sobre 93 registros y se obtuvieron los siguientes errores en el conjunto temporal de prueba:

| Sistema | MAE (puntos porcentuales) | RMSE | R2 |
|---|---:|---:|---:|
| Base ingenua | **0.575** | 0.651 | 0.133 |
| Random Forest | 0.600 | 0.703 | -0.012 |
| MLP | 0.668 | 0.831 | -0.412 |
| Ridge | 0.756 | 0.967 | -0.915 |

**Interpretación:** los modelos aprendieron patrones históricos, pero no consiguieron superar la referencia ingenua en el intervalo de prueba. No se considera el resultado un fracaso del proyecto: permite documentar una limitación real y elegir soluciones responsables. En las ventanas de backtesting, el error se incrementó drásticamente durante episodios de alta inflación; el comportamiento de los modelos no debe extrapolarse sin precaución a choques económicos.

K-Means encontró tres patrones con centros aproximados de 5.48%, 16.86% y 21.53% en la tasa interanual. Estos valores dependen de la muestra y su normalización. El agente pasó una prueba de integración en la cual comparó dos años y consultó documentos en una sola pregunta.

El estimador ajustado con todos los datos entrega para 2026-10 aproximadamente 6.21% con Random Forest, 6.27% con MLP y 7.30% con Ridge. **Son salidas experimentales, no observaciones verificadas ni cifras publicadas por el FMI.**

## 5. Pruebas de software

Se programaron y ejecutaron ocho pruebas automatizadas que verifican fechas y valores de referencia, control de duplicados, ausencia de filtración de datos futuros, medición y predicción, K-Means, recuperación documental y ejecución conjunta de herramientas. Resultado en el entorno de desarrollo: `8 passed`. Se añadió un workflow de GitHub Actions para repetirlas en cada cambio.

**Límite de verificación:** en el entorno donde se construyó el paquete se comprobó el núcleo Python, pero Streamlit no estaba instalado y no fue posible levantar la interfaz en un navegador ni verificar una URL pública. La prueba visual de Streamlit y la publicación externa son pendientes explícitos de entrega.

## 6. Sesgos y normativa (20%)

Los errores por periodo económico demuestran que el algoritmo no se comporta igual ante condiciones de alta inflación. Además, la serie agregada no incluye datos para evaluar diferencias entre regiones o estratos. La aplicación muestra limitaciones, no solicita información personal y evita afirmaciones causales. La Ley 1581 de 2012 se considera para protección de datos, mientras que el CONPES 4144 de 2025 es una política de IA y no una ley integral. El contexto normativo se amplía en `docs/ETICA_Y_NORMATIVA.md`.

## 7. Conclusiones y trabajo futuro

- Se integraron técnicas de IA tradicional, red neuronal, agrupamiento, recuperación documental y agente con herramientas en un único prototipo.
- La comparación con la base ingenua evitó presentar afirmaciones de exactitud exageradas.
- Para una versión posterior se recomiendan más años de datos, variables externas y evaluaciones en diferentes regímenes económicos, además de revisar el impacto distributivo con fuentes apropiadas.
- La aplicación está diseñada para mostrar **inferencia al momento de la consulta**, pero no pretende ser una base de datos ni un pronosticador económico en tiempo real.

## 8. Entregables y fuentes

**Incluidos:** código fuente, CSV depurado, procedencia del dataset, base documental, README, análisis ético, pruebas, arquitectura y guion de sustentación. **Por completar desde cuentas del estudiante:** enlaces públicos de GitHub y Streamlit, y grabación personal de video con cámara/pantalla si se elige modalidad asíncrona.

Fuentes de referencia: [FMI - serie de Colombia](https://statisticsoftheworld.com/series/IMF.CPI.FOOD.YOY.M/colombia), [DANE - IPC](https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-precios-al-consumidor-ipc/preguntas-frecuentes-ipc), [Banco de la República - meta](https://www.banrep.gov.co/es/banrep-educa/econo-cimientos/que-es-meta-inflacion), [CONPES 4144](https://normograma.mintic.gov.co/mintic/compilacion/docs/CONPES_DNP_4144_2025.htm) y [Sentencia C-212 de 2026](https://www.corteconstitucional.gov.co/relatoria/2026/C-212-26.htm).
