# Clase 13 — Taller de Diseño UX/UI

| | |
|---|---|
| **Fecha** | ⬜ **A confirmar.** El [cronograma](../00-proyecto/cronograma.md) pone el *Taller UX/UI* el **21/10**; la carpeta del Drive se creó el 22/10 |
| **Docente** | **Ing. Juan Carlos Montero** *(según la portada del deck)* |
| **Material** | `013_SIPI_Taller Diseño UXUI.pdf` → [`material/clase-13-taller-diseno-ux-ui.md`](material/clase-13-taller-diseno-ux-ui.md) |
| **Cargada por** | Facundo Molina (FM), con Claude Code |
| **Fecha de carga** | 2026-12-07 |

> ⚠️ **Conversión.** El texto se sacó con el conector de Google Drive, no con CloudConvert. **Todos
> los ejemplos eran imágenes y no llegaron:** Metrobus, wireframe a mano y digital, patrones F y Z,
> interacción mobile, responsive en PC, tablet y celular, y los patrones de diseño. De esos temas
> solo hay título. No se completaron.

---

## 1. De qué se trató

Es un taller práctico de diseño en cuatro bloques: **definiciones** (qué es UX y qué es UI),
**wireframes** (qué son y sus tres niveles de fidelidad), **patrones** (los usuarios escanean en vez
de leer, patrones de lectura F y Z, interacción mobile, diseño responsive y patrones de diseño) y un
momento de **trabajo en equipo** con una consigna: armar los wireframes del proyecto.

Para FraudLens importa porque **ya hay wireframes hechos sin este material**: MDV los armó el 21/10
dejando escrito que *"falta cargar el material de la clase del 21/10 para ver si el docente pidió un
formato de wireframe en particular"* ([`wireframes.md`](../05-producto/wireframes.md)). Ahora se puede
contrastar.

---

## 2. Conceptos

### UX — User Experience
*"Conjunto de metodologías orientadas a diseñar un servicio o producto desde la perspectiva de quién
será el usuario final, no desde quién lo está desarrollando."* Y una frase aparte: **"No se puede
hacer UX sin tener en cuenta al usuario."**

### UI — User Interface
*"Con lo que los usuarios interactúan de forma directa, la capa externa de un producto digital."*
El deck cita a Bonsiepe (1999): *"Una interfaz es un espacio en donde se articula la interacción entre
el cuerpo humano, la herramienta y el objeto de acción."*

### Qué hay que hacer
Diseñar a partir de la **usabilidad** y **centrándonos en el usuario**, respondiendo: **¿Quién usará
el sistema? ¿Qué hará con él?**

### Wireframe
*"Un boceto donde se representa visualmente, de una forma muy sencilla y esquemática, la estructura
de una interfaz."* Se puede hacer **digital o a mano**, y según su **fidelidad** es de baja, media o
alta.

| Fidelidad | Según el deck |
|---|---|
| **Baja (Low-Fi)** | Bocetos rápidos y simplificados, a menudo a mano, en papel o pizarra. Sin detalles: la disposición general y la estructura básica |
| **Media (Mid-Fi)** | Más detallados, con una distribución más cercana a la final, iconografía básica y textos más definidos, **sin colores ni imágenes reales**. Ideales para **validar la navegación y la funcionalidad** |
| **Alta (Hi-Fi)** | Muy cercanos a la versión final, en herramientas digitales (Figma, Adobe XD, Sketch). Siguen enfocados en la estructura, pero pueden tener **interacciones simuladas** (botones que funcionan) y un diseño de pantalla preciso |

**Herramientas que nombra:** Figma, Whimsical, lápiz y papel, Marvel y Adobe XD.

### Los usuarios no leen: escanean
*"Los usuarios no leen palabra por palabra sino que utilizan el comportamiento de 'escaneo' en
búsqueda de palabras clave que encajen con sus intereses del momento. La lectura detallada ocurre
luego de haber escaneado y encontrado información importante."*

### Patrones de lectura (F y Z)
*"Modelos de organización de contenido web (como los patrones en F o Z) que guían la atención del
usuario para mejorar la usabilidad y la experiencia de usuario."* ⬜ Las slides de cada patrón eran
imágenes: el deck no describe en texto cómo es cada uno.

### Interacción mobile y diseño responsive
El deck tiene slides de **interacción mobile** y de **responsive en PC, tablet y celular**. ⬜ Eran
imágenes: no hay texto con lo que dicen.

### Patrones de diseño
*"Soluciones reutilizables a problemas comunes de software, actuando como planos para crear código
eficiente y mantenible."* Remite a las guías de **Android** (material.io) e **iOS**
(developer.apple.com).

### La consigna del taller
**"¡Queremos ver sus wireframes!"** En equipos de proyecto, armar los wireframes teniendo en cuenta:
1. Los **patrones de lectura y de diseño** vistos.
2. La **fidelidad** de los wireframes.
3. Que sean **viables en cuanto a código**.

---

## 3. Aplicación a FraudLens

| Qué | Por qué | Dónde se refleja |
|---|---|---|
| **Contrastar los wireframes con la consigna** | Hay 2 de 9 pantallas (Panel de control y Detalle de una transacción), low-fi y desktop. La consigna pide tener en cuenta patrones, fidelidad y viabilidad en código. **La fidelidad está explícita (baja) y son viables en código** porque copian el frontend del prototipo. **No hay registro de que se hayan pensado con los patrones de lectura** | [`wireframes.md`](../05-producto/wireframes.md) — ⬜ el equipo decide si lo documenta |
| **Los wireframes no son responsive** | MDV los pidió *"desktop first, sin versión responsive"*. El taller tiene un bloque de responsive (PC, tablet, celular). En cambio, **el MVP sí es responsive**: según la documentación del repo del MVP, la interfaz se probó a 1366, 768 y 390 px de ancho | [`wireframes.md`](../05-producto/wireframes.md) · repo del MVP, `docs/design/frontend-testing-lab.md` |
| **Los wireframes quedaron en 2 de 9** | En el guion del 2° Parcial se explica que la interfaz real del prototipo los reemplazó, y la tarjeta se archivó el 11/11. Si en el final preguntan por wireframes, hay que poder explicar esa decisión | [`guion.md`](../02-entregables/presentacion-avances/guion.md) slide 11 |
| **UX empieza por el usuario** | El deck repite que no hay UX sin el usuario. Es coherente con lo que ya tenemos: el research (entrevistas a analistas y encuesta) y el pedido de la *vista unificada del caso* | [`user-research.md`](../05-producto/user-research.md) · [`user-flows.md`](../05-producto/user-flows.md) |
| **"¿Quién usará el sistema? ¿Qué hará con él?"** | Son exactamente las dos preguntas que responden el [User Story Mapping](../05-producto/user-story-map.md) (el analista) y sus 5 pasos | [`user-story-map.md`](../05-producto/user-story-map.md) |
| **Escaneo y patrones de lectura en el panel** | *(S)* El panel del analista es una pantalla de mucha información. Que el usuario escanee en vez de leer refuerza dos reglas que ya están escritas: **el color nunca va solo** y los riesgos altos se distinguen a simple vista | [`paleta.md`](../05-producto/identidad/paleta.md) · HU-04 en el [backlog](../05-producto/product-backlog-borrador.md) |

---

## 4. Qué tenemos que hacer para la próxima

| Tarea | Responsable | Fecha límite | Trello |
|---|---|---|---|
| **Wireframes del proyecto** (la consigna del taller) | ⬜ *(los hizo MDV, 2 de 9)* | ⬜ *(el cronograma pedía el prototipo clickeable para el 21/10)* | [Crear Wireframes y mockups](https://trello.com/c/wtVScuzd) *(archivada el 11/11)* |

---

## 5. Dudas que quedaron

- ⬜ **¿Qué mostraban las slides de patrones F y Z, mobile y responsive?** Eran imágenes.
- ⬜ **¿El docente revisó los wireframes de los equipos?** No hay registro de su devolución.
- ⬜ **¿Hay que mostrar en el final cómo se pensaron los patrones de lectura?** La consigna los pide;
  no hay registro de que se hayan usado.

---

## 6. Términos nuevos para el glosario

- [x] *UX / UI* → pasó de 🔜 a ✅ en [`glosario.md`](../00-proyecto/glosario.md)
- [x] *Wireframe* (baja, media y alta fidelidad) → agregado
- [x] *Escaneo* y *patrones de lectura F y Z* → agregados
- [x] *Diseño responsive* y *patrones de diseño* → agregados
