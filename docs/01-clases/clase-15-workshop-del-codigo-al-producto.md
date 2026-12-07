# Clase 15 — Workshop: Del Código al Producto (marketing y video del proyecto)

| | |
|---|---|
| **Fecha** | ⬜ **A confirmar.** La carpeta del Drive se creó el 7/11 y el archivo es del 1/11. El [cronograma](../00-proyecto/cronograma.md) no anuncia este tema |
| **Docente** | **Afterbow producciones** *(según el deck; no figura el nombre de una persona)* |
| **Material** | `014 - Workshop - Sem.pdf` → [`material/clase-15-workshop-del-codigo-al-producto.md`](material/clase-15-workshop-del-codigo-al-producto.md). ⚠️ El archivo dice "014" pero está en la carpeta 015 |
| **Cargada por** | Facundo Molina (FM), con Claude Code |
| **Fecha de carga** | 2026-12-07 |

> ⚠️ **Conversión.** El texto se sacó con el conector de Google Drive. La slide de contenidos y la del
> Concepto Delta llegaron con las columnas mezcladas, y **la consigna de la actividad no llegó**.

---

## 1. De qué se trató

Es un workshop sobre **cómo comunicar un proyecto de software con video**. Parte de una frase: *"la
mayoría de los ingenieros en sistemas son los que menos saben de marketing, pero son los que mejor
servicio ofrecen"*. Recorre el proceso completo de un video promocional: el **enfoque comercial**
(Concepto Delta, propósito y diferenciación), la **estrategia** (objetivo del video, formatos, el
lenguaje de cada red), el **plan de contenido** (embudo de venta, pilares, cronograma), la
**preproducción** (la fórmula del guion y el storyboard), la **producción** (formato, iluminación,
tips de grabación) y la **postproducción** (edición y lo que no puede faltar en el video final).

Para FraudLens importa porque **ya existe un video de demo de 40 segundos** y la
[decisión 0008](../03-decisiones/0008-demos-billetera-y-tiendanube.md) dice que *"se decidió en clase
que hay que tener un video de la demo que presente a FraudLens desde el punto de vista de sus
clientes"*. ⬜ No está registrado si esa decisión salió de este workshop.

---

## 2. Conceptos

### Concepto Delta (las 3 facetas)
Antes de producir hay que *"calibrar el enfoque comercial"*. El deck nombra tres facetas: **Nicho,
Oferta y Servicio**, y debajo **público objetivo, transformación y vehículo**. ⬜ Llegó en dos filas
sueltas: se lee como tres pares (nicho → público objetivo, oferta → transformación, servicio →
vehículo), pero el emparejamiento no está escrito.

### Propósito y diferenciación
*"Entender el trasfondo de la comunicación para destacar frente a la competencia."*

### Estrategia de contenido
- **Objetivo del video:** define la locación, el guion, el formato, el tipo y la duración.
- **Formatos:** *short-form* (Reels, TikTok) para captar rápido; *long-form* para demostraciones
  profundas o pitchs.
- **El lenguaje de las redes:** como se elige un lenguaje de programación según el entorno, *"cada red
  social exige su propia sintaxis y estilo de comunicación"*.

### Embudo de venta
Guía al usuario *"desde el descubrimiento hasta la adquisición"*:

| Etapa | Según el deck |
|---|---|
| **Atracción** | Videos cortos enfocados en la primera interacción con el cliente |
| **Consideración (demo dinámica)** | Buscar **generar confianza** |
| **Conversión (pitch final)** | Cierre comercial con **propuesta de valor diferencial** y **llamada a la acción (CTA)** |

**Pilares de contenido:** educativo, promocional y humano. **Cronograma:** calendarizar para evitar
sobrecargas de último momento.

### Fórmula de oro del guion
**Gancho inicial → Problema → Solución → Valor diferencial → CTA.**
Se acompaña con la **estructuración de planos** (*storyboard*): qué se ve en cámara, la interfaz o el
equipo, en cada línea del guion.

### Producción
- **Para redes, siempre grabar en vertical, en 4K y a 60 fps.**
- **Mentalidad resolutiva:** aprovechar lo que hay (por ejemplo, grabar audio de respaldo con otro
  celular si no hay micrófono).
- **Iluminación:** cuidar la luz al grabar para no perder calidad al corregir después.
- **Regla de los 3 segundos:** silencio antes y después de hablar, para editar más fácil.
- **Inserts (B-Roll):** planos detalle del software funcionando para enriquecer el montaje.

### Postproducción
- **Edición:** recomienda **CapCut**.
- **Soporte:** Adobe Podcast AI para mejorar la voz; Pexels o Pixabay para recursos libres de derechos.
- **Lo que no puede faltar en el video final:** **subtítulos integrados**, **cortes dinámicos** para
  mantener el ritmo y **música de fondo** bien ecualizada.

---

## 3. Aplicación a FraudLens

> Todo lo de esta sección es **(S) sugerencia de Claude Code**. Nada está decidido por el equipo.

| Qué | Por qué | Dónde se refleja |
|---|---|---|
| **Contrastar el video de demo con el workshop** | Ya existe [`fraudlens-demo-40s.mp4`](../05-producto/demo/fraudlens-demo-40s.mp4) (FGR). Revisado el archivo: **40 s, horizontal 1920 × 1080, 30 fps, con pista de audio**. ⬜ No sé si tiene subtítulos integrados ni música: no lo puedo ver | [decisión 0008](../03-decisiones/0008-demos-billetera-y-tiendanube.md) |
| **El formato depende de dónde se use** | El workshop pide **vertical, 4K y 60 fps para redes**. El video actual es **horizontal**, que sirve para proyectarlo en la presentación. Solo haría falta otra versión si el equipo lo quiere publicar en redes | ⬜ el equipo decide |
| **La fórmula del guion para el video y para el pitch** | *Gancho → problema → solución → valor diferencial → CTA* es casi el mismo recorrido de la [Clase 14](clase-14-del-codigo-a-la-conversacion.md) (contexto, solución, valor, fundamento, cierre). El guion de la demo de FGR arranca por la solución (*"así se ve FraudLens desde el lado de una fintech"*): no tiene gancho ni problema, porque el problema lo cuenta el resto de la presentación | [`guion-demo.md`](../02-entregables/presentacion-final/guion-demo.md) |
| **La demo es la etapa de "consideración"** | En el embudo, la demo dinámica sirve para **generar confianza**. Encaja con lo que muestra la demo de FraudLens: la misma API frenando un pago sospechoso en dos clientes distintos | [`guion-demo.md`](../02-entregables/presentacion-final/guion-demo.md) |
| **Valor diferencial** | El embudo cierra con una propuesta de valor diferencial. Lo que el repo sostiene hoy es el **posicionamiento como complemento** del antifraude que el cliente ya tiene, como **hipótesis** del [benchmarking](../05-producto/benchmarking.md) | [`benchmarking.md`](../05-producto/benchmarking.md) |
| **Inserts del software funcionando** | La billetera, la tienda y el panel de FraudLens son justamente el *B-Roll* que el workshop recomienda | Video de demo |

---

## 4. Qué tenemos que hacer para la próxima

⬜ El deck tiene una slide de **actividad**, pero **la consigna no llegó** en el texto. Si se pidió un
video o una pieza de marketing, lo tiene que contar alguien que estuvo.

---

## 5. Dudas que quedaron

- ⬜ **¿Cuál era la actividad del workshop?** No llegó.
- ⬜ **¿La decisión 0008 (tener un video de demo) salió de este workshop?** La 0008 dice que *"se
  decidió en clase"*, sin fecha.
- ⬜ **¿El video de demo tiene subtítulos y música?** No lo pude ver.
- ⬜ **¿Cómo se emparejan las 3 facetas del Concepto Delta?** Llegaron en dos filas sueltas.

---

## 6. Términos nuevos para el glosario

- [x] *Concepto Delta* → agregado a [`glosario.md`](../00-proyecto/glosario.md), con la duda del emparejamiento
- [x] *Embudo de venta* → agregado
- [x] *Fórmula de oro del guion* → agregado
- [x] *CTA (llamada a la acción)* → agregado
- [x] *B-Roll / inserts* → agregado
