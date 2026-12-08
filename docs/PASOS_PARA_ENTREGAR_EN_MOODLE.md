# Pasos que debes realizar para completar la entrega

El proyecto ya incluye codigo, CSV, bibliografia, documentación, informe y guion. **Todavia NO esta publicado en internet y NO existe un video de tu camara.** Esas tres acciones necesitan tus cuentas y tu participacion.

## A. Publicar el codigo en GitHub

1. Descomprime `CanastaIA_Colombia.zip`.
2. Abre https://github.com/new y entra a tu cuenta o crea una.
3. Escribe como nombre del repositorio `canastaia-colombia`, marca **Public** y crea el repositorio.
4. Sube todos los archivos *dentro de la carpeta descomprimida*, manteniendo la estructura: `app.py`, `requirements.txt`, `README.md`, `data/`, `src/`, `docs/`, `.streamlit/`, `.github/` y `tests/`.
5. Verifica que `app.py` este visible en la raiz. No dejes una carpeta adicional entre la raiz y `app.py`.
6. Copia el enlace de GitHub, por ejemplo `https://github.com/TU_USUARIO/canastaia-colombia` (solo ejemplo).

**Si GitHub no conserva las subcarpetas al arrastrarlas:** utiliza GitHub Desktop (https://desktop.github.com/) para crear un repositorio local en la carpeta del proyecto, hacer commit y pulsar Publish repository; asegúrate de desactivar la opcion de repositorio privado.

## B. Publicar la app en Streamlit

1. Ve a https://share.streamlit.io.
2. Inicia sesion con tu GitHub y autoriza la conexion.
3. Pulsa **Create app**, elige el repositorio `canastaia-colombia`, la rama `main` y archivo principal `app.py`.
4. Publica y abre la URL que aparezca, que normalmente terminara en `.streamlit.app`.
5. Prueba: navegar por las cinco pestañas, descargar el CSV, cambiar de modelo, ejecutar una consulta con el asistente y leer la seccion Etica.
6. Si aparece un error de dependencias, revisa los logs y comprueba que `requirements.txt` este en la raiz. No publiques ninguna clave.

**El uso normal NO necesita OpenAI ni pago.** La seccion RAG funciona en modo extractivo y el agente ejecuta herramientas localmente. Para usar respuestas de un modelo generativo, la clave externa es opcional, privada y puede tener costos de API.

## C. Grabar el video, solo en modalidad virtual asincronica

1. Abre en tu computador el guion `docs/GUION_SUSTENTACION_7_MIN.md`.
2. Graba tu camara y la pantalla a la vez. No es suficiente narrar sin demostrar la aplicacion.
3. Haz la demostracion en la app **publica**. Explica la arquitectura y el error de los modelos con datos reales.
4. Mantén la duracion en 7 minutos o menos. El guion esta planeado para 6:40.
5. Sube el video a un servicio aceptado por tu profesor y activa un enlace accesible.

## D. Pegar las tres URL en Moodle

```text
PROYECTO INTEGRADOR DE AULA - INTELIGENCIA ARTIFICIAL 1

Nombre del proyecto: CanastaIA Colombia
Repositorio de GitHub: [PEGA AQUI EL ENLACE REAL]
Aplicacion web Streamlit: [PEGA AQUI EL ENLACE REAL]
Video de sustentacion (si modalidad asincronica): [PEGA AQUI EL ENLACE REAL]
```

Si sustentas en vivo, el enlace del video no es requerido segun las instrucciones de la tarea. Los enlaces a GitHub y Streamlit son obligatorios en ambas modalidades.

## E. Revision final contra la rubrica

| Criterio | Elemento preparado | Tu verificacion |
| --- | --- | --- |
| Problema e impacto (20%) | Secciones 1 y 2 del informe tecnico | Explicarlo en el pitch |
| Desarrollo tecnico + dataset (30%) | Codigo, 93 datos, pipeline, tests, README | GitHub publico |
| Aplicacion interactiva (30%) | Streamlit con cinco secciones | URL activa y probada |
| Sustentacion, sesgos, ley IA (20%) | Guion, metricas y analisis etico | Presentacion o video real |

No entregues URLs de ejemplo o enlaces ficticios. Lo que cuenta es que los enlaces abran sin necesidad de permisos especiales.
