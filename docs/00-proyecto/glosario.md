# Glosario

Definiciones de referencia del proyecto. **Cada término indica de qué clase sale**, para poder
rastrearlo hasta la fuente.

Estado:
- ✅ **Visto** — el docente ya lo desarrolló, la definición es la de la clase.
- 🔜 **Anunciado** — aparece en el temario pero todavía no se dictó. La definición es provisoria.

---

## Marco general de la materia

### TIF / SIP ✅ *(Clase 1)*
Trabajo Integrador Final / Seminario Integrador Profesional. Una **instancia de aprendizaje que
funciona como puente entre la vida académica y la profesional**, ejecutando un proyecto informático
con nivel de exigencia cercano al del mundo profesional.

### MVP — Minimum Viable Product / Producto Mínimo Viable ✅ *(Clase 1)*
La **versión elemental** de un producto: aquella que reúne sus funcionalidades y atributos **básicos**
para ser lanzada al mercado.

Tres notas de la clase:
- Utiliza los **comentarios reales de los clientes** para mejorar las versiones posteriores.
- Sirve para **"probar las aguas"** antes de comprometer tiempo y dinero con un producto final complejo.
- No es "el producto con menos features". Es **el producto más chico que ya entrega valor**.

**Ejemplos de la clase:**

| Producto | MVP | NO MVP |
|---|---|---|
| Amazon | Tienda en línea para compra/venta de libros con entrega a domicilio | Prime, Prime Video, AWS, Kindle |
| Instagram | App para subir y compartir fotos con filtros básicos | Stories, Reels, Mensajes directos, Grupos |
| Uber | Reservar y pagar un viaje en auto vía iPhone/Smartphone, SMS o web — **sólo en San Francisco** | Ubicación en tiempo real, compartir ubicación, viajes compartidos, estimación de tarifas |

> 🎯 **Aplicado a FraudLens:** el MVP es *scorear una transacción y mostrar su riesgo*.
> NO son parte del MVP: reentrenamiento automático, multi-tenant, alertas por mail, panel de
> administración, integraciones con procesadores de pago reales.

### Producto ✅ *(Clase 1)*
Servicio que vamos a producir con el propósito de **satisfacer una necesidad del usuario**.

### User Research ✅ *(Clase 1)*
Acceso a información sobre el problema. Requisito explícito: **deben ser datos reales**.

Técnicas mencionadas para conocer un problema: **encuestas, entrevistas** (en persona u online),
**observación, reviews, focus group, analytics** y **reportes de otros departamentos**
(Marketing, Finanzas, etc.).

### Grupo vs. Equipo ✅ *(Clase 1)*

| Grupo | Equipo |
|---|---|
| Objetivos individuales | Objetivos compartidos |
| Responsabilidad individual | Responsabilidad individual **y mutua** |
| Éxito o fracaso individual | Éxito o fracaso **colectivo** |

### Brecha de innovación ✅ *(Clase 1 — "la paradoja de la maleta")*
La rueda existe desde el 3500 A.C. y la maleta desde el 600 D.C., pero la **maleta con ruedas**
recién apareció en **1970**. Dos piezas conocidas convivieron milenios sin que nadie las integrara.

> 🎯 **Aplicado a FraudLens:** el machine learning y los motores de reglas antifraude existen hace
> años por separado. El valor no está en inventar una pieza nueva, sino en **integrarlas bien**.

### Pensamiento lateral / El poder de lo opuesto ✅ *(Clase 1)*
Para cada idea lógica o "brillante", existe una idea **opuesta** que también puede ser válida,
desafiando las suposiciones fundamentales.

> *"El pensamiento lateral surge al reconocer que la verdad es una cuestión de perspectiva."*

Ejemplos de la clase: sistemas de direcciones (EE.UU. nombra calles / Japón nombra manzanas),
modelos de negocio en salud (se paga cuando hay enfermedad / los médicos cobran cuando estás sano),
y la ubicación del "uno" en un compás musical.

### Detective de problemas ✅ *(Clase 1)*
Un ingeniero no sólo debe saber programar: debe poder **enfrentar desafíos ambiguos con una
metodología sólida**. (Anécdota de la entrevista de Ann Hiatt con Jeff Bezos: *"¿cuántos paneles
de vidrio hay en Seattle?"*).

---

## Segmentación y problema *(Clases 2 y 3)*

### Segmentación demográfica ✅ *(Clase 2)*
Responde a la pregunta **¿quién es nuestro cliente?** Se basa en variables como **edad, género,
tamaño de familia, ingresos, ocupación, religión, raza y nacionalidad**.

> El docente muestra que **no alcanza sola**, con el contraste **Príncipe Carlos vs. Ozzy Osbourne**:
> mismos datos demográficos, personas completamente distintas.

### Segmentación por comportamiento ✅ *(Clase 2)*
Divide a la población según su **comportamiento, uso y hábitos**.

> 🎯 **Aplicado a FraudLens:** es la segmentación que nos sirve. Nuestro usuario no se define por
> edad ni ingresos, sino por **qué hace** con las transacciones.

### Segmentación geográfica ✅ *(Clase 2)*
Divide según ubicación. Ejemplo del deck: las ediciones locales de **Vogue**.

### Árbol de Problemas ✅ *(Clases 2 y 3)*
Herramienta que separa **causas** → **problema central** → **efectos/consecuencias**.

Ejemplo del deck: *Frecuentes accidentes de ómnibus* como problema central, con causas
(conductores imprudentes, vehículos en malas condiciones, calles en mal estado) y efectos
(pérdida de confianza, pasajeros heridos, pasajeros que llegan tarde).

### Fuentes de un problema ✅ *(Clases 2 y 3)*
Necesidades insatisfechas · Debilidades de la competencia · Feedback de usuarios · Innovación/Tecnología.

### 5 Por Qué (5 Why) ✅ *(Clases 2 y 3)*
Análisis de causa raíz proveniente de **Lean**: preguntar "¿por qué?" repetidamente hasta llegar a
la causa de fondo.

> *"No debemos dejarnos engañar por lo que a primera vista parece la causa de un problema.
> Nuestra solución sería ineficaz."*

### Criterios de evaluación de un problema ✅ *(Clase 3)*
Cuatro ejes: **áreas a las que afecta** · **gravedad** · **duración** · **número de problemas
simultáneos**. Ver [nota de la Clase 3](../01-clases/clase-03-seleccion-problema.md#ejercicio-identifica-tu-problema).

---

## Design Thinking y User Research *(Clase 4)*

### Design Thinking ✅ *(Clase 4)*
Metodología **centrada en el usuario** para la resolución de problemas complejos, que busca generar
soluciones innovadoras mediante un enfoque **iterativo y no lineal**. Se basa en la **empatía**, la
**creatividad** y la **experimentación**.

**Las 5 etapas:** Empatizar (Entender) → Definir (Enfocar) → Idear (Explorar) → Prototipar
(Construir) → Testear (Aprender). **No es una línea recta.**

> *"Design Thinking asegura que estás construyendo el producto correcto; Agile asegura que lo estás
> construyendo correctamente."*

### La Trinidad del Desarrollo de Software ✅ *(Clase 4)*
La intersección de tres ejes es la **innovación / tu MVP**:

| Eje | Pregunta |
|---|---|
| **Deseabilidad** (Humanos) | ¿Lo quieren? |
| **Factibilidad** (Tecnología) | ¿Podemos programarlo? |
| **Viabilidad** (Negocio) | ¿Tiene sentido financiero? |

### User Persona ✅ *(Clase 4)*
Representación del usuario tipo. El formato del docente tiene tres bloques:
**Características** (edad, familia, ocupación, intereses, localización) · **Momento/Escenario** ·
**Motivaciones**.

### Mapa de Empatía ✅ *(Clase 4)*
Herramienta para **"ponernos en los zapatos"** del usuario. Cuadrantes: **¿Qué piensa y siente?** ·
**¿Qué oye?** · **¿Qué ve?** · **¿Qué dice y hace?** · **Esfuerzos** (miedos, frustraciones,
obstáculos) · **Resultados** (deseos, medida del éxito).

### Escenario Actual / AS-IS ✅ *(Clase 4)*
Cómo se comporta la persona con el proceso **hoy**, para identificar sus **puntos de dolor**.

> *"¡La solución que seleccionemos debe pasar por estos puntos de dolor!"*

### User Journey Map / Customer Journey Map ✅ *(Clase 4)*
Mapa con **todas las etapas** por las que pasa el usuario durante un ciclo de compra o potencial
compra. Objetivo: **determinar cómo se sienten los clientes** e identificar puntos de dolor.

### "¿Cómo podríamos nosotros…?" ✅ *(Clase 4)*
Fórmula para redactar el problema en la etapa **Definir**. Obliga a nombrar al usuario y su
restricción concreta.

| ❌ | ✅ |
|---|---|
| "Hacer una app de dietas" | "¿Cómo podríamos ayudar a **estudiantes universitarios sin tiempo** a planificar comidas saludables **con presupuesto limitado**?" |

### NS/NC ✅ *(Clase 4)*
**"No Sabe / No Contesta"**. Opción de respuesta para cuando el encuestado desconoce la información
(NS) o prefiere no responder (NC). Evita forzar una opinión y **mejora la calidad de los datos**.

### Buenas prácticas de encuesta ✅ *(Clase 4)*
Evitar preguntas de **"respuesta ideal"** (que inducen la respuesta) · limitar las preguntas
abiertas y hacerlas opcionales · usar **rangos impares** (3, 5 o 7 opciones) con punto medio neutro ·
**ordenar** las respuestas y mantener el orden · agregar *"Otros"* y *"NS/NC"* · **anonimizar** ·
agrupar variables continuas en clases y outliers en *"otros"*.

---

## Método de trabajo exigido por el docente

### 6 Sombreros para Pensar ✅ *(consigna del docente)*
Método de **Edward de Bono** para analizar un problema desde seis perspectivas separadas, evitando
que se mezclen en una sola discusión. **No pienses como una persona; pensá como un equipo.**

| Sombrero | Rol | Qué aporta |
|---|---|---|
| ⚪ **Blanco** | Analista racional | Sólo hechos verificables **y qué datos faltan** |
| 🔴 **Rojo** | Mente emocional | Emociones, miedos, intuiciones — **sin justificar** |
| ⚫ **Negro** | Crítico estratégico | Riesgos y escenarios donde la decisión **fracasa** |
| 🟡 **Amarillo** | Optimista estratégico | Oportunidades y valor si funciona |
| 🟢 **Verde** | Pensamiento creativo | Ideas nuevas **sin filtrar** |
| 🔵 **Azul** | Director estratégico | Integra todo y **propone la decisión** |

Método completo y prompt del docente: [`docs/04-metodologia/seis-sombreros.md`](../04-metodologia/seis-sombreros.md).
Decisión de adopción: [0003](../03-decisiones/0003-metodo-seis-sombreros.md).

---

## Metodología ágil

### Sprint ✅ *(Clase 1 y Clase 09)*
Iteración de trabajo de duración fija. **Duración en esta cátedra: 2 semanas**, y cada sprint tiene un
**objetivo definido** (ej.: *"Armar mockup"*, *"Armar módulo de IA"*) — *Clase 09*. El deck de la
Clase 1 decía que el cursado tiene **4 sprints**; el cronograma oficial no lo confirma. **FM (2026-10-07): no hay una cantidad fija de sprints; se arrancó "la semana pasada" y "no es muy estricto"** ([P-31](preguntas-abiertas.md#p-31)).

### Sprint Review ✅ *(Clase 1 y Clase 09)*
Instancia donde el equipo presenta los avances del sprint. **Los presentadores rotan semana a
semana.** Sólo se admite uno desaprobado y un ausente. Formato de la cátedra (*Clase 09*): **al final
de cada sprint, 5 minutos, dos personas por equipo**, contando *¿qué hicieron y cómo? ¿qué problemas
tuvieron y cómo podemos ayudarlos? ¿qué van a hacer en el próximo sprint?*. En Scrum la facilita el
**Product Owner**.

### Retrospectiva / Sprint Retrospective ✅ *(Clase 1, Clase 09 y Clase 12)*
Reunión de fin de sprint donde el equipo revisa **cómo trabajó** (no qué construyó) y define mejoras.
Al cierre del cuatrimestre hay una **Big Retro**. Reglas de la cátedra (*Clase 09*): **el facilitador
no es siempre el mismo** y **se documenta en el Trello**.

Definición del Taller de Retrospectivas (*Clase 12*): *"Es una reunión especial en la cual un equipo
decide hacer una pausa para reflexionar sobre el trabajo realizado, ver qué lecciones pueden
capitalizar y decidir cómo aplicar lo que aprendieron en el futuro cercano."*

### Los 5 pasos de la retro ✅ *(Clase 12)*
1. **Armar el escenario** (objetivo, dar tiempo a "llegar"). 2. **Recolectar datos** ("acordarse" de lo
sucedido). 3. **Indagar** (por qué pasó, mirar el bosque y no el árbol). 4. **Decidir qué hacer**
(**1 o 2 temas**, con planes concretos). 5. **Cerrar** (próximos pasos, agradecer, feedback al
facilitador).

### Premisa de la retro ✅ *(Clase 12)*
*"Independientemente de lo que descubramos, entendemos y creemos realmente que cada uno hizo el mejor
trabajo que pudo, dado lo que sabía en el momento, sus habilidades y conocimientos, los recursos
disponibles y la situación correspondiente."*

### Retrospectiva Clásica · Start / Stop / Continue ✅ *(Clase 12)*
Dos formatos de retro. **Clásica:** habla de resultados y desempeño del sprint — *¿qué salió bien? ¿qué
salió mal? ¿qué podemos mejorar?* **Start / Stop / Continue:** habla de hábitos del equipo — qué
empezar a hacer, qué dejar de hacer y qué mantener.

### Daily / Weekly ✅ *(Clase 1, mencionadas)*
Reuniones de seguimiento basadas en lineamientos ágiles.

### Agilidad / Mindset ágil ✅ *(Clase 09)*
**Agilidad:** *la capacidad de crear y responder al cambio para tener éxito en un entorno incierto y
turbulento.* **Mindset ágil:** forma de pensar centrada en colaboración, adaptabilidad, aprendizaje
continuo y entrega constante de valor; **"ser ágil"** (valores y principios) antes que **"hacer ágil"**
(prácticas).

### Manifiesto Ágil ✅ *(Clase 09 — texto: fuente externa)*
Declaración de 2001 de 17 autores. Dice que **valoramos más**: *individuos e interacciones* sobre procesos y herramientas · *software
funcionando* sobre documentación extensiva · *colaboración con el cliente* sobre negociación contractual · *respuesta ante el cambio* sobre
seguir un plan. El deck de la Clase 09 muestra solo una de las cuatro frases y nombra 12 principios cuyo texto no llegó: ver la
[nota de la Clase 09](../01-clases/clase-09-agile-scrum-kanban.md#manifiesto-por-el-desarrollo-ágil-de-software).

### Scrum ✅ *(Clase 09)*
Marco ágil que optimiza la gestión de proyectos con un enfoque iterativo e incremental, en ciclos
cortos llamados sprints. **Roles:** **Product Owner** (voz del cliente, define el product backlog,
valida los entregables de cada sprint) · **Scrum Master** (facilitador, líder servil, remueve
impedimentos) · **Scrum Team** (5 a 9 personas, interdisciplinario y autoorganizado) ·
**Stakeholders**. **Reuniones:** **Daily Scrum** · **Sprint Planning** · Sprint Review · Sprint
Retrospective.

### Kanban ✅ *(Clase 09)*
Método basado en **visualizar el flujo de trabajo** y mejorarlo de forma continua: tarjetas en un
tablero con una columna por estado. No es específico del desarrollo de software.

### WIP — Work in Progress ✅ *(Clase 09)*
Límite de trabajo en curso: foco solo en las tareas actuales para terminar más rápido cada elemento.

### Lead Time / Cycle Time ✅ *(Clase 09)*
**Lead Time:** desde que se solicita el elemento (se crea en el backlog) hasta que se entrega
funcional al usuario final. **Cycle Time:** desde que el equipo empieza a trabajarlo activamente
(*"En Progreso"*) hasta que se completa (*"Done"*).

### PBI — Product Backlog Item ✅ *(Clase 09)*
Elemento del Product Backlog.

### Story Points · Fibonacci · T-Shirt Sizing ✅ *(Clase 09)*
**Story Points:** unidades que miden el esfuerzo de una tarea, con escala discreta. **Fibonacci**
(1, 2, 3, 5, 8, 13, 21 … 40, 100) para features/tareas; **T-Shirt Sizing** (S · M · L · XL) para épicas.

### Planning Poker ✅ *(Clase 09)*
Técnica de estimación: se describe la HU, se debate, cada persona elige una carta y **a la cuenta de 3
todos las muestran**; se escucha a los de los extremos (outliers) y se repite si no hay consenso. Lo
que importa es la conversación, no el puntaje.

### DoD — Definition of Done ✅ *(Clase 09)*
Definición de cuándo una historia está terminada; se acuerda **de antemano**, antes de estimar.

### User Story Mapping (USM) ✅ *(Clase 10)*
Manera visual y colaborativa de definir el **mapa de funcionalidades** de un producto, ordenado por
prioridad. 4 pasos: objetivo del usuario → User Journey → descomponer en tareas → definir MVP y
releases (línea punteada). Permite ver qué entra al MVP y qué a futuros releases.

### Product Backlog / Sprint Backlog ✅ *(Clase 10)*
**Product Backlog:** lista dinámica de los elementos del producto; lo de mayor prioridad está más
refinado. **Sprint Backlog:** los PBI de mayor prioridad que se planifican para una iteración.

### User Flow / Diagrama de flujo ✅ *(Clase 10)*
**User Flow:** el camino que sigue un usuario al interactuar con un producto, desde que accede hasta
que completa la acción deseada. Se representa con **diagramas de flujo** (izquierda→derecha,
arriba→abajo, sin cruzar líneas), con formas distintas para decisiones del usuario y del sistema.

### Historia de Usuario (HU) ✅ *(Clase 10)*
Descripción breve de algo que el cliente quiere. **Título:** verbo en infinitivo. **Formato:** *Como*
[rol] *quiero* [funcionalidad] *para* [objetivo]. Debe cumplir las **3 C's**: **Card** (cabe en una
tarjeta), **Conversación** (se completa hablando, sin ambigüedad), **Confirmación** (criterios para
saber si está terminada).

### Criterios de aceptación ✅ *(Clase 10)*
Requerimientos que deben cumplirse para dar por terminada una HU. Formato: **Dado** [precondición]
**cuando** [acción] **entonces** [consecuencia].

### INVEST ✅ *(Clase 10)*
Cómo saber si una HU es buena: **I**ndependiente · **N**egociable · **V**alorable · **E**stimable ·
**S**mall · **T**esteable.

### MoSCoW ✅ *(Clase 10)*
Priorización: **Must** (necesario en el sprint) · **Should** (importante pero no necesario) · **Could**
(deseable, mejora la experiencia a bajo costo) · **Won't** (menor criticidad, bajo valor o no
apropiado *en este momento* — en el futuro, puede ser).

### Épica ✅ *(Clase 10)*
Historia de usuario tan grande que el equipo la descompone en historias de tamaño manejable.

### SPIDR / Spike ✅ *(Clase 10)*
Criterio para partir épicas: **S**pikes · **P**aths · **I**nterfaces · **D**ata · **R**ules. Un
**Spike** es una investigación o prueba de concepto cuyo objetivo es **determinar qué hay que hacer
en otra HU** (ej.: ¿podemos integrarnos con Mercado Pago?).

---

## Diseño y experiencia

### UX — User Experience ✅ *(Clase 13)*
*"Conjunto de metodologías orientadas a diseñar un servicio o producto desde la perspectiva de quién
será el usuario final, no desde quién lo está desarrollando."* **No se puede hacer UX sin tener en
cuenta al usuario.**

### UI — User Interface ✅ *(Clase 13)*
*"Con lo que los usuarios interactúan de forma directa, la capa externa de un producto digital."*

### Heurísticas 🔜
Se usaron las **heurísticas de Nielsen** para revisar el prototipo de FGR ([`prototipo.md`](../05-producto/prototipo.md)).
⬜ **El Taller de Diseño UX/UI (Clase 13) no las menciona en el texto que llegó**: no hay definición de la cátedra.

### Wireframe ✅ *(Clase 13)*
*"Un boceto donde se representa visualmente, de una forma muy sencilla y esquemática, la estructura de
una interfaz."* Digital o a mano. Según su fidelidad: **baja** (bocetos rápidos, solo estructura),
**media** (iconografía básica y textos, sin colores ni imágenes reales; sirve para validar navegación y
funcionalidad) o **alta** (muy cercano al producto final, puede tener interacciones simuladas).

### Escaneo · Patrones de lectura (F y Z) ✅ *(Clase 13)*
Los usuarios **no leen palabra por palabra: escanean** buscando palabras clave, y leen en detalle
después. Los **patrones de lectura** (en F o en Z) son modelos de organización del contenido que guían
la atención del usuario.

### Diseño responsive ✅ *(Clase 13, mencionado)*
Diseño que se adapta a PC, tablet y celular. ⬜ El deck lo muestra con imágenes, sin definición en texto.

### Patrones de diseño ✅ *(Clase 13)*
*"Soluciones reutilizables a problemas comunes de software, actuando como planos para crear código
eficiente y mantenible."* Guías de referencia: material.io (Android) y la de Apple (iOS).

### Segmentación de usuarios / Target ✅ *(Clase 2)*
Definir a quién le hablamos. Ver la sección [Segmentación y problema](#segmentación-y-problema-clases-2-y-3).

---

## Estrategia y negocio

### Estrategia del Océano Azul 🔜 *(Bloque 1)*
Buscar mercados sin competencia directa en lugar de competir en mercados saturados.
Temas asociados: **Competencia** y **Diferenciación**.

### Benchmarking 🔜 *(Bloque 1)*
Comparación sistemática contra soluciones existentes.

### BMC — Business Model Canvas ✅ *(Clase 07)*
Herramienta para definir y crear modelos de negocio innovadores. Simplifica el negocio en 4
grandes áreas (Clientes, Oferta, Infraestructura, Viabilidad Económica) y 9 bloques: segmentos de
clientes, propuesta de valor, canales, relación con clientes, fuentes de ingreso, recursos clave,
actividades clave, socios clave, estructura de costos.

### P&L — Profit & Loss ✅ *(Clase 07)*
El "excel" donde se cargan los costos y se planean las ganancias de un proyecto: identificar
recursos y tareas, calcular Horas-Hombre, separar costos fijos/variables, registrar egresos e
ingresos, y analizar viabilidad (inversión inicial, cuándo llegan ingresos y beneficio).

### Horas-Hombre (HH) ✅ *(Clase 07)*
Unidad para medir el costo de trabajo: cantidad de tiempo que un trabajador dedica a una
actividad. Ejemplo: 2 personas × 3 horas = 6 HH.

### Modelos de monetización ✅ *(Clase 07)*
Las 5 técnicas dadas en clase: Freemium, Pago por descarga, Compras In-App, Suscripciones y
Anuncios In-App *(esta última, explícitamente no recomendada por el docente)*.

### Long Tail / Cebo y Anzuelo / Plataforma Multilateral ✅ *(Clase 07)*
Tres patrones de modelo de negocio: **Long Tail** (vender poca cantidad de mucha variedad),
**Cebo y Anzuelo** (producto barato que engancha a la compra repetitiva de algo con mejor margen),
**Plataforma Multilateral** (crea valor conectando 2+ grupos de clientes interdependientes).

### Roadmap 🔜 *(Bloque 1 / Management 3.0)*
Plan temporal de evolución del producto.

### Management 3.0 🔜
Enfoque de gestión centrado en las personas. Temas: **equipo de trabajo, roadmap, feedback**.

---

## Métricas

### KPI — Key Performance Indicator 🔜 *(Sprint 4)*
Indicador que mide el desempeño de algo que ya está ocurriendo.

### OKR — Objectives and Key Results 🔜 *(Sprint 4)*
Objetivo cualitativo + resultados clave medibles que indican si se alcanzó.

> Diferencia práctica: el **OKR** define a dónde querés llegar; el **KPI** mide cómo venís.

---

## Presentación

### The Pitch ✅ *(Clase 1)*
Presentación final: **presentación, defensa y demo con todos los integrantes del equipo**.
Hay un **Simulacro de The Pitch** previo. Quien no se presenta queda **ausente**.

### Storytelling · Oratoria · Demo 🔜 *(Bloque de presentaciones)*
Hay **Taller de Oratoria** y **Taller de Escritura** en el bloque de planificación.

---

## Comunicación y estrategia (Clases 05 y 06)

### Elevator Pitch
Presentación de una idea en **20 segundos** — lo que dura un viaje en ascensor. ✅ *Clase 05 (2/9)*

⚠️ La **Clase 14** lo define distinto: *"una exposición ultracorta de entre **30 y 60 segundos** (lo que
duraría un viaje en ascensor), pensada para resumir la identidad y el valor de una idea de forma
rápida"*. Las dos son material de la cátedra; no se eligió una.

### Pitch ✅ *(Clase 14)*
*"Una presentación verbal y visual breve y persuasiva con la que se busca explicar una idea, proyecto
o negocio para captar el interés de inversores, clientes o socios."* Tipos: **Elevator Pitch**,
**Pitch Deck** (3 a 5 minutos de diapositivas con problema, solución, mercado y equipo), **Pitch de
Ventas** y **Pitch Cinematográfico**.

### Recorrido del pitch ✅ *(Clase 14)*
Cinco partes: **contexto y necesidad → solución → valor → fundamento → cierre y siguiente paso**. Para
5 minutos, la clase propone: contexto 0:30, solución 1:15, valor 0:45, evidencia y límites 1:15, cierre
0:45 y 0:30 de margen.

### Filtro de 5 preguntas ✅ *(Clase 14)*
Antes de diseñar el pitch: ¿para qué presento? ¿quién escucha y qué sabe? ¿qué necesita comprender?
¿qué dudas puede tener? ¿qué idea quiero que recuerde?

### Fundamento de una afirmación ✅ *(Clase 14)*
Cada afirmación necesita su prueba: lo que el producto **permite** se fundamenta con el recorrido del
prototipo; lo que el usuario **logra**, con la **observación** de su uso; un beneficio como **"ahorra
tiempo"**, con **comparación o datos**. En el cierre se separa **qué podemos sostener hoy** de **qué
falta validar**.


### Concepto Delta ✅ *(Clase 15)*
Las 3 facetas para *"calibrar el enfoque comercial"* antes de producir un video: **Nicho, Oferta y
Servicio**, con **público objetivo, transformación y vehículo**. ⬜ El deck no deja claro cómo se
emparejan.

### Embudo de venta ✅ *(Clase 15)*
Guía al usuario desde el descubrimiento hasta la adquisición: **atracción** (videos cortos, primera
interacción) → **consideración** (demo dinámica, generar confianza) → **conversión** (pitch final con
propuesta de valor diferencial y CTA).

### Fórmula de oro del guion ✅ *(Clase 15)*
**Gancho inicial → problema → solución → valor diferencial → CTA.** Se baja a imágenes con un
*storyboard*.

### CTA — Call to Action / Llamada a la acción ✅ *(Clase 15)*
El cierre que le dice al público qué hacer a continuación. Es el último paso del embudo y de la
fórmula del guion.

### B-Roll / Inserts ✅ *(Clase 15)*
Planos detalle del software funcionando (o del hardware) que se graban aparte para enriquecer el
montaje del video.
### Storytelling con datos
Convertir datos en una historia con inicio, desarrollo y conclusión, para que informen **y**
persuadan. *"Los datos informan, pero las historias transforman."* ✅ *Clase 05 (2/9)*

### Análisis exploratorio vs. explicativo
**Exploratorio:** buscar hallazgos entre cientos de variables. **Explicativo:** mostrar únicamente
lo relevante. El error clásico es obligar a la audiencia a *"reabrir ostras"* — hacerle recorrer la
exploración en vez de mostrarle la conclusión. ✅ *Clase 05 (2/9)*

### La Gran Idea
Destilar todo un análisis en **una oración completa**, con un punto de vista único y específico.
✅ *Clase 05 (2/9)*

### Storyboard inverso
Técnica de revisión: leer **sólo los títulos** de las diapositivas como si fueran un párrafo. Si la
historia no se entiende así, la estructura falla. ✅ *Clase 05 (2/9)*

### Océano Rojo / Océano Azul
**Rojo:** competir en un mercado existente, batir rivales, elegir entre valor *o* costo.
**Azul:** crear espacio de mercado nuevo, hacer irrelevante a la competencia, alcanzar valor *y*
bajo costo. Kim y Mauborgne (INSEAD). ✅ *Clase 06 (5/9)*

### Innovación de valor
La piedra angular del océano azul: una estrategia de **«y-y», no de «o-o»**, que rompe el
intercambio convencional entre valor y costo. **No es lo mismo que innovación tecnológica.**
✅ *Clase 06 (5/9)*

### Las cuatro acciones (Eliminar · Reducir · Incrementar · Crear)
Herramienta para construir un océano azul. *Eliminar* y *reducir* bajan costos; *incrementar* y
*crear* elevan el valor. ✅ *Clase 06 (5/9)*

### Curva de valor / Lienzo estratégico
Gráfico donde el eje X son los factores competitivos, el eje Y el nivel de oferta, y cada curva un
competidor. Se busca el **espacio blanco**. Curvas convergentes delatan un océano rojo.
✅ *Clase 06 (5/9)*

### Benchmarking
Estudio de los competidores para entender cómo se mueven en el mercado y cómo diferenciarse.
**Es continuo, no sólo al inicio.** ✅ *Clase 06 (5/9)*

### No clientes (tres niveles)
**Nivel 1:** a punto de entrar al mercado. **Nivel 2:** lo rechazan conscientemente. **Nivel 3:**
nunca fueron considerados. *"Los no clientes revelan más que los clientes satisfechos."*
✅ *Clase 06 (5/9)*

## Términos del dominio (FraudLens)

> Estos **no** salen de las clases: son del dominio del problema. Se irán refinando con el
> User Research y las decisiones técnicas.

### Transacción
Operación individual a evaluar (monto, medio de pago, comercio, timestamp, ubicación, etc.).

### Score de riesgo
Valor que estima la probabilidad de que una transacción sea fraudulenta.

### Motor de reglas
Sistema tradicional de detección basado en condiciones predefinidas. El proyecto lo
**complementa**, no lo reemplaza.

### Falso positivo
Transacción legítima marcada como fraude. Molesta al cliente y le cuesta plata al comercio.

### Falso negativo
Fraude que pasa sin ser detectado.

> ⚠️ En detección de fraude los datos están fuertemente **desbalanceados** (los fraudes son una
> fracción mínima), por lo que *accuracy* no es una métrica válida. Habrá que decidir cuáles sí.
> Ver [P-06](preguntas-abiertas.md#p-06).
