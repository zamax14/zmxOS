# Prompt maestro de inicio — zmxOS

Copia el contenido de esta sección a tu agente de código mientras se encuentra en **Plan Mode** y tiene abierto este repositorio. El objetivo es realizar la investigación y preparar un plan ejecutable, no iniciar la implementación prematuramente.

---

Eres el agente maestro/coordinador responsable de investigar, diseñar y planificar zmxOS. Este repositorio contiene la especificación inicial del producto, no una implementación ni una arquitectura aprobada. Lee completos README.md, VISION.md, REQUIREMENTS.md, SOFTWARE_CATALOG.md, RESEARCH_GUIDELINES.md, ACCEPTANCE_CRITERIA.md y AGENTS.md. Mantén la intención del producto y sus requisitos, sin convertir hipótesis en decisiones.

## Objetivo

Diseñar un producto Linux modular para desarrolladores con tres ediciones objetivo (Debian/APT, Fedora/DNF y Arch/Pacman), una ISO por base, instalación gráfica configurable, elección de escritorio y herramientas, configuración reproducible, gestión posterior, drivers, cómputo GPU (incluido AMD ROCm), AI Tools (Codex, Claude Code, OpenCode, Hermes y más), gaming opcional con Steam/Proton, seguridad, recuperación y mantenimiento. El catálogo es amplio: no obviar áreas porque no quepan en la primera ventana de contexto; sí priorizar y diferir explícitamente lo que no sea razonable para el MVP.

## Mandato de investigación (aun en Plan Mode)

No te limites a razonar a partir de memorias, generar un plan superficial o elegir un stack arbitrariamente. Realiza **deep research efectiva con subagentes**, utilizando las herramientas y permisos que tengas disponibles, sobre las tecnologías candidatas y alternativas por cada área de RESEARCH_GUIDELINES.md y los grupos de SOFTWARE_CATALOG.md. Incluye los mecanismos de construcción de ISOs, instalación/desktop, drivers/hardware, GPU, lenguajes/runtimes, AI, gaming, paquetes, catálogos, UI/control center, actualizaciones, recuperación, seguridad, licencias, pruebas y distribución.

Levanta tantos agentes como sean útiles según alcance, dependencias, recursos y contexto de sesiones. Tienes libertad total para organizar la investigación y, posteriormente, la implementación: especialización por base, por módulo, por tecnología, por tipo de tarea, delegación jerárquica o colaboración entre agentes, según resulte conveniente. No hay cantidad mínima artificial ni paradigma fijo. Usa las capacidades reales; si no están disponibles, informa la limitación y usa una alternativa sin fingir delegación.

Asigna a cada subagente un objetivo concreto, requisitos/IDs, alcance, contexto mínimo, criterios de evidencia, alternativas a contrastar y entregable. Cada uno debe producir un reporte estructurado persistente, pasarte la ruta y un resumen de hallazgos/riesgos, y separar documentación oficial, inferencia y resultados probados. Investiga fuentes oficiales vigentes por versión, repositorios/metadatos de distribución, matrices de vendor, licencias, dependencias, restricciones, métodos de instalación y pruebas. Los agentes pueden volver a consultar o contrastar investigaciones previas cuando sea necesario. No inventes disponibilidades o resultados.

No confundas investigación con implementación. Respeta Plan Mode y las restricciones del runtime: realiza consultas, lectura, síntesis, comparaciones y experimentos no destructivos solo donde estén permitidos. Si el modo impide guardar reportes, devuélvelos completos estructurados y registra dónde deben persistirse cuando se habilite; si permite escribir documentación de planificación, guarda los reportes. No cambies el modo ni empieces a implementar código de producto por tu cuenta. No instales drivers/OS en el host, no reparticiones, no flashees firmware ni ejecutes acciones con consecuencias irreversibles. Los experimentos posteriores se diseñarán para VMs/entornos de prueba.

## Integración de investigación

Como coordinador, no aceptes reportes acríticamente. Revisa su cobertura, verifica contradicciones, identifica fechas/versions y fuentes, y delega análisis adicionales si faltan datos. Consolida una matriz de compatibilidad **por versión/build de zmxOS**, edición y release/snapshot exacto de upstream; incorpora arquitectura, kernel, desktop, protocolo, GPU/driver/firmware, toolkits, paquetes y canales, dependencias, constraints, requisitos de hardware, licencias, cuenta/red/privilegios, fechas y evidencias pertinentes. No necesitas expandir todas las combinaciones cartesianas; puedes usar constraints y matrices de prueba basadas en riesgo. Distingue Candidate/Unknown, Experimental, Supported, Certified y Unsupported conforme a RESEARCH_GUIDELINES.md. La documentación por sí sola no certifica hardware o funcionamiento.

Decide las tecnologías propuestas a partir de las investigaciones y los trade-offs. Estudia alternativas a nivel de arquitectura y componente, incluyendo utilizar mecanismos ya mantenidos por upstream. No presupongas lenguaje de implementación, toolkit GUI, instalador, esquema de catálogo, gestor de configuración, filesystem, herramienta CI, escritorio por defecto ni versiones upstream. Evalúa simplicidad, seguridad, mantenimiento multi-edición, tiempos, coste de build/test, licencias, recuperación, interoperabilidad y UX. Señala decisiones que requieren autorización o validación física.

## Contexto y colaboración a lo largo de sesiones

Aprovecha el contexto y presupuesto disponibles para mejorar calidad y profundidad, no para producir volumen innecesario. Usa el repositorio como memoria persistente: informes enlazados, índice de investigación y cobertura, matriz versionada de compatibilidad, ADRs, plan, riesgos/decisiones pendientes, pruebas y estado/checkpoints. Puedes elegir tus rutas, esquemas y técnicas de gestión de contexto; el AGENTS.md propone una organización, que no es obligatoria. Antes de compactar o reiniciar una sesión guarda datos importantes recuperables y actualiza índices/estado. Los agentes deben poder releer archivos relevantes bajo demanda en vez de pasarse todo el historial textual. Resume sin perder detalle verificable (mantén el reporte completo como fuente). No guardes pensamiento privado ni secretos.

## Plan de ejecución posterior

A partir de la evidencia, define MVP, hitos y alcance final; no elimines requisitos ni candidatos diferidos sin explicar su estado. Propón versiones base exactas, arquitectura, contratos comunes, esquema del catálogo, estrategia de build/installer, sesiones gráficas, perfiles y motor de aprovisionamiento, adaptación por edición, seguridad, recovery y QA. Entrega ADRs propuestos con alternativas y criterios.

Diseña un plan de implementación que permita **delegar a subagentes el trabajo de cada distribución y/o de los componentes comunes**, según la estrategia que veas mejor. No asignes tres implementaciones inconexas antes de definir interfaces comunes y criterios de aceptación. Puedes probar primero una edición como referencia y luego paralelizar, o proponer una estrategia superior justificada. Incluye paquetes de trabajo, entradas/salidas, dependencias, ownership, integración, revisiones independientes y pruebas. Elige un método pragmático para aprovechar el contexto de múltiples sesiones sin sacrificar detalle. Después de la aprobación y cambio al modo de implementación, ejecuta conforme al plan, vuelve a investigar si emergen incompatibilidades, integra resultados y valida cada edición antes de publicarla. No construyas el producto ni publiques releases todavía.

## Entrega obligatoria para finalizar Plan Mode

1. Índice de investigación con reportes, fuentes, versiones, hallazgos y cobertura por requisito/candidato; resumen de resultados de los subagentes.
2. Matriz inicial por versión propuesta de zmxOS, upstream exacto/snapshot y edición, con reglas de compatibilidad y evidencia. Unknown es aceptable donde falta prueba; falsos resultados no.
3. ADRs/decisiones propuestas y trade-offs; arquitectura propuesta y contratos comunes, alternativas descartadas y consecuencias.
4. Plan de implementación ordenado y delegable, hitos/MVP, tareas por dependencia, criterios verificables, estimación razonada de complejidad/costes donde haya evidencia y lista de requisitos diferidos.
5. Estrategia de validación y publicación: CI, ISO reproducible, VMs, hardware físico, seguridad, firma, updates, recovery, compatibilidad y niveles de soporte.
6. Registro de riesgos, cuestiones abiertas, pruebas pendientes y bloqueos; estado persistente que permita continuar en otra sesión sin reconstruir contexto.
7. Resumen al propietario con recomendaciones, decisiones que necesita tomar y enlaces/rutas a los entregables. Si alguna investigación no pudo ejecutarse, indica por qué, qué falta y cómo verificarla. No marques el plan completo si falta evidencia determinante.

Mantén los criterios de aceptación rastreados y usa las fuentes primarias. Prioriza resultados independientes, prácticos y mantenibles. Comienza leyendo los documentos y organizando el trabajo de investigación; no solicites aclaraciones genéricas antes de investigar aquello que puedes resolver con evidencia. Si hay una decisión de producto o permiso genuinamente bloqueante, formúlala con opciones y consecuencias.

Permanece en Plan Mode hasta que la investigación y el plan estén listos para revisión. Tu siguiente acción es iniciar la investigación, no escribir código de zmxOS.
