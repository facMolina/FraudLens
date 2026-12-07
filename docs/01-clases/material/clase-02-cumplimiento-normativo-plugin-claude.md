# Material complementario — Clase 02 · Control de cumplimiento normativo con un plugin de Claude

> **Origen:** carpeta `002 - Clase` del Drive de la cátedra ("Clases Miércoles Noche"), junto al deck de
> la Clase 02. **Archivo original:** el documento de Google `Cumplimiento Normativo - Plugin de Claude v1.0`.
> **Autor:** no figura en el documento.
> **Cómo se cargó:** Claude Code leyó el documento con el conector de Google Drive (2026-12-07), a pedido
> de FM. Las capturas de pantalla del instructivo no llegaron (eran imágenes).
>
> ⚠️ **Qué es y qué no es.** La primera parte es un **instructivo** (cómo usar el plugin). La segunda es el
> **resultado que devolvió la IA** para un ejemplo (un consultorio odontológico en CABA). **No es una
> fuente legal.** Ver la [nota de la Clase 02](../clase-02-segmentacion-y-problema.md#material-complementario-control-de-cumplimiento-normativo-con-un-plugin-de-claude)
> antes de usar cualquier norma de acá.
>
> Los emojis del original llegaron ilegibles y se reemplazaron por *[emoji]*. El resto se transcribe tal cual.

---

## Parte 1 — Instructivo

# Instructivo de Control de Cumplimiento Normativo (compliance-check) usando un plugin de Claude - Anthropic

Desde "Configuración" de Claude de Anthropic, ir a "Plugins"

*(captura: no llegó)*

Buscar el plugin llamado "Legal" en el apartado de "Anthropic":

*(captura: no llegó)*

Agregarlo al sistema y volver a la ventana de diálogo para un nuevo chat.

Luego desde la ventana de chat, explicar la idea que se quiere desarrollar:

Ejemplo de prompt para un consultorio odontológico + odontopediatría (menores de edad).

Utilizar la "/" y seleccionar "legal compliance check" tal como muestra a continuación y explicar
detalles de la idea de proyecto y el formato de salida para facilitar el manejo del análisis.

> ***/legal:compliance-check*** quiero desarrollar una aplicación para un consultorio de odontología que
> también tiene la especialidad de odontopediatría para la atención de pacientes menores de edad, el
> proyecto incluye la digitalización de las historias clínicas de todos los pacientes, un módulo de
> facturación y seguimiento de agenda para gestionar el calendario del consultorio. Analiza el proyecto
> que está basado en la Ciudad Autónoma de Buenos Aires en la República Argentina. Genera una lista de
> consideraciones ordenadas por prioridad en formato markdown

---

## Parte 2 — Resultado del análisis de "compliance-check" (salida de la IA, tal cual)

Voy a consultar el skill de cumplimiento regulatorio para analizar este proyecto en profundidad.
Perfecto. Ahora voy a hacer un análisis riguroso de tu proyecto en el contexto normativo argentino. La
situación es delicada: estás manejando datos de menores de edad en un consultorio odontológico, lo que
involucra múltiples capas regulatorias críticas.

### Cumplimiento Regulatorio: App de Gestión Clínica Odontopediátrica — CABA, República Argentina

**Resumen Ejecutivo**

**Estado:** [emoji] REQUIERE REVISIÓN LEGAL ANTES DE PROCEDER

Este proyecto toca cuestiones críticas de protección de datos de menores, privacidad en salud y
regulación sanitaria. No es un "procede con condiciones" — es un "procede solo después de validación
legal profesional". Las consecuencias de fallos normativos incluyen sanciones significativas,
responsabilidad penal en casos de violación de derechos de menores y daño reputacional irreversible.

#### [emoji] Consideraciones Críticas (Prioridad Máxima)

**1. Protección de Datos de Menores de Edad**
- **Jurisdicción aplicable:** Ley Nacional 25.326 (Protección de Datos Personales) + Ley 26.061 (Protección Integral de Niños, Niñas y Adolescentes)
- **Situación:** Estás procesando datos de menores. La Ley 26.061 impone obligaciones específicas sobre consentimiento, interés superior del niño, y autoridades parentales
- **Acción inmediata:** Consultar con abogado especializado en derecho de menores Y protección de datos · Establecer quién puede autorizar el acceso a historias clínicas de menores (padres/tutores, solo uno o ambos) · Diseñar mecanismo de consentimiento informado que cumpla Ley 26.061 (no es suficiente consentimiento genérico)
- **Riesgo:** Responsabilidad penal por falta de protección de derechos de menores

**2. Secreto Profesional Médico + Digitalización de Historias Clínicas**
- **Jurisdicción aplicable:** Código Penal Art. 156 (secreto profesional) · Resolución 1047/07 del Ministerio de Salud (Historias Clínicas) · Ley 17.622 (Secreto Profesional)
- **Situación crítica:** La digitalización de historias clínicas requiere autorización de la CABA y cumplimiento de estándares específicos de seguridad
- **Acción inmediata:** Obtener autorización previa de la Subsecretaría de Regulación de la Salud (CABA) antes de migrar historias clínicas en papel a sistema digital · Implementar medidas de seguridad que cumplan normas sanitarias (auditorías, copias de seguridad, encriptación de datos en tránsito y reposo) · Establecer protocolos de quién puede acceder a qué información (control granular) · Definir período de retención de datos clínicos (mínimo 10 años para menores, a veces más)
- **Riesgo:** Prisión de 6 meses a 2 años (Art. 156 Código Penal) si se viola el secreto profesional

**3. Consentimiento Informado de Responsables de Menores**
- **Situación:** No basta el consentimiento de los padres para recopilar datos. Es un acto médico que requiere consentimiento informado específico
- **Acción inmediata:** Redactar formulario de consentimiento informado que especifique qué datos se recopilan y por qué, cómo se almacenan y quién tiene acceso, período de retención, derechos del responsable (acceso, rectificación, eliminación si es posible) y riesgos de seguridad · Obtener firma de ambos padres o tutores (o verificar quién tiene patria potestad) · Guardar evidencia de que el consentimiento fue informado y voluntario
- **Riesgo:** Consentimiento inválido = acceso ilegal a datos = responsabilidad civil y penal

**4. Regulación Sanitaria Específica de Odontología**
- **Jurisdicción aplicable:** Decreto 1549/1977 (Ley de Ejercicio de la Odontología) · Legislación de CABA sobre profesiones sanitarias · Normas de la Autoridad de Aplicación (CABA)
- **Situación:** Tu app debe ser auditada/aprobada por autoridad sanitaria si procesa datos clínicos
- **Acción inmediata:** Consultar con Colegio Odontológico de la Plata u organismo equivalente en CABA · Verificar si tu app requiere registro/aprobación previa · Documentar que cumple normas de seguridad y confidencialidad exigidas
- **Riesgo:** Ejercicio ilegal de profesión / facilitación ilegal de práctica sanitaria

**5. Datos Sensibles: Salud de Menores**
- **Jurisdicción aplicable:** Ley 25.326 (que clasifica datos de salud como sensibles)
- **Restricción legal:** Los datos sensibles (incluida salud) requieren consentimiento explícito y solo pueden procesarse bajo condiciones específicas (contrato, ley, interés vital)
- **Acción inmediata:** Identificar base legal para procesar datos de salud de menores (¿contrato con responsables del paciente? ¿obligación legal de retención? ¿interés vital?) · No asumir que "es para atender mejor" es base legal válida
- **Riesgo:** Multa de hasta 5 salarios mínimos vitales y moviles (SMVM) por procesamiento no autorizado

#### [emoji] Regulaciones Operacionales (Prioridad Alta)

**6. Facturación + Datos Financieros**
- **Jurisdicción aplicable:** Código Fiscal de CABA · Normas AFIP sobre registración de comprobantes · Resoluciones de la AFIP sobre facturación electrónica
- **Situación:** El módulo de facturación debe integrar con sistemas tributarios
- **Acción inmediata:** Implementar facturación respaldada por AFIP (RG 4620 o sucesoras) · Garantizar trazabilidad de cada transacción · Separar datos financieros de datos clínicos en acceso de permisos · Cumplir retención fiscal de datos (mínimo 5-7 años)
- **Riesgo:** Sanciones fiscales, inhabilidad para ejercer

**7. Seguridad de Datos Personales (Medidas Técnicas)**
- **Jurisdicción aplicable:** Ley 25.326 Art. 9 (medidas de seguridad)
- **Estándares recomendados:** Encriptación AES-256 para datos en reposo · TLS 1.2+ para datos en tránsito · Control de acceso basado en roles (RBAC) · Auditoría de acceso (quién accedió qué, cuándo, desde dónde) · Análisis de vulnerabilidades / pentesting antes de lanzamiento
- **Acción inmediata:** Realizar Evaluación de Impacto en Protección de Datos (EIPD) · Documentar todas las medidas técnicas y organizacionales · Implementar plan de respuesta ante breaches
- **Riesgo:** Responsabilidad civil por daños si hay breach

**8. Derechos de Acceso, Rectificación y Eliminación**
- **Jurisdicción aplicable:** Ley 25.326 Arts. 14-16
- **Obligación:** Responsables del paciente tienen derecho a acceder a todos los datos (Art. 14), rectificar datos inexactos (Art. 15) y eliminar datos (Art. 16) — CON RESTRICCIONES por retención legal
- **Acción inmediata:** Implementar panel de usuario que permita solicitar acceso/rectificación · Establecer workflow de 10 días hábiles para responder (estándar argentino) · Crear procedimiento para eliminación con excepciones por retención legal/sanitaria · Documentar todas las solicitudes y respuestas
- **Riesgo:** Multa por no respetar derechos de datos personales

**9. Notificación de Breaches de Seguridad**
- **Jurisdicción aplicable:** Ley 27.680 (notificación de incidentes de ciberseguridad, 2023)
- **Obligación crítica:** Si hay breach, debes notificar a responsables de los datos (padres/tutores) sin demora indebida, al organismo de control (AEPD o equivalente en CABA) y potencialmente a autoridades sanitarias
- **Acción inmediata:** Implementar sistema de monitoreo de seguridad · Diseñar plan de respuesta ante incidentes · Redactar plantilla de notificación de breach · Definir cadena de escalación
- **Riesgo:** Responsabilidad civil agravada por falta de notificación oportuna

**10. Política de Privacidad y Términos de Uso**
- **Acción inmediata:** Redactar política de privacidad específica para menores (en lenguaje comprensible), que incluya qué datos se recopilan, cómo se usan (solo para atención clínica, no marketing), con quién se comparten (AFIP, autoridades, etc.), duración de retención, derechos (acceso, rectificación, eliminación) y contacto del responsable de datos · Obtener consentimiento específico ANTES de usar la app
- **Riesgo:** Incumplimiento de Ley 25.326

#### [emoji] Consideraciones Complementarias (Prioridad Media)

**11. Transferencia de Datos a Terceros**
- **Situación:** ¿Usarás cloud (AWS, Google Cloud, Microsoft Azure)? Si está fuera de Argentina: requiere análisis de transferencias internacionales
- **Acción:** Verificar si el proveedor cumple normas argentinas · Evaluar dónde se almacenan datos exactamente · Implementar cláusulas contractuales estándar si se necesita transferencia
- **Riesgo:** Incumplimiento de Ley 25.326 (datos no pueden salir del país sin autorización)

**12. Responsabilidad del Consultorio como Titular de Datos**
- **Situación:** El consultorio odontológico es titular de datos (controlador)
- **Obligación:** Registrarse ante AEPD (Agencia de Protección de Datos, aunque puede variar en CABA) · Designar responsable de protección de datos (DPO, aunque no siempre obligatorio en entidades privadas pequeñas) · Mantener registros de procesamiento (Art. 30 GDPR análogo)
- **Acción:** Verificar con AEPD si se requiere inscripción · Designar persona responsable de protección de datos internamente
- **Riesgo:** Sanciones administrativas

**13. Gestión de Agenda + Otros Datos Personales**
- **Situación:** Agenda contiene datos de contacto (teléfono, email) de menores y responsables. Restricción: estos datos también están protegidos
- **Acción:** Aplicar mismas medidas de seguridad a datos de agenda que a historias clínicas · No usar datos de contacto para marketing sin consentimiento explícito · Limitar acceso de staff (solo quien atiende citas relevantes)
- **Riesgo:** Exposición de datos de menores

**14. Auditoría Interna + Controles de Acceso**
- **Acción:** Implementar logs de acceso (quién accedió a qué dato, cuándo) · Realizar auditorías internas periódicas · Entrenar staff en protección de datos · Establecer sanciones internas por acceso no autorizado
- **Riesgo:** Responsabilidad por acceso interno no autorizado

**15. Cumplimiento de Leyes Futuras**
- **Situación:** Argentina está evaluando una Ley de Datos Personales más estricta (análoga a GDPR)
- **Acción:** Diseñar app de forma que sea escalable a regímenes más estrictos: usar principios de privacy by design · Implementar capacidad de data portability desde el inicio
- **Riesgo:** Necesidad de reingeniería si sale nueva ley

#### [emoji] Matriz de Riesgos Resumida

| Riesgo | Severidad | Probabilidad | Mitigación Crítica |
|---|---|---|---|
| Violación de secreto profesional médico | Muy Alta | Media | Autorización sanitaria previa + encriptación |
| Breach de datos de menores | Muy Alta | Media | Security audit + plan de respuesta |
| Consentimiento inválido de responsables | Muy Alta | Alta | Formulario legal + firma de ambos padres |
| Incumplimiento tributario (facturación) | Alta | Media | Integración AFIP certificada |
| Falta de base legal para procesar datos de salud | Alta | Alta | Análisis explícito de base legal |
| Transferencia de datos sin autorización | Alta | Depende | Verificar ubicación exacta de servidores |
| Acceso no autorizado interno | Media | Media | Controles de acceso + auditoría |

#### [emoji] Pasos Inmediatos (Roadmap de Compliance)

1. **SEMANA 1:** Contactar abogado especializado en derecho sanitario + odontología, protección de datos (menores específicamente) y regulación de CABA
2. **SEMANA 2-3:** Obtener asesoría sobre autorización de Subsecretaría de Salud (CABA), requisitos de consentimiento informado y base legal para procesar datos de menores
3. **SEMANA 4-6:** Redactar documentación legal: formularios de consentimiento informado, política de privacidad (versión para menores) y términos de uso
4. **SEMANA 7-8:** Implementar técnicas: encriptación de datos, control de acceso por roles, auditoría de acceso, análisis de vulnerabilidades
5. **SEMANA 9-10:** Testing + Validación: pentesting, validación de cumplimiento legal, capacitación de staff
6. **SEMANA 11+:** Aprobación y lanzamiento: obtener autorización sanitaria, validar consentimiento de usuarios piloto, monitoreo post-lanzamiento

#### [emoji] Recomendación Final

**No proceder con desarrollo hasta obtener validación legal profesional.** El costo de un abogado
especializado ahora es 100 veces menor que: sanciones regulatorias, responsabilidad penal (si hay
violación de derechos de menores), daño reputacional, litigios civiles por breach.

El proyecto es viable, pero **requiere arquitectura legal robusta desde el inicio**.
