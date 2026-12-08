# Video de demo v2 del Final regular (9/12)

| | |
|---|---|
| **Versión elegida** | [`demo-fraudlens-narrado.mp4`](../demo-fraudlens-narrado.mp4) · 43,5 s · narrado. **Va en la presentación del Final** *(FM, 2026-12-08: cambia lo decidido el 2026-12-07)* |
| **Versión alternativa** | [`demo-fraudlens-musica.mp4`](../demo-fraudlens-musica.mp4) · 46 s · con música suave, para comentarlo en vivo. Fue la elegida el 2026-12-07 *(FM)* |
| **Reemplaza a** | El [video de 40 s](../fraudlens-demo-40s.mp4) de FGR, que tenía mucha información para leerla o comentarla encima *(FM, 2026-12-07)*. El original se conserva |
| **Pantallas** | **Recreadas en HTML** con IBM Plex Sans, a partir de las del video de FGR *(decisión de FM, 2026-12-07)*. No son capturas de la app real: el video lo aclara en el pie |
| **Datos** | Montos, comercios, países, puntaje (0,85) y motivos salen del video de FGR, que corría contra la API real. Las filas viejas del historial son de relleno para que la tabla no quede vacía *(FM aprobó dejarlas, 2026-12-07)* |
| **Voz (narrada)** | Generada por **FM** con ElevenLabs (voz "Alberto Rodríguez — Serious Narrative"), con el guion de abajo |
| **Música** | La misma de la [intro](../intro/README.md), otro tramo. ⬜ Falta registrar el sitio de origen y la licencia |
| **Animación y edición** | Claude Code (HTML, Playwright y ffmpeg) |

## Momentos

| Título en pantalla | Pantalla |
|---|---|
| Una API para todos tus canales | Logo |
| Un pago fuera de patrón | Billetera: Global Gift Cards, $ 850.000, Nigeria |
| Frenado antes de debitar | "Frenamos este pago por seguridad", tres motivos, "No se descontó dinero" |
| Una compra de alto monto | Tienda NubeShop: notebook de $ 890.000, envío a EE.UU., tarjeta argentina |
| Frenada antes de cobrar | "No pudimos confirmar tu compra" |
| Un solo panel para todos los canales | Las dos rechazadas entran al historial con su canal |
| Cada decisión, explicada | Detalle: puntaje 0,85, motivos y señales |
| Frená el fraude antes de que ocurra | Logo y "Decisión en segundos · Motivos explicables · Historial auditable" |

## Guion de la versión narrada

1. Así se ve FraudLens funcionando en dos canales.
2. En una billetera virtual llega un pago fuera de patrón: mucho dinero, un comercio nuevo y otro país.
3. FraudLens lo frena antes de debitar, y el cliente entiende por qué.
4. En una tienda online entra una compra de alto monto desde el exterior.
5. Se frena antes de cobrar. El comprador ve un mensaje neutro, y los motivos quedan para el equipo antifraude.
6. Todo llega a un solo panel, sin importar el canal.
7. Y cada decisión viene explicada: el puntaje, los motivos y las señales.
8. FraudLens. Frená el fraude antes de que ocurra.

## Cómo regenerarlo

Hace falta Node con Playwright y ffmpeg. El audio no está en el repo.

- **Con música:**
  1. `node render.js 46`
  2. Mezclá un tramo de la música desde el segundo 40, con fundido y `loudnorm=I=-22`.
- **Narrado:**
  1. Generá los cuadros con los tiempos ajustados a las pausas de la voz:

     ```bash
     TIMES='{"s0":0,"W":3.9,"W2":11.2,"S":16.4,"S2":20.9,"P":27.6,"P2":31.7,"C":38.1,"END":43.5}' node render.js 43.5
     ```

  2. Mezclá la voz con la música al 15 %, como en la intro.
