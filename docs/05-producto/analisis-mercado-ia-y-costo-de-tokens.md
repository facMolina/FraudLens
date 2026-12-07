# Análisis de mercado — cómo integrar modelos de IA más potentes cuidando el costo de tokens

| | |
|---|---|
| **Estado** | 🟡 **Análisis, sin decisión.** Las opciones de la sección 4 son **propuestas de Claude Code**; elige el equipo |
| **Fecha** | 2026-12-07 |
| **Pedido por** | Facundo Molina (FM), para el Final regular (9/12): *"proponeme opciones que también apliquen empresas reconocidas, para justificar nuestra decisión"* |
| **Armado con** | Claude Code: lectura del código del MVP y búsqueda web |
| **Pendiente** | Decisión del equipo con [6 Sombreros](../04-metodologia/seis-sombreros.md) (es una decisión que se puede tomar mal de más de una manera) y registro como decisión numerada |

Fuentes: **(C)** código del MVP, leído el 2026-12-07 · **(W)** fuente web, con link · **(S)** sugerencia de Claude Code.

> ⚠️ **Casi todas las cifras de la sección 3 las publica la propia empresa.** Son lo que cada empresa
> dice de su producto, no mediciones independientes. Se citan como *"según la empresa"*.

---

## 1. Qué hace hoy el MVP *(C)*

Repo del MVP: [`mateolewinzon/fraudlens`](https://github.com/mateolewinzon/fraudlens).

| Aspecto | Hoy |
|---|---|
| Quién decide | **Un modelo de lenguaje en Groq**, por defecto `openai/gpt-oss-20b`, detrás del contrato propio `DecisionModel` |
| Cuándo se llama al modelo | **En cada transacción** que entra por `POST /api/transaction-evaluations` |
| Contexto que se envía | La transacción + **hasta 50 transacciones aprobadas** anteriores del mismo usuario (`HISTORY_LIMIT = 50`) |
| Límites que ya existen | **Timeout de 30 s**, **sin reintentos** (`maxRetries: 0`), salida validada contra un **esquema** |
| Lo que no existe | **Tope de tokens de salida**, caché, filtro previo por reglas, otro modelo de respaldo |
| Plan | Cuota gratuita de Groq: *"no se garantiza una cantidad de requests"* (README del MVP) |

**Por qué importa:** el costo crece con **cada transacción** y con **el tamaño del historial**. Si
FraudLens cambia a un modelo más potente, que suele ser más caro por token, ese costo se multiplica.

---

## 2. Qué hace la industria del fraude *(W)*

| Empresa | Qué dice que hace | Fuente |
|---|---|---|
| **Sift** | Combina **reglas, machine learning y revisión manual**: las reglas pueden aceptar, rechazar o mandar a revisión, y los puntajes del modelo se suman a las reglas. Recomienda correr reglas y modelo juntos mientras el modelo madura | [Sift: rules vs. ML](https://sift.com/blog/rules-vs-machine-learning-need-win/) · [How Sift works (2025)](https://sift.com/wp-content/uploads/2025/06/How_Sift_Works_ebook_2025.pdf) |
| **Stripe Radar** | Usa **modelos entrenados propios** (pasó de XGBoost + red neuronal a una red neuronal sola en 2022) y en 2025 presentó un **Payments Foundation Model** entrenado con decenas de miles de millones de transacciones. Según Stripe, la detección de ataques de *card testing* pasó de 59% a 97% | [How we built it: Stripe Radar](https://stripe.com/blog/how-we-built-it-stripe-radar) · [Expanding Stripe Radar](https://stripe.com/au/blog/expanding-stripe-radar-to-protect-more-of-your-business) |
| **Mastercard** | *Decision Intelligence Pro*: IA generativa y análisis de relaciones entre entidades que, según Mastercard, mejora el puntaje en **menos de 50 ms**, con +20% de detección promedio y −85% de falsos positivos en su propio análisis | [Mastercard, feb. 2024](https://newsroom.mastercard.com/news/press/2024/february/mastercard-supercharges-consumer-protection-with-gen-ai) |

**Lo que tienen en común:** ninguno manda **cada** transacción a un modelo grande de propósito
general. Usan **capas** (reglas, modelo entrenado propio, revisión humana) y reservan lo más costoso
para donde suma.

---

## 3. Técnicas de la industria para bajar el costo de usar modelos de lenguaje *(W)*

| Técnica | Qué es | Quién la ofrece o la estudió | Cifra que publican |
|---|---|---|---|
| **Cascada de modelos** | Se prueba primero un modelo barato; solo si su respuesta no alcanza, se pasa a uno más caro | **FrugalGPT** (Chen, Zaharia y Zou; Stanford y UC Berkeley; TMLR 2024) | Hasta **98% menos costo** con la calidad del mejor modelo, en sus pruebas — [arXiv 2305.05176](https://arxiv.org/abs/2305.05176) |
| **Enrutamiento automático** | Un componente elige, pedido por pedido, qué modelo responde según costo y calidad | **AWS** (Bedrock Intelligent Prompt Routing) · **Microsoft** (Foundry model router) | AWS: *"hasta 30%"* menos costo — [AWS](https://aws.amazon.com/bedrock/intelligent-prompt-routing/). Microsoft no publica un ahorro promedio — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-router) |
| **Caché del prompt** | Las instrucciones fijas que se repiten en cada pedido se cobran más barato después de la primera vez | **Anthropic** (Claude) | Hasta **90% menos costo** y 85% menos latencia en prompts largos; **no** reduce los tokens de salida — [Anthropic](https://www.anthropic.com/news/prompt-caching) |
| **Procesamiento por lotes** | Pedidos que no necesitan respuesta inmediata se mandan juntos y se resuelven en hasta 24 h | **OpenAI** (Batch API) | **50% de descuento** frente a la API sincrónica — [OpenAI](https://developers.openai.com/api/docs/guides/batch) |

> ⚠️ El procesamiento por lotes **no sirve para decidir una compra en tiempo real**. Sirve para
> tareas que pueden esperar, como re-evaluar el historial o armar reportes.

---

## 4. Opciones para FraudLens *(S — propuestas, sin decidir)*

| Opción | Cómo funcionaría | Quién hace algo parecido | A favor | En contra |
|---|---|---|---|---|
| **A. Filtro previo por reglas** | Las transacciones obvias se resuelven con reglas, sin llamar a ningún modelo. El modelo solo ve las dudosas | Sift (capas de reglas y modelo) | Ya está pensado en el repo: la regla de monto mínimo (CU-02, [decisión 0005](../03-decisiones/0005-recorte-alcance-mvp.md)) aprueba sin ejecutar el modelo | Las reglas hay que mantenerlas, que es justo el problema que FraudLens viene a resolver |
| **B. Cascada de modelos** | Decide primero el modelo chico (el actual). Si el caso cae en una "zona gris", se pasa a un modelo más potente | FrugalGPT · AWS · Microsoft | Paga el modelo caro solo en los casos difíciles | Hay que definir cuándo un caso es "zona gris"; hoy el puntaje del MVP **no está calibrado** |
| **C. Modelo entrenado para el puntaje + IA generativa para explicar** | Un modelo entrenado con datos históricos da el puntaje rápido y barato; el modelo de lenguaje solo redacta la explicación, y solo en los casos rechazados o a revisar | Stripe (modelo propio) · Mastercard (puntaje + IA generativa) | Es lo que hacen los grandes. **Coincide con la [decisión 0006](../03-decisiones/0006-tres-datasets-para-el-modelo.md)** (modelo entrenado con 3 datasets), que hoy no está implementada | Es el cambio más grande: hay que entrenar y medir un modelo |
| **D. Ajustes que sirven con cualquier opción** | Tope de tokens de salida · caché de las instrucciones fijas · resumir el historial en vez de mandar 50 transacciones · lotes para lo que no es en tiempo real | Anthropic · OpenAI | Bajan el costo sin cambiar la arquitectura | Por sí solos no resuelven que cada transacción llame a un modelo |

**El contrato `DecisionModel` ya facilita las cuatro** *(C)*: los servicios de negocio no conocen al
proveedor, así que se puede agregar otro modelo o un paso previo sin reescribir la evaluación.

### Una lectura posible para la presentación *(S, a validar)*
Las opciones no son excluyentes. Un camino que se apoya en lo que ya hace la industria sería: **A y D
ahora** (reglas para lo obvio y ajustes de costo), **C como evolución** (el modelo entrenado de la
0006), y **B** si se quiere sumar un modelo más potente antes de tener el modelo entrenado. **Es una
lectura, no una decisión.**

---

## 5. Qué falta para decidir

- [ ] Que el equipo elija una opción o una combinación, con **6 Sombreros** (el rojo lo escribe el equipo).
- [ ] Registrarla como **decisión numerada** (la próxima es la **0009**).
- [ ] Si se menciona en el Final, decir que es el **plan**, no algo implementado.
- [ ] ⬜ No hay datos de **cuánto cuesta hoy** cada evaluación: el MVP usa la cuota gratuita de Groq y no registra tokens.
