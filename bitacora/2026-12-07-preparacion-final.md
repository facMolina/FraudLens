# 2026-12-07 — Preparación del Final regular (9/12): análisis de IA y costo de tokens

| | |
|---|---|
| **Tipo** | Preparación de entrega, con asistencia de Claude Code |
| **Duración** | ⬜ |
| **Participantes** | Facundo Molina (FM) |

## Qué se hizo

- FM pidió revisar la presentación del Final para que sea un entregable de alta calidad. Se leyó el `.pptx` del repo del MVP (`docs/presentacion/fraudlens-mvp.pptx`, FGR, 12 slides con notas) y se revisó el video de demo de 40 s.
- Se contrastó el deck con las preguntas que, según FM, hace el docente en el final. Huecos: modelo de negocio a futuro, validación con experto, cifrado de datos, por qué elegirnos, cuidado del consumo de tokens, uso de IA y teoría aplicada.
- FM pidió un **análisis de mercado** sobre cómo integrar modelos de IA más potentes cuidando el costo de tokens, con ejemplos de empresas reconocidas. Quedó en [`analisis-mercado-ia-y-costo-de-tokens.md`](../docs/05-producto/analisis-mercado-ia-y-costo-de-tokens.md).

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
| Intro | Guion aprobado por FM. Tiene que ser un **video con música y una voz más profesional**, más rápido y con animaciones al estilo del video de demo |

## Qué quedó pendiente

| Tarea | Responsable | Para cuándo |
|---|---|---|
| Elegir la opción de IA y costo de tokens (6 Sombreros + decisión 0009) | Equipo | ⬜ |
| Decidir qué se hace con el video de demo de 40 s | Equipo | antes del 9/12 |
| Producir el video de la intro (voz y música) | FM con Claude Code | antes del 9/12 |
| Armar la v2 de la presentación | FM con Claude Code | antes del 9/12 |
| Pantalla para celular del QR en el repo del MVP | FM con Claude Code | antes del 9/12 |

## Dudas que surgieron

- El conector de Canva pide iniciar sesión otra vez: no se pudo ver el Canva de FGR ni confirmar si es igual al `.pptx`.
- No hay datos de cuánto cuesta hoy cada evaluación (cuota gratuita de Groq, sin registro de tokens).

## Archivos tocados

- Nuevos: `docs/05-producto/analisis-mercado-ia-y-costo-de-tokens.md` · `docs/05-producto/identidad/fuentes/` (IBM Plex Sans, licencia OFL) · esta bitácora
- Modificados: logos en `docs/05-producto/identidad/logo/` y su script y README · `docs/05-producto/identidad/paleta.md` · `docs/05-producto/identidad/propuesta-canva.md` · `docs/05-producto/README.md` · `bitacora/README.md` · `registro/historial-aportes.md` · `docs/00-proyecto/declaracion-uso-ia.md`
