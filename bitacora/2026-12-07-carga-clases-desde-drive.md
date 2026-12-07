# 2026-12-07 — Carga de las clases que faltaban, desde el Drive de la cátedra

| | |
|---|---|
| **Tipo** | Carga de material de clase, con asistencia de Claude Code |
| **Duración** | ⬜ |
| **Participantes** | Facundo Molina (FM) |

## Qué se hizo

- FM pidió revisar cuántas clases había en el repo para que **nada de lo teórico quede fuera del scope**. Había 9 (01–07, 09 y 10).
- FM compartió la carpeta del Drive de la cátedra ("Clases Miércoles Noche", 001 a 017). Como los PDFs eran muy pesados para CloudConvert, **Claude Code los leyó con el conector de Google Drive**.
- **Inventario de lo que faltaba:**

| Carpeta | Contenido | Estado |
|---|---|---|
| 008 - Examen Oral | Vacía | — |
| 011 | *Taller Madera de Líder* (PDF, 81 MB) | ❌ **Sin texto extraíble** (PDF de imágenes) |
| 012 | *Taller de Retrospectivas* + *Gauntlet Loop Prompt* | ✅ Cargada como [Clase 12](../docs/01-clases/clase-12-taller-retrospectivas.md) |
| 013 | *Taller de Diseño UX/UI* | ✅ Cargada como [Clase 13](../docs/01-clases/clase-13-taller-diseno-ux-ui.md) |
| 014 | *Del código a la conversación* (pitch) + kit + ejemplo | ✅ Cargada como [Clase 14](../docs/01-clases/clase-14-del-codigo-a-la-conversacion.md) |
| 015 | *Workshop: Del Código al Producto* (marketing y video) | ✅ Cargada como [Clase 15](../docs/01-clases/clase-15-workshop-del-codigo-al-producto.md) |
| 016 - Examen Oral 2 | Vacía | — |
| 017 | Un link de YouTube (habilidades blandas) | 🟡 Registrada como [Clase 17](../docs/01-clases/clase-17-habilidades-blandas.md), **sin contenido**: YouTube no es accesible desde la sesión |

- **Lo que faltaba en carpetas ya cargadas:** en la 002, un instructivo *Cumplimiento Normativo con un plugin de Claude* → ✅ cargado como [complemento de la Clase 02](../docs/01-clases/clase-02-segmentacion-y-problema.md#material-complementario-control-de-cumplimiento-normativo-con-un-plugin-de-claude). En la 005 parecía faltar el póster y dos videos, pero **ya estaban cargados** en la [Clase 05](../docs/01-clases/clase-05-oratoria-y-storytelling.md) (los 10 principios y los links a los videos): la búsqueda inicial de Claude Code fue por nombre de archivo y no los encontró. Se corrigió en el momento.
- **Se cargó la Clase 12** (Taller de Retrospectivas): material crudo, nota con "Aplicación a FraudLens", glosario e índices. FM eligió cargar **de a una, con revisión**.
- **Se cargó la Clase 13** (Taller de Diseño UX/UI), después de que FM aprobara la 12. Se sumó a [`wireframes.md`](../docs/05-producto/wireframes.md) que el material ya está y qué pide la consigna.
- **Se cargó la Clase 14** (Del código a la conversación: cómo presentar un pitch), con su kit y su ejemplo. La bajada a FraudLens apunta al **Final regular del 9/12**: qué fundamenta hoy cada afirmación de FraudLens y una idea principal en borrador.
- **Se cargó la Clase 15** (Workshop: Del Código al Producto). Se revisó el video de demo existente (40 s, horizontal 1920 × 1080, 30 fps, con audio) contra lo que pide el workshop.
- **Se registró la Clase 17** (solo un link a un video, sin contenido) y **se cargó el complemento de la Clase 02** (control de cumplimiento normativo con un plugin de Claude), marcando que la parte de resultados es salida de la IA y no fuente legal.

## Qué se definió

| Pregunta | Respuesta de FM |
|---|---|
| Cómo se cargan las clases | **De a una, con revisión** (alternativas descartadas: todas juntas · solo el material crudo) |
| Clase 11 (*Taller Madera de Líder*, PDF sin texto) | **Queda pendiente: no es relevante para la entrega** (alternativa descartada: cargarla con capturas o un resumen) |

## Qué quedó pendiente

| Tarea | Responsable | Para cuándo |
|---|---|---|
| Revisar la Clase 12 | FM | ⬜ |
| Ver el video de la Clase 17 y contar qué se dio | ⬜ alguien que estuvo | ⬜ |
| Decidir si se corre el control de cumplimiento normativo para FraudLens (y declararlo si se usa) | Equipo | ⬜ |
| Revisar la Clase 15 | FM | ⬜ |
| Revisar la Clase 14 y decidir si el deck del Final se pasa por el kit | FM · equipo | antes del 9/12 |
| Revisar la Clase 13 | FM | ⬜ |
| ~~Conseguir otra forma de leer la Clase 11~~ → **queda pendiente**: FM decidió que *"no es relevante para la entrega"* (2026-12-07) | — | — |
| Confirmar las fechas de las clases 11 a 17 | Equipo | ⬜ |
| Decidir si se ajusta la plantilla de retro al taller (1 o 2 temas vs. "máximo 3 acciones") | Equipo | ⬜ |

## Dudas que surgieron

- En la Clase 12 no llegaron las respuestas a "¿quiénes participan?" y "¿quién facilita?" (eran imágenes).
- El deck de la Clase 12 lo firma el **Ing. Juan Carlos Montero**, no el docente titular.
- La Clase 05 define el Elevator Pitch como 20 segundos y la Clase 14 como 30 a 60. Quedaron las dos.

## Archivos tocados

- Nuevos: `docs/01-clases/clase-12-taller-retrospectivas.md` · `docs/01-clases/material/clase-12-taller-retrospectivas.md` · `docs/01-clases/clase-13-taller-diseno-ux-ui.md` · `docs/01-clases/material/clase-13-taller-diseno-ux-ui.md` · `docs/01-clases/clase-14-del-codigo-a-la-conversacion.md` · `docs/01-clases/material/clase-14-del-codigo-a-la-conversacion.md` · `docs/01-clases/clase-15-workshop-del-codigo-al-producto.md` · `docs/01-clases/material/clase-15-workshop-del-codigo-al-producto.md` · `docs/01-clases/clase-17-habilidades-blandas.md` · `docs/01-clases/material/clase-17-habilidades-blandas.md` · `docs/01-clases/material/clase-02-cumplimiento-normativo-plugin-claude.md` · esta bitácora
- Modificados: `docs/01-clases/clase-02-segmentacion-y-problema.md` · `docs/01-clases/README.md` · `docs/01-clases/material/README.md` · `docs/00-proyecto/glosario.md` · `docs/04-metodologia/retrospectivas.md` · `docs/05-producto/wireframes.md` · `bitacora/README.md` · `registro/historial-aportes.md` · `docs/00-proyecto/declaracion-uso-ia.md`
