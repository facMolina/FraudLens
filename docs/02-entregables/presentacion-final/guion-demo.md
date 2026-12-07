# Guion de la demo de integración — Final regular 9/12

| | |
|---|---|
| **Estado** | 🟡 **Borrador** — faltan los valores calibrados (⬜). No usar en vivo hasta completarlos y ensayar |
| **Actualización** | ⚠️ FM decidió **no hacer demo en vivo** en el Final: va el [video de demo v2](../../05-producto/demo/demo-v2/README.md) *(FM, 2026-12-07)*. Este guion queda como respaldo |
| **Presenta** | Guerrero Rojas, Francisco Daniel (FGR) *(FGR, 2026-12-07)* |
| **Duración** | ≈ 90 s en total *(FGR, 2026-12-07)* |
| **Orden** | 1° billetera virtual (fintech) → 2° tienda en Tiendanube (comercio chico) *(FGR, 2026-12-07)* |
| **Deck** | [Canva](https://canva.link/uquesoyl0g5wknc) |
| **Ticket** | [Armar la demo de integración de FraudLens para la presentación del MVP](https://trello.com/c/LqVQdkQu) |
| **Decisión** | [0008](../../03-decisiones/0008-demos-billetera-y-tiendanube.md) |
| **Specs** | [Billetera](../../05-producto/spec-billetera-demo.md) · [Tiendanube](../../05-producto/spec-ecommerce-tiendanube-demo.md) *(las dos en borrador)* |
| **Respaldo** | [Video de 40 s](../../05-producto/demo/fraudlens-demo-40s.mp4) |
| **Redactado con** | Claude Code (Opus 5.5), a pedido de FGR, 2026-12-07 |

> Estado de las demos según FGR (2026-12-07): **la billetera y la tienda de Tiendanube corren contra
> la API desplegada y muestran los 3 casos** (`APPROVED`, `REJECTED` con alerta y fail-closed).

> 💡 **Sugerencia de Claude, no decisión:** con 90 s para dos demos no entra armar el historial en
> vivo. El historial de cada usuario de demo se carga **antes** de la presentación, y en vivo se
> muestran sólo los casos.

## Antes de la presentación (checklist)

- [ ] `https://fraudlens-two.vercel.app/api/health` responde `ok`
- [ ] Historial previo cargado para el usuario de la billetera y el comprador de Tiendanube
- [ ] Ensayo completo con los valores de abajo: cada caso dio el resultado esperado
- [ ] Pestañas abiertas en orden: billetera · tienda de Tiendanube · panel de FraudLens
- [ ] Video de respaldo descargado en la compu que presenta (no depender de la red)

## Valores calibrados

| Demo | Caso | Usuario | Comercio / producto | Monto | `country` | `card_country` | Resultado esperado | Probado el |
|---|---|---|---|---|---|---|---|---|
| Billetera | Pago normal | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | `APPROVED` | ⬜ |
| Billetera | Pago sospechoso | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | `REJECTED` + alerta | ⬜ |
| Tiendanube | Compra normal | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | `APPROVED` | ⬜ |
| Tiendanube | Compra sospechosa | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | `REJECTED` + alerta | ⬜ |

**Cómo se provoca la falla de la API (fail-closed) en vivo:** ⬜ *a completar por FGR.*

## Guion (≈ 90 s)

### 1. Billetera virtual — fintech (≈ 40 s)

> *[Pantalla: billetera]* Así se ve FraudLens desde el lado de una fintech. Esta es una billetera de
> demostración que, antes de cada pago, le pregunta a FraudLens si la operación es riesgosa.
>
> *[Pago normal]* Un pago habitual: FraudLens lo aprueba y se descuenta el saldo.
>
> *[Pago sospechoso]* Ahora un monto mucho mayor, en un comercio nuevo y en otro país: FraudLens lo
> rechaza, la billetera frena el pago y le muestra al usuario la alerta con los motivos.

### 2. Tienda en Tiendanube — comercio chico (≈ 40 s)

> *[Pantalla: tienda]* La misma API, ahora en un comercio chico con tienda en Tiendanube.
>
> *[Compra normal]* Una compra normal pasa sin fricción.
>
> *[Compra sospechosa]* Esta otra se frena antes de confirmar la compra, y el comprador ve la alerta.

### 3. Cierre (≈ 10 s)

> *[Pantalla: panel de FraudLens]* Y del lado de FraudLens, las dos operaciones rechazadas quedan
> registradas con sus motivos para que las revise el analista. Si FraudLens no responde, ninguno de
> los dos clientes aprueba la operación.

> ⬜ **Falla de la API:** no entra en 90 s mostrarla en vivo. 💡 Se menciona en el cierre y se tiene
> preparada por si la preguntan. *A confirmar por FGR.*

## Plan B

| Si pasa… | Se hace… |
|---|---|
| Falla la red o FraudLens no responde | Se pasa al [video de 40 s](../../05-producto/demo/fraudlens-demo-40s.mp4) |
| FraudLens aprueba el caso sospechoso | Se explica: decide un modelo de lenguaje sin umbrales fijos, así que el resultado puede variar. Se pasa al video |
| La respuesta tarda | Se sigue hablando mientras la pantalla muestra "Validando…". Si pasan más de ⬜ s, se pasa al video |

> ⚠️ Cada prueba persiste en la base de producción de `fraudlens-two.vercel.app` (Q-04 de la spec de
> Tiendanube). ⬜ A confirmar si se ensaya contra producción.
