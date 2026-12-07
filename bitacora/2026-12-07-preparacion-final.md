# 2026-12-07 — Preparación del Final regular (9/12): análisis de IA y costo de tokens, intro y QR

| | |
|---|---|
| **Tipo** | Preparación de entrega, con asistencia de Claude Code |
| **Duración** | ⬜ |
| **Participantes** | Facundo Molina (FM) |

## Qué se hizo

- FM pidió revisar la presentación del Final para que sea un entregable de alta calidad. Se leyó el `.pptx` del repo del MVP (`docs/presentacion/fraudlens-mvp.pptx`, FGR, 12 slides con notas) y se revisó el video de demo de 40 s.
- Se contrastó el deck con las preguntas que, según FM, hace el docente en el final. Huecos: modelo de negocio a futuro, validación con experto, cifrado de datos, por qué elegirnos, cuidado del consumo de tokens, uso de IA y teoría aplicada.
- FM pidió un **análisis de mercado** sobre cómo integrar modelos de IA más potentes cuidando el costo de tokens, con ejemplos de empresas reconocidas. Quedó en [`analisis-mercado-ia-y-costo-de-tokens.md`](../docs/05-producto/analisis-mercado-ia-y-costo-de-tokens.md).

- Se produjo la **intro narrada** del Final: voz de ElevenLabs generada por FM, música aportada por FM, y animación y edición con Claude Code. FM la aprobó. Quedó en [`docs/05-producto/demo/`](../docs/05-producto/demo/intro/README.md).
- Se re-editó el **video de demo** con las pantallas recreadas en HTML y en IBM Plex Sans, en dos versiones: con música suave (46 s, la elegida) y narrada (43,5 s, voz generada por FM con ElevenLabs).
- FM armó en otra sesión de Claude Code la **pantalla para celular del QR** en el repo del MVP: [PR #24](https://github.com/mateolewinzon/fraudlens/pull/24), rama `feat/demo-movil-qr`. Según el resumen de esa sesión:
  - ruta `/demo`, sólo de lectura y con datos ficticios, que reutiliza los datos de la vista previa;
  - transacciones que llegan en vivo, filtros por decisión y por riesgo, y detalle de cada una;
  - IBM Plex Sans en toda la app y los logos nuevos;
  - checks del PR en verde.

  Falta la revisión del equipo y el merge. La preview de Vercel pide login, así que el QR apunta a producción (`https://fraudlens-two.vercel.app/demo`). Tarjeta: https://trello.com/c/HxWUgk1P.
  Esa sesión también avisó que Next.js 16.4.2 tiene una vulnerabilidad conocida: conviene actualizarlo en otro PR.

## Qué se definió

| Pregunta | Respuesta de FM |
|---|---|
| Demo en el Final | **Sin demo en vivo**: va el video, para no perder tiempo ni generar fricción |
| Duración | **8 minutos entre los 4**, máximo 10 |
| Reparto | **Como en el 2° Parcial** |
| QR | Una **pantalla nueva para celular** en la app, con datos ficticios, para mostrar el producto |
| Plataforma de la v2 | La que no limite animaciones ni profesionalismo; FM valida el contenido |
| Logo | **Rehacerlo con IBM Plex Sans Bold** → hecho: se regeneraron los PNG con el script original y la misma geometría |
| Tipografía | **IBM Plex Sans** (+ IBM Plex Mono para IDs) en **todo**, app del MVP incluida. Quedó registrado en [`paleta.md`](../docs/05-producto/identidad/paleta.md#tipografía) |
| Video de demo de 40 s | **A re-evaluar**: tiene mucha información, cuesta leerlo y comentarlo encima. Falta decidir qué se hace |
| Intro | Guion aprobado por FM. Tiene que ser un **video con música y una voz más profesional**, más rápido y con animaciones al estilo del video de demo → **hecho y aprobado por FM**: [`intro-fraudlens.mp4`](../docs/05-producto/demo/intro-fraudlens.mp4) |
| Cantidad de respuestas de la encuesta en la intro | **No se muestra en pantalla** (FM). Si el docente la pregunta, se responde con el dato real |
| Video de demo de 40 s (decisión) | **Re-editarlo más simple** (FM): menos texto por pantalla, más lento, pocos momentos clave con un título grande cada uno |
| Pantallas del video de demo v2 | **Recrearlas en HTML** con IBM Plex Sans (FM), con pie "Pantallas recreadas a partir del MVP · datos de prueba" |
| Versión del video de demo v2 | Se hicieron dos, con música suave y narrada. **Va la de música** (FM) y se guardan las dos en el repo → [`demo-v2/`](../docs/05-producto/demo/demo-v2/README.md) |

## Qué quedó pendiente

| Tarea | Responsable | Para cuándo |
|---|---|---|
| Elegir la opción de IA y costo de tokens (6 Sombreros + decisión 0009) | Equipo | ⬜ |
| Registrar de qué sitio salió la música de la intro y su licencia | FM | antes del 9/12 |
| Revisar y mergear el PR #24 del MVP (pantalla `/demo` del QR) y probar la URL de producción desde un celular con datos móviles | Equipo | antes del 9/12 |
| Plan B del QR si falla internet en el aula | ⬜ | antes del 9/12 |
| Armar la v2 de la presentación | FM con Claude Code | antes del 9/12 |

## Dudas que surgieron

- El conector de Canva pide iniciar sesión otra vez: no se pudo ver el Canva de FGR ni confirmar si es igual al `.pptx`.
- No hay datos de cuánto cuesta hoy cada evaluación (cuota gratuita de Groq, sin registro de tokens).

## Archivos tocados

- Nuevos: `docs/05-producto/demo/demo-fraudlens-musica.mp4`, `demo-fraudlens-narrado.mp4` y `demo-v2/` · `docs/05-producto/demo/intro-fraudlens.mp4` y `docs/05-producto/demo/intro/` (escenas, script y README) · `docs/05-producto/analisis-mercado-ia-y-costo-de-tokens.md` · `docs/05-producto/identidad/fuentes/` (IBM Plex Sans, licencia OFL) · esta bitácora
- Modificados: logos en `docs/05-producto/identidad/logo/` y su script y README · `docs/05-producto/identidad/paleta.md` · `docs/05-producto/identidad/propuesta-canva.md` · `docs/05-producto/README.md` · `bitacora/README.md` · `registro/historial-aportes.md` · `docs/00-proyecto/declaracion-uso-ia.md`
