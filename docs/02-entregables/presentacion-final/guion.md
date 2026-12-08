# Speech de la presentación v2 — Final regular 9/12

> Borrador escrito por Claude Code a pedido de FM. **Cada uno revíselo y ajústelo con sus palabras.** Lo que dice «Si preguntan» no se dice: es respaldo para las preguntas del profe. En la presentación, la tecla **N** muestra este mismo texto como notas.

## Reparto

| Presenta | Slides | Tiempo aprox. |
|---|---|---|
| ML · Mateo Lewinzon | 1, 3 y el pitch en inglés de la 12 | ≈ 1:15 |
| FM · Facundo Molina | 4, 5 y 6 | ≈ 2:15 |
| FGR · Francisco Guerrero Rojas | 7 (comenta el video), 8 y 9 | ≈ 2:05 |
| MDV · Mateo Diaz Valdez | 10, 11 y el QR de la 12 | ≈ 1:50 |
| — | 2 (video de la intro, nadie habla) | 0:40 |

**Total ≈ 8:05**

## 1. Portada

**ML · 0:10** — Buenas. Somos FraudLens: Mateo Diaz Valdez, Francisco Guerrero Rojas, Mateo Lewinzon y Facundo Molina. En ocho minutos les mostramos qué construimos, cómo lo validamos y hacia dónde va. Arrancamos con un video corto.

## 2. Intro (video)

**Video de la intro · 0:40** — Nadie habla: corre solo, con voz y música. Al terminar pasa ML.

## 3. Un problema, tres actores

**ML · 0:40** — El fraude golpea distinto a cada actor. El analista de fraude es quien decide: tiene la información dispersa y alertas que no explican por qué saltaron. La fintech o el banco es quien paga: pierde plata por el fraude que pasa y clientes por los rechazos injustos. Y el usuario final es quien lo sufre: para el 68 % de los que encuestamos, lo peor es que le aprueben una operación que no hizo, y el 75 % no recibió una explicación clara. FraudLens es para los tres, pero lo compra la fintech o el banco y lo usa el analista.

**Si preguntan:** el cliente es la fintech o el banco (decisión 0004, 14/9). Cuántos respondieron la encuesta: dar el número real del análisis del Perfil C.

## 4. Aplicamos la teoría en cada etapa

**FM · 0:50** — ¿Cómo lo armamos? Aplicando la teoría de la materia en cada etapa. El problema lo bajamos con el Árbol de Problemas y los 5 Por Qué. A los usuarios los segmentamos y los entendimos con Design Thinking: entrevistas, encuesta, User Persona y Mapas de Empatía. La estrategia salió del benchmarking, el Océano Azul y el Business Model Canvas. El producto lo recortamos con User Story Mapping y MoSCoW, y lo diseñamos con User Flows y UX/UI. Y para trabajar en equipo usamos Scrum y Kanban en Trello, con retrospectivas. Todo quedó en un repositorio que funciona como centro de cómputos: decisiones numeradas, cada una analizada con los 6 Sombreros, bitácora de cada sesión y quién hizo qué.

**Si preguntan:** el repo es el registro (decisión 0001); el código del MVP vive en otro repositorio. Las cifras salen del repo al 7/12.

## 5. Validamos con quienes viven el problema

**FM · 0:40** — Validamos con quienes viven el problema. Entrevistamos en profundidad a dos expertos: un analista de fraude y un analista de producto de la industria. Los dos pidieron lo mismo: menos falsos positivos, que cada alerta traiga las señales que la explican, la información en un solo lugar y una persona supervisando las decisiones sensibles. Eso es FraudLens: cada decisión viene con motivos y señales, todo queda en un panel, y complementa al analista, no lo reemplaza. La encuesta, además, nos corrigió una hipótesis: creíamos que lo peor para el usuario era el rechazo, y resultó ser que le aprueben algo que no hizo. Por eso la explicación pasó al centro del producto.

**Si preguntan:** entrevistas del 16/9 (Nicolás, analista de fraude; Agustín, analista de producto). El plan pedía 2-3 por perfil: hicimos una por perfil, y lo decimos.

## 6. Por qué elegir FraudLens

**FM · 0:45** — ¿Por qué elegirnos? Primero, porque no le pedimos a nadie que tire lo que ya tiene. Relevamos seis competidores, Sift, Feedzai, Forter, Signifyd, Riskified y ClearSale, y todos compiten por ser el sistema antifraude. FraudLens se suma al que ya existe. Segundo, cada decisión viene explicada, que es lo que pidieron los expertos y los usuarios. Tercero, se integra por API en cualquier canal: en el video lo van a ver en una billetera y en una tienda online. Y cuarto, no dependemos de un proveedor de IA: el modelo está detrás de un contrato propio y se puede cambiar sin tocar la API.

**Si preguntan:** la explicabilidad sola es tendencia de la industria en 2026 (lo vimos en el Océano Azul); lo libre es ser complemento. Sigue siendo una hipótesis a validar con clientes.

## 7. Demo (video)

**FGR · 0:46, comentando encima** — [Billetera] Una billetera virtual consulta a FraudLens antes de cada pago. Llega uno de 850 mil pesos, en un comercio nuevo y desde otro país: lo frena antes de debitar y el cliente ve por qué. [Tienda] La misma API en una tienda online: una compra de alto monto desde Estados Unidos con tarjeta argentina se frena antes de cobrar; el comprador ve un mensaje neutro. [Panel] Y del lado de FraudLens, todo llega a un solo panel, con el puntaje, los motivos y las señales de cada decisión.

**Si preguntan:** las pantallas del video están recreadas a partir del MVP con datos de prueba; los valores salen de evaluaciones reales contra la API. La app real se puede probar con el QR del final.

## 8. Cómo está construido

**FGR · 0:40** — Así está construido. El canal del cliente, una billetera o una tienda, manda la transacción a la API de FraudLens. La API busca en MongoDB hasta 50 operaciones aprobadas del mismo usuario como contexto, y le pide la decisión a un modelo de lenguaje a través de nuestro contrato, DecisionModel; hoy el proveedor es Groq. Vuelve aprobada o rechazada con motivos, señales y puntaje, y queda en el panel del analista. Si la IA no responde, no se aprueba nada. Todo en Next.js con TypeScript, en un solo deploy en Vercel, disponible en fraudlens-two.vercel.app.

**Si preguntan:** el modelo entrenado de la decisión 0006 no está implementado: elegir LLM, modelo entrenado o ambos es una decisión abierta. MongoDB es el stack del MVP; la 0007 con PostgreSQL era del prototipo.

## 9. Cuidamos los datos desde el diseño

**FGR · 0:40** — ¿Cómo cuidamos los datos críticos del cliente? Primero, no guardando lo que no necesitamos: ni número de tarjeta ni nombre; sólo identificadores, monto, comercio y países. Eso también es lo único que le llega al modelo. Segundo, todo viaja cifrado: HTTPS en la app y TLS obligatorio hacia la base. Tercero, la base, MongoDB Atlas, cifra el almacenamiento con AES-256 por defecto. Y las claves de la IA y de la base viven sólo en el servidor, nunca en el navegador. Lo que falta, y lo decimos: autenticación por cliente en la API, que es lo primero del post-MVP.

**Si preguntan:** el cifrado en reposo y el TLS obligatorio son los valores por defecto de MongoDB Atlas según su documentación. Hoy la API no tiene autenticación.

## 10. La IA, en el equipo y en el producto

**MDV · 0:50** — La IA estuvo en dos lugares. En cómo trabajamos: Claude Code para el repositorio, la documentación y parte del código del MVP; Claude y Codex para el prototipo; Nano Banana para explorar la identidad visual; y ElevenLabs para las voces de los videos. Todo está declarado según los lineamientos de la UADE, y cada aporte lo revisó el equipo. Y en el producto: un modelo de lenguaje decide y explica cada transacción. Para no quemar tokens, hoy le pasamos como mucho 50 operaciones de historial, hacemos una sola llamada sin reintentos, con un tope de 30 segundos y respuesta estructurada. Para sumar modelos más potentes, la propuesta es la que usa la industria: que reglas simples resuelvan lo obvio, un modelo chico primero y el grande sólo en los casos dudosos, y caché y lotes donde se pueda.

**Si preguntan:** las opciones están en el análisis de mercado del repo (FrugalGPT, AWS Bedrock, Azure, Anthropic, OpenAI). Elegir una es decisión del equipo, todavía pendiente. Hoy no medimos el costo por evaluación.

## 11. Lo que viene, y cómo se paga

**MDV · 0:45** — ¿Hacia dónde va? Hoy el MVP decide, explica y muestra todo en un panel. La segunda versión suma alertas, explicaciones más profundas, umbrales configurables en vivo y reentrenamiento. Después vienen la versión multi-cliente, las integraciones con procesadores de pago reales, la gestión de reclamos y contracargos y modelos más avanzados. El negocio es una suscripción SaaS B2B: paga la fintech o el banco y lo usa su equipo antifraude. Como referencia, el mercado cobra entre 99 y 500 dólares por mes en las herramientas más simples y entre 2.000 y 10.000 en las plataformas completas. Es una hipótesis: el próximo paso es validar precio con clientes.

**Si preguntan:** los precios son de otros, no una cotización nuestra. Todavía no hablamos de precio con un cliente potencial.

## 12. Cierre: pitch en inglés y QR

**ML · pitch en inglés · ≈ 0:25** — Every second, payments get approved, and fraud slips through with them. Rules only catch what someone already expected. FraudLens works alongside the fraud system a fintech or bank already has: it analyzes every transaction with AI, using the customer's history, and returns a decision with clear reasons in seconds. One API, any channel. Stop fraud before it happens.

**MDV · QR · ≈ 0:15** — Y para que lo prueben ustedes: escaneen el QR. Es la versión para celular, con datos ficticios: van a ver cómo llegan las transacciones y cómo FraudLens las frena. Muchas gracias. ¿Preguntas?
