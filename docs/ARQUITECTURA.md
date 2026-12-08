# Arquitectura del prototipo

## Vista general

```mermaid
flowchart TD
  A[Serie historica FMI Colombia] --> B[CSV mensual depurado]
  B --> C[Validador: fechas, nulos, duplicados]
  C --> D[Variables temporales con rezagos]
  D --> E[Modelos Ridge / Random Forest / MLP]
  E --> F[Prueba cronologica + backtesting]
  E --> G[Inferencia interactiva]
  C --> H[K-Means: grupos de meses]
  I[Fuentes DANE, BanRep, FMI y normativas] --> J[Base documental curada]
  J --> K[Recuperacion TF-IDF / coseno]
  K --> L[Respuesta extractiva sin token]
  K --> M[Respuesta generativa con LLM opcional]
  N[Preguntas del visitante] --> O[Agente de herramientas limitadas]
  O --> G
  O --> H
  O --> K
  G --> P[Interfaz Streamlit]
  H --> P
  L --> P
  M --> P
  F --> P
```

## Responsabilidad de cada archivo

- `src/datos.py`: contrato de lectura y limpieza. No permite meses faltantes, duplicados o tasas no numericas.
- `src/modelos.py`: representacion temporal, ajuste, medicion MAE/RMSE/R2, pronostico y agrupacion.
- `src/rag.py`: recuperacion documental lexical, puntuaciones de relevancia, documentos citados; si hay secreto, envia exclusivamente los fragmentos encontrados al modelo generativo.
- `src/agente.py`: identifica el objetivo de la pregunta y ejecuta una secuencia de herramientas permitidas. No ejecuta codigo ni comandos proporcionados por la persona.
- `app.py`: interfaz y graficas. No modifica el dataset ni guarda datos de personas.

## Contratos y limites

- `entrada modelo`: registro de 9 caracteristicas que describen meses conocidos; `salida`: tasa interanual estimada para el siguiente mes.
- `entrada RAG`: pregunta en espanol de hasta 800 caracteres; `salida`: respuesta, referencias, puntajes de similitud, traza.
- `entrada K-Means`: tasa historica y cambio respecto a mes anterior; `salida`: 3 grupos relativos, no categorias regulatorias.
- `privacidad`: no se solicitan identificadores personales, ni se persisten preguntas en una base externa.
- `recursos`: las estimaciones se entrenan y se almacenan en cache de Streamlit para evitar recomputar por cada clic.

## Despliegue

GitHub contiene codigo, CSV, documentos, tests y dependencias. Streamlit Community Cloud instala las dependencias de `requirements.txt` y ejecuta `app.py` con `streamlit run`. No se requiere una base de datos externa. Los secretos, si existen, se configuran en el panel privado de Streamlit.
