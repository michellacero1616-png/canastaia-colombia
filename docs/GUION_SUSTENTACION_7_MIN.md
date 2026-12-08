# Guion de sustentacion de CanastaIA Colombia

**Duracion recomendada:** 6 minutos y 40 segundos.  
**Formato virtual asincronico:** camara encendida y pantalla compartida mostrando la aplicacion web y el repositorio. **El video debes grabarlo tu mismo.**  
**Sugerencia:** practica con temporizador; este es un guion conversacional, puedes adaptarlo a tus palabras.

## 0:00 a 0:45 | Presentacion del problema (45 segundos)

**En pantalla:** portada de la app Streamlit.

"Hola, buenos dias. Mi proyecto se llama CanastaIA Colombia y lo hice para la asignatura Inteligencia Artificial 1. La idea salio de algo que vemos todos los dias: el precio de los alimentos cambia, pero muchas veces no sabemos interpretar las cifras que aparecen en las noticias. Por ejemplo, no es lo mismo que los alimentos suban de un mes a otro a que una tasa sea del seis por ciento respecto al mismo mes del ano anterior. Por eso prepare una aplicacion que permite explorar datos reales y comparar lo que logra predecir una inteligencia artificial, sin prometer resultados exactos."

## 0:45 a 1:25 | Dataset real y limpieza (40 segundos)

**En pantalla:** seccion Panorama; muestra el grafico y luego el CSV o metadata en GitHub.

"Para trabajar use una serie del Fondo Monetario Internacional sobre la inflacion interanual de alimentos en Colombia. Mi archivo tiene noventa y tres registros, desde enero de 2019 hasta septiembre de 2026. A cada registro le organice la fecha, conserve el valor porcentual y verifique que no hubiera meses duplicados, faltantes o datos vacios. En esta grafica se ve claramente el aumento de 2022 y despues la disminucion. El dataset queda disponible para descargar desde la misma aplicacion y esta documentado en el repositorio."

## 1:25 a 2:35 | Aprendizaje supervisado y red neuronal (70 segundos)

**En pantalla:** seccion Estimador ML. Selecciona Bosque aleatorio y modifica una vez el escenario.

"En la segunda parte compare tres modelos: regresion Ridge, bosque aleatorio y una red neuronal MLP. La tarea consiste en intentar estimar la tasa del siguiente mes utilizando solo lo que ya se sabia antes: valores anteriores y el mes del calendario. Dividi las muestras por orden del tiempo, usando el ochenta por ciento inicial para entrenar y el veinte por ciento final para evaluar. Aqui puedo seleccionar el modelo y probar un escenario hipotetico cambiando el ultimo valor. La prediccion aparece inmediatamente. Tambien muestro el MAE, que es el error medio en puntos porcentuales. Un detalle importante es que la prediccion sencilla de repetir la ultima tasa obtuvo menor error en la prueba que los modelos avanzados. Eso me sirvio para entender que utilizar IA no garantiza mejores resultados."

## 2:35 a 3:15 | Aprendizaje no supervisado (40 segundos)

**En pantalla:** seccion Patrones K-Means.

"En esta seccion use K-Means, que es aprendizaje no supervisado. Le pase la inflacion de cada mes y cuanto habia cambiado la tasa frente al mes anterior. El algoritmo encontro tres grupos de comportamientos parecidos. Aqui se ven los colores, los centros y la cantidad de meses en cada grupo. Estos grupos no son niveles oficiales de riesgo; son patrones creados por el propio algoritmo a partir de esta muestra."

## 3:15 a 4:35 | Agente y RAG (80 segundos)

**En pantalla:** seccion Asistente. Escribe `Compara 2022 y 2025 y explica la inflacion`, ejecuta y despliega traza.

"Ahora voy a mostrar la parte del asistente. No se limita a mostrar un texto fijo: identifica lo que estoy preguntando y decide si necesita consultar el historial, hacer una prediccion o buscar informacion. Por ejemplo, le pido que compare 2022 y 2025 y explique la inflacion. En la respuesta aparecen los promedios calculados del dataset y una explicacion respaldada por documentos. Aqui abajo puedo abrir la traza y ver que ejecuto dos herramientas distintas. La parte RAG utiliza recuperacion de documentos con TF-IDF y muestra sus enlaces. Funciona sin claves en modo extractivo; si se habilita una API generativa privada, tambien puede producir una sintesis mediante un LLM."

## 4:35 a 5:35 | Codigo, evaluacion y sesgos (60 segundos)

**En pantalla:** GitHub: `src/modelos.py`, `src/rag.py`, `tests/`; luego seccion Evaluacion y etica de Streamlit.

"El codigo esta organizado por archivos: carga y validacion de datos, modelos, recuperacion documental y agente. Ademas agregue pruebas automaticas que verifican que los datos esten bien y que el modelo no utilice informacion del futuro. En la evaluacion aparece una limitacion importante: los errores aumentan mucho en periodos de inflacion alta, como los que tuvo Colombia alrededor de 2022. Otro limite es que la informacion es nacional y no me deja comparar hogares por region o nivel de ingresos. Por eso la aplicacion muestra advertencias y no hace recomendaciones financieras."

## 5:35 a 6:20 | Normativa colombiana y reflexion (45 segundos)

**En pantalla:** Evaluacion y etica; apunta a fuentes citadas.

"En cuanto a la parte legal, tuve en cuenta la Ley 1581 de 2012 de proteccion de datos personales y el CONPES 4144 de 2025 como politica nacional de inteligencia artificial. Es importante aclarar que un CONPES no es una ley integral de IA. Mi proyecto no utiliza nombres, documentos ni datos sensibles de personas. Tambien deja claro que estas son estimaciones academicas, no cifras oficiales. Para mi, lo mas importante fue comprender que un modelo debe ser comprobable y transparente, especialmente cuando se trabaja con temas que afectan la economia de los hogares."

## 6:20 a 6:40 | Cierre (20 segundos)

**En pantalla:** vuelve a la portada de Streamlit.

"En conclusion, logre integrar aprendizaje supervisado, redes neuronales, aprendizaje no supervisado y un agente con recuperacion de documentos dentro de una aplicacion web. El proyecto se puede consultar desde Streamlit y su codigo y datos estan organizados en GitHub. Muchas gracias."

---

## Checklist justo antes de grabar

- Abre la URL publica de Streamlit en una ventana sin iniciar sesion y revisa que cargue.
- Abre GitHub en otra pestana, con `README.md`, `src/` y `data/` visibles.
- Haz una consulta de prueba al asistente para asegurarte de que responde.
- Activa camara y comparte pantalla desde tu grabador (por ejemplo, Zoom, Meet o OBS).
- Graba solo tu propio trabajo y los resultados reales; no afirmes que la red neuronal fue el mejor modelo.
- Verifica que el archivo final se reproduzca y que su duracion sea de 7 minutos o menos.
- Publica el video con acceso mediante enlace, segun lo permita el aula.
