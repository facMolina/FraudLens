# Clase 02 — Segmentación de usuarios · Target · Selección de problema

| | |
|---|---|
| **Fecha** | ⬜ *(completar)* |
| **Docente** | Daniel Britez |
| **Material crudo** | [`material/clase-02-segmentacion.md`](material/clase-02-segmentacion.md) · complemento: [control de cumplimiento normativo con un plugin de Claude](material/clase-02-cumplimiento-normativo-plugin-claude.md) *(cargado el 2026-12-07)* |
| **Cargada por** | Facundo Molina |
| **Fecha de carga** | 2026-09-02 |

> ⚠️ **Nota sobre la fuente.** El deck de esta clase es muy visual y la conversión a Markdown llegó
> bastante dañada: hay texto de imágenes mezclado y palabras repetidas. Acá está **sólo lo que se
> lee con certeza**. Lo que no se pudo reconstruir está marcado como hueco, no completado a ojo.

---

## 1. De qué se trató

Dos temas: **cómo se segmenta a los usuarios** (a quién le hablamos) y **cómo se elige y define un
problema**. La clase abre con "saberes previos" repasando la Clase 1, presenta el concepto de
**mercado** y los distintos tipos de segmentación, y cierra con herramientas para analizar problemas.

**Qué pasó en esta clase con nuestro equipo:** expusimos las ideas de problema que teníamos.
En ese momento todavía estábamos evaluando varios proyectos.

---

## 2. Conceptos

### Segmentación demográfica

Responde a la pregunta: **¿quién es nuestro cliente?**

Se basa en variables como **edad, género, tamaño de familia, ingresos, ocupación, religión, raza y
nacionalidad**.

### ¿Es suficiente esta segmentación?

El docente plantea el contraste **Príncipe Carlos vs. Ozzy Osbourne**: dos personas con datos
demográficos prácticamente idénticos (misma edad aproximada, mismo país, ambos hombres, ambos
casados, ambos con altos ingresos y notoriedad pública) que son **completamente distintas** como
consumidores.

> **Conclusión:** la segmentación demográfica sola **no alcanza**.

### Segmentación por comportamiento

Divide a la población según su **comportamiento, uso y hábitos**.

En el deck se ilustra con capturas de e-commerce (recomendaciones tipo *"También te pueden
interesar"* en MercadoLibre) y con el caso **Rolex & Cinema – "Every Hero Needs an Ally"**.

### Segmentación geográfica

Divide según ubicación. Se ilustra con las ediciones locales de **Vogue** (Vogue México, Vogue
France), y con marcas que operan distinto según el territorio.

> ⚠️ **Hueco:** el deck muestra logos (UADE, edenor, HSBC, ICBC, Amazon, Uber, Airbnb) asociados a
> los tipos de segmentación, pero la conversión no conserva qué logo ilustra qué punto.
> **A confirmar con el docente o con apuntes de clase.**

### ¿Qué es un problema?

La clase abre la sección con la pregunta directa al curso: **"¿Qué es un problema para ustedes?"**

### Árbol de Problemas

Herramienta para separar **causas**, **problema central** y **efectos/consecuencias**.

Ejemplo del deck (transporte):

| Nivel | Contenido |
|---|---|
| **Efectos** | Pérdida de confianza en la empresa de transporte · Pasajeros heridos o muertos · Pasajeros llegan tarde |
| **Problema central** | Frecuentes accidentes de ómnibus |
| **Causas** | Conductores imprudentes · Vehículos en malas condiciones · Calles en mal estado |
| **Causas de fondo** | Vehículos obsoletos · Deficiente estado de mantenimiento |

### De dónde salen los problemas

El deck lista cuatro fuentes:

- **Necesidades insatisfechas**
- **Debilidades de la competencia**
- **Feedback de usuarios**
- **Innovación / Tecnología**

### 5 Por Qué (5 Why) — Análisis de causa raíz

Técnica de análisis de causa raíz proveniente de **Lean**.

> *"No debemos dejarnos engañar por lo que a primera vista parece [ser la causa] de un problema.
> Nuestra solución sería ineficaz."*

> ⚠️ **Hueco:** la frase está parcialmente cortada en la conversión. El sentido es claro, la
> redacción textual no.

---

## Material complementario: control de cumplimiento normativo con un plugin de Claude

> 📚 **Cargado el 2026-12-07** (FM, con Claude Code y el conector de Google Drive). Estaba en la carpeta
> `002 - Clase` del Drive de la cátedra y no se había cargado. **No figura el autor.**
> Material: [`material/clase-02-cumplimiento-normativo-plugin-claude.md`](material/clase-02-cumplimiento-normativo-plugin-claude.md).

**Qué es.** Un instructivo para usar el plugin **"Legal"** de Claude (Configuración → Plugins →
Anthropic → Legal) y su comando **`/legal:compliance-check`**: se describe la idea del proyecto, dónde
funciona y el formato de salida, y el plugin devuelve una lista de consideraciones legales ordenadas
por prioridad. Trae un ejemplo completo: una app para un consultorio odontológico con pacientes
menores de edad en CABA.

> ⚠️ **La segunda parte del documento es la salida de la IA, no una fuente legal.** Tiene referencias
> que hay que verificar antes de citarlas. Dos ejemplos *(observación de Claude Code, a verificar)*:
> nombra a la **AEPD**, que es la agencia **española** de protección de datos (en Argentina el control
> de datos personales lo tiene la **AAIP**), y compara con un artículo del **GDPR**, que es europeo. Las
> leyes que cita no se verificaron una por una. **Ninguna norma de ese ejemplo se usa en un documento
> de FraudLens sin ir a la fuente primaria.**

> 🎯 **Aplicado a FraudLens** *(S, sugerencia de Claude Code)*:
> - El repo ya trabaja una norma: las Comunicaciones **"A" 8471 y "A" 8473 del BCRA** sobre gestión del
>   riesgo de fraude ([`problema.md`](../05-producto/problema.md)). **Lo que no tiene es un análisis de
>   protección de datos personales**, y FraudLens procesa transacciones con identificador de usuario,
>   monto, comercio y país.
> - El mismo comando se podría correr para FraudLens como punto de partida. ⬜ Lo decide el equipo, y
>   si se usa, **va en la [declaración de uso de IA](../00-proyecto/declaracion-uso-ia.md)** y el resultado
>   se verifica con las fuentes.

---

## 3. Aplicación a FraudLens

> ⚠️ Esta sección está **incompleta a propósito**. La bajada real depende de definir el usuario
> objetivo, que es justo lo que todavía no está resuelto
> ([P-07](../00-proyecto/preguntas-abiertas.md#p-07)).

| Qué | Por qué |
|---|---|
| **La segmentación demográfica no nos sirve sola** | Nuestro usuario no se define por edad ni ingresos, sino por **qué hace**: revisar operaciones sospechosas. La segmentación relevante para FraudLens es **por comportamiento** |
| Armar el **Árbol de Problemas** de FraudLens | Todavía no está hecho → [P-13](../00-proyecto/preguntas-abiertas.md#p-13) |
| Aplicar los **5 Por Qué** al problema del fraude | ¿Por qué se escapan fraudes? ¿Por qué las reglas no los detectan? Todavía no está hecho |
| Identificar de qué **fuente** sale nuestro problema | De las cuatro que lista el docente, FraudLens parece venir de *"debilidades de la competencia"* (los sistemas de reglas actuales) e *"innovación/tecnología"*. **A validar en equipo**, no está decidido |

---

## 4. Qué pidió para la próxima clase

Textual del deck:

- **Repensar todas las alternativas de problemas**
- **Redacción del problema con su segmentación y target** *(adelantan primer entregable)*
- **Deciden cuál será la problemática que desean abordar**, con acompañamiento de las profes

> ✅ La decisión de la problemática se tomó en la **Clase 3**.
> 🔲 La **redacción del problema con segmentación y target** — estado a confirmar
> ([P-13](../00-proyecto/preguntas-abiertas.md#p-13)).

---

## 5. Dudas que quedaron

- ¿Qué ilustraba cada logo en las láminas de segmentación? *(hueco de la conversión)*
- ¿La "redacción del problema con su segmentación y target" ya se entregó?
  → [P-13](../00-proyecto/preguntas-abiertas.md#p-13)

---

## 6. Términos nuevos para el glosario

- [x] Segmentación demográfica
- [x] Segmentación por comportamiento
- [x] Segmentación geográfica
- [x] Árbol de Problemas
- [x] 5 Por Qué (5 Why)
