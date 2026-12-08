# CanastaIA Colombia

**Proyecto Integrador de Aula - Inteligencia Artificial 1**

> Aplicacion web para explorar y estimar de forma experimental la inflacion interanual de alimentos en Colombia. Incluye aprendizaje supervisado, una red neuronal MLP, K-Means, un agente con herramientas y recuperacion aumentada por documentos (RAG).

**Estado:** prototipo construido y probado en sus modulos Python. **El repositorio publico y la app alojada en Streamlit Community Cloud deben publicarse desde una cuenta autorizada.** La URL de GitHub, la URL de Streamlit y el video no estan creados en este paquete.

## 1. Problema que buscamos atender

El costo de los alimentos importa a millones de hogares colombianos. Los datos publicos muestran variaciones fuertes, pero no siempre es facil interpretarlos. La aplicacion propone una manera sencilla de observar el comportamiento historico, comparar aproximaciones estadisticas e interpretar conceptos con fuentes confiables.

La herramienta **no** calcula el valor de una compra ni reemplaza las estadisticas del DANE. Trabaja con la **variacion porcentual interanual mensual de alimentos y bebidas no alcoholicas**. Tampoco produce un pronostico oficial.

## 2. Funcionalidades

1. **Panorama:** grafico interactivo, indicadores, filtros por ano, descarga de CSV, validacion de calidad.
2. **Estimador ML:** Ridge, Random Forest y perceptron multicapa (MLP). Estimacion del siguiente mes y escenarios controlados.
3. **Patrones:** K-Means, tres agrupaciones de meses, centros y distribucion de grupos.
4. **Asistente:** agente limitado que encadena herramientas para consultar, comparar, estimar y recuperar documentos. RAG local extractivo sin credenciales; RAG generativo opcional con clave de OpenAI guardada como secreto.
5. **Evaluacion y etica:** comparacion contra una referencia ingenua, prueba temporal, backtesting, sesgos por regimen, privacidad y normas colombianas.

## 3. Datos y procedencia

- **Organismo original:** Fondo Monetario Internacional (FMI), base de indices de precios al consumidor.
- **Serie consultada:** `IMF.CPI.FOOD.YOY.M`, pais `COL`.
- **Consulta publica de la serie:** https://statisticsoftheworld.com/series/IMF.CPI.FOOD.YOY.M/colombia
- **Portal del organismo:** https://data.imf.org/
- **Archivo distribuido:** `data/inflacion_alimentos_colombia_limpio.csv`.
- **Cobertura:** enero de 2019 a septiembre de 2026, **93 meses**, sin filas inventadas, interpoladas o duplicadas.
- **Transformacion:** transcripcion y comprobacion de valores; normalizacion de meses a `YYYY-MM`, conversion numerica, orden, continuidad y control de nulos. La cifra se conserva en porcentaje (no se convierte a proporcion decimal).
- **Unidades:** variacion interanual del componente de alimentos, en %. Un dato de 6,7% no significa subida mensual del 6,7%.
- **Registro de trazabilidad:** `data/datos_metadata.json` y `docs/FUENTES_Y_DATOS.md`.

**Licencia de terceros:** para los datos estadisticos del FMI aplican sus terminos de uso y atribucion (Copyright and Usage Section VIII). El codigo propio esta bajo MIT; eso no cambia los derechos sobre los datos originales.

## 4. Tecnologias y metodologia

| Componente | Herramienta | Uso |
| --- | --- | --- |
| UI web | Streamlit + Plotly | Interaccion con graficos y consultas |
| Limpieza | pandas + NumPy | Fechas, validacion, variables |
| Supervisado | Ridge, RandomForestRegressor | Estimacion un mes adelante |
| Red neuronal | MLPRegressor | Red neuronal con dos capas ocultas |
| No supervisado | StandardScaler + KMeans | Segmentacion descriptiva de meses |
| RAG | TF-IDF + coseno + documentos curados | Recuperacion trazable de explicaciones |
| Generacion opcional | API de OpenAI | Sintesis generativa con los fragmentos recuperados |
| Agente con herramientas | Planificador por reglas + funciones permitidas | Ejecuta consultas, comparaciones, prediccion y RAG |
| Pruebas | pytest + GitHub Actions | Control de calidad del codigo |

### Como evitamos una evaluacion enganosa

Se construye un ejemplo de entrenamiento para cada mes `t` con informacion disponible **hasta ese mes** y objetivo en `t+1`. Se usan rezagos de la tasa y el mes del calendario; nunca se introducen valores futuros como variables predictoras. Se respeta el orden del tiempo: **80% inicial para entrenamiento y 20% final para prueba**. Despues de obtener las metricas, los modelos se ajustan con todos los datos disponibles para la demostracion de inferencia. Un backtesting adicional usa validacion con ventanas temporales.

### Resultados medidos en el conjunto de prueba

| Modelo | MAE (puntos porcentuales) | RMSE | R2 |
| --- | ---: | ---: | ---: |
| Referencia ingenua: repetir ultima tasa | **0.575** | 0.651 | 0.133 |
| Bosque aleatorio | 0.600 | 0.703 | -0.012 |
| Red neuronal MLP | 0.668 | 0.831 | -0.412 |
| Regresion Ridge | 0.756 | 0.967 | -0.915 |

Estos valores proceden de `python -m scripts.analizar_resultados`, sobre la version congelada del dataset. **La base ingenua resulto mejor que los tres modelos en ese periodo**; el proyecto demuestra evaluacion critica, no una superioridad falsa de IA. Las pruebas de ventanas temporales muestran errores mucho mayores en episodios con tasas iguales o superiores al 10%. La estimacion para octubre de 2026 es exploratoria, no una prediccion oficial validada.

## 5. Estructura del repositorio

```text
CanastaIA_Colombia/
|-- app.py                           # Interfaz publica
|-- requirements.txt                 # Dependencias de produccion
|-- requirements-dev.txt             # Dependencias de pruebas
|-- pytest.ini                       # Configuracion de pruebas
|-- data/
|   |-- inflacion_alimentos_colombia_limpio.csv
|   |-- datos_metadata.json
|   `-- base_conocimiento.json
|-- src/
|   |-- datos.py                     # Carga y calidad de datos
|   |-- modelos.py                   # ML, MLP y K-Means
|   |-- rag.py                       # Recuperacion y generacion opcional
|   `-- agente.py                     # Herramientas y orquestacion
|-- scripts/analizar_resultados.py  # Reproducir metricas
|-- tests/test_proyecto.py          # Pruebas
|-- docs/                           # Informe, etica, fuentes, pitch, entrega
|-- .streamlit/config.toml          # Apariencia
|-- .streamlit/secrets.example.toml  # Solo ejemplo, sin claves
|-- .github/workflows/ci.yml        # Pruebas en cada cambio
|-- .gitignore
`-- LICENSE
```

## 6. Como ejecutarlo en tu computador

Necesitas **Python 3.11 o 3.12** y conexion a internet al instalar los paquetes la primera vez.

```bash
# Desde la carpeta donde se encuentra app.py
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
# source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit mostrara una direccion local del tipo `http://localhost:8501`. No necesitas una API de pago para ver los datos, usar ML, K-Means o consultar el asistente extractivo.

**Pruebas:**

```bash
pip install -r requirements-dev.txt
pytest -q
python -m scripts.analizar_resultados
```

## 7. Publicacion gratis con GitHub y Streamlit Community Cloud

1. Entra a https://github.com/new y crea un repositorio **Public** llamado, por ejemplo, `canastaia-colombia`.
2. Descomprime este paquete, sube el **contenido** de la carpeta `CanastaIA_Colombia` al repositorio y confirma los archivos. Conserva las carpetas `src`, `data`, `docs`, `.streamlit` y `.github`.
3. Revisa que `app.py`, `requirements.txt` y `README.md` esten en la raiz del repositorio, no dentro de una carpeta adicional.
4. Abre https://share.streamlit.io, inicia sesion con GitHub y selecciona **Create app**.
5. Elige tu repositorio, rama `main` y archivo principal **`app.py`**. Haz clic en Deploy.
6. Abre la URL `https://<subdominio-elegido>.streamlit.app` que Streamlit entregue y verifica las cinco secciones de la aplicacion.
7. **Opcional:** si tienes una clave de OpenAI, agregala en los secretos de la app, nunca en el repositorio:

```toml
OPENAI_API_KEY = "TU_CLAVE_PRIVADA"
OPENAI_MODEL = "gpt-4.1-mini"
```

Sin el secreto, el asistente sigue funcionando en modo extractivo local, sin enviar consultas a OpenAI. En modo generativo, el contenido de la consulta se transmite al proveedor de API: avisa al usuario y evita información personal.

Guia oficial de Streamlit: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## 8. Sustentacion en un maximo de 7 minutos

Se incluye en `docs/GUION_SUSTENTACION_7_MIN.md` un guion para una demostracion de **6 minutos y 40 segundos** con la siguiente estructura: problema, datos, modelos, interfaz, agente/RAG, resultados reales y etica. Para modalidad asincronica debes grabar **tu propia camara y pantalla**, con la app desplegada en vivo.

## 9. Etica, sesgos y aspectos legales

Consulta `docs/ETICA_Y_NORMATIVA.md`. Se detallan restricciones por datos nacionales agregados, ausencia de perfiles demograficos, errores mayores bajo choques, limites de generalizacion, privacidad segun Ley 1581 de 2012, alcance del CONPES 4144 de 2025 y referencia a la Sentencia C-212 de 2026. El CONPES es politica publica y no debe confundirse con una ley integral obligatoria para todos los usos de IA.

## 10. Enlaces de la entrega en Moodle

La tarea requiere enlaces reales, no el archivo ZIP por si solo:

```text
Repositorio publico de GitHub: [PEGAR TU URL REAL]
Aplicacion Streamlit activa: [PEGAR TU URL REAL]
Video de sustentacion (solo si es modalidad asincronica): [PEGAR TU URL REAL]
```

**Responsabilidad de los autores:** comprobar visualmente el despliegue, verificar credenciales y citar a los proveedores de datos. Los resultados no constituyen asesoramiento economico.
