# Presentación del Final regular (9/12) — v2

| | |
|---|---|
| **Para presentar** | [`FraudLens-Final-9-12.html`](FraudLens-Final-9-12.html): un solo archivo que **se abre sin internet**. Trae adentro la fuente, los logos y los dos videos, **los dos narrados** *(FM, 2026-12-08)* |
| **Speech** | [`guion.md`](guion.md): qué dice cada uno, con tiempos y respuestas preparadas. Es el mismo texto que las notas del orador (tecla **N**) |
| **Versión online** | [Artifact de claude.ai](https://claude.ai/artifact/VGxNUpdNYNef3kpWnNUqRX) (privado: hay que compartirlo para que lo vea el resto del equipo) |
| **Estado** | 🟡 **En revisión**: FM pidió subirlo (2026-12-08). Falta la **validación de los 4 en la reunión del 2026-12-08**, que cada uno revise su parte del speech y el ensayo |
| **Ticket** | [Armar la presentación v2 del Final regular (9/12)](https://trello.com/c/CNmqPSc5) |
| **Estructura y reparto** | Aprobados por FM el 2026-12-07 → [bitácora](../../../bitacora/2026-12-07-preparacion-final.md) |
| **Armada con** | Claude Code, a pedido de FM. Ver la [declaración de uso de IA](../../00-proyecto/declaracion-uso-ia.md) |
| **Respaldo** | Sin PDF por decisión de FM (2026-12-08). El [guion de la demo en vivo](guion-demo.md) queda como respaldo: no se hace demo en vivo |

## Cómo se presenta

1. Doble clic en `FraudLens-Final-9-12.html`: se abre en Chrome o Edge.
2. **F** para pantalla completa.
3. Para avanzar: flechas, barra espaciadora o clic. **N** muestra las notas del orador.
4. Los videos arrancan solos al llegar a su slide. Si el navegador bloquea el autoplay, aparece un botón ▶.
5. El **QR** de la última slide apunta a `https://fraudlens-two.vercel.app/demo`. Es lo único que necesita internet, en el celular de quien lo escanea. **Funciona cuando se mergee el [PR #24](https://github.com/mateolewinzon/fraudlens/pull/24)** del repo del MVP.

## Slides

| # | Slide | Presenta | Tiempo |
|---|---|---|---|
| 1 | Portada | ML | 0:10 |
| 2 | Intro en video ([fuente](../../05-producto/demo/intro/README.md)) | — | 0:40 |
| 3 | Un problema, tres actores | ML | 0:40 |
| 4 | Aplicamos la teoría en cada etapa | FM | 0:50 |
| 5 | Validamos con quienes viven el problema | FM | 0:40 |
| 6 | Por qué elegir FraudLens | FM | 0:45 |
| 7 | Demo en video narrado ([fuente](../../05-producto/demo/demo-v2/README.md)) | — | 0:44 |
| 8 | Cómo está construido | FGR | 0:40 |
| 9 | Cuidamos los datos desde el diseño | FGR | 0:40 |
| 10 | La IA, en el equipo y en el producto | MDV | 0:50 |
| 11 | Lo que viene, y cómo se paga | MDV | 0:45 |
| 12 | Cierre: pitch en inglés (ML) y QR (MDV) | ML · MDV | 0:40 |
| | | **Total** | **≈ 8:05** |

## Qué quedó sin validar

Lo marcó Claude al entregar el borrador. Son afirmaciones que se le dicen al docente:

- **Slide 9:** el cifrado en reposo (AES-256) y el TLS obligatorio son los valores por defecto de MongoDB Atlas según [su documentación](https://www.mongodb.com/docs/atlas/reference/faq/security/). **No se verificó la configuración del cluster del MVP.** El "Post-MVP" de esa slide es una propuesta.
- **Slide 10:** la parte "Propuesta para modelos más potentes" es una propuesta. Elegir la opción es una decisión del equipo, pendiente (6 Sombreros + 0009). Ver el [análisis de mercado](../../05-producto/analisis-mercado-ia-y-costo-de-tokens.md).
- **Slide 4:** las cifras (8 decisiones, 7 análisis con 6 Sombreros, 36 bitácoras, 91 aportes) se contaron en el repo el 2026-12-07.
- **Slide 12:** el pitch en inglés es un borrador para que ML lo ajuste.

## Temas que quedaron afuera de la pantalla

- **Del 2° Parcial:** curva del Océano Azul, User Persona y Mapas de Empatía, wireframes y UX/UI, MoSCoW detallado y User Flows. Sólo se nombran en la slide 4.
- **Normativa del BCRA:** se sacó de la intro por pedido de FM y no está en el deck.
- **P&L, OKR/KPI y Problem Statement:** no están hechos en el repo.
- **La historia del prototipo** (de FGR al MVP de ML) y el estado del CI.

## Cómo editarla

1. Editá [`fuente/index.html`](fuente/index.html). Cada slide es una `<section>`, y el speech va en su atributo `data-notes`.
2. Para verla mientras la editás, abrí `fuente/index.html` en el navegador: toma los videos de `docs/05-producto/demo/` (intro y demo narrada) y la fuente de Google Fonts.
3. Regenerá el archivo sin internet desde la raíz del repo:

   ```bash
   python3 docs/02-entregables/presentacion-final/fuente/armar_offline.py
   ```

4. Si cambiaste el speech, actualizá también [`guion.md`](guion.md).
