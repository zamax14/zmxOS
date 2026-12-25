# AGENTS.md — colaboración en zmxOS

Estas instrucciones aplican a los agentes que trabajen en este repositorio. zmxOS está inicialmente en fase de especificación e investigación. Leer **README.md**, **VISION.md**, **REQUIREMENTS.md**, **SOFTWARE_CATALOG.md**, **RESEARCH_GUIDELINES.md**, **ACCEPTANCE_CRITERIA.md** y el encargo vigente antes de decidir.

## Principios

- El objetivo es un único producto de Linux para desarrollo con tres ediciones (Debian, Fedora, Arch), selección de desktop y software, perfiles portables, seguridad, recuperación y mantenimiento. Las decisiones no verificadas son candidatas, no contratos técnicos.
- No introducir stack, framework, arquitectura, orquestador, número de agentes ni metodología de implementación por preferencia. Contrastar alternativas, mantener simplicidad y respetar decisiones del propietario. No inventar soporte, resultados de tests o fuentes.
- Cumplir modo de trabajo y permisos reales del entorno. En Plan Mode investigar, analizar y diseñar; no crear código de producto, ejecutar instalación destructiva ni publicar releases. Los reportes de investigación son entregables de planificación, donde el modo permita escribirlos. Si solo se puede leer, devolver plan y reportes estructurados y guardar cuando sea posible.
- No cambiar alcance o comprometer publicación, licencias, servicios de pago, infraestructura, secretos o permisos sin autorización. No simular éxito. Revisar los cambios existentes para no sobrescribir trabajo ajeno.

## Coordinación y subagentes

Designar o asumir un coordinador responsable de objetivos, dependencias, contratos y calidad de integración. Usar capacidades reales de subagentes para investigar en paralelo las áreas de RESEARCH_GUIDELINES.md. Si una herramienta no soporta subagentes, declarar esa limitación y ejecutar un plan alternativo trazable; no fingir delegación.

El coordinador es libre de organizar agentes por edición, tecnología, componente, investigación, implementación, revisión o QA; puede usar delegación jerárquica, grupos pequeños, agentes de larga duración o tareas temporales y lanzar tantos como sea útil dentro del entorno. No es necesario tener un agente por cada paquete ni obligar a un patrón fijo. Descomponer según dependencias y contexto, evitar trabajo duplicado, reutilizar investigación y reequilibrar cuando aparezcan bloqueos.

Para cada tarea delegada:
1. Dar objetivo, requisitos/IDs, entradas y contexto mínimo suficiente, límites, fuentes esperadas, outputs y criterio de aceptación.
2. Acordar ownership de archivos/contratos o rama/worktree para evitar colisiones. No asumir que todos ven exactamente el mismo estado. Los investigadores no modifican código de producto.
3. Exigir reporte persistente con ruta, referencias, decisiones y pruebas/incógnitas; resumen corto al coordinador y tareas dependientes. No retener hallazgos importantes solamente en memoria de sesión.
4. Confirmar recepción, revisión y resolución de contradicciones. Mantener trazabilidad de qué decisiones se tomaron y por qué.
5. Tras autorizar implementación, cada agente valida su parte; alguien distinto o el coordinador revisa interfaces, integración y riesgos. Si falla un contrato, resolverlo antes de triplicar variantes.

Disponer una fase inicial de investigación y aprobación de plan. Definir contratos comunes y pruebas de referencia antes de asignar implementaciones independientes por Debian/Fedora/Arch. La estrategia final puede diferir si es mejor, pero deberá preservar una experiencia y fuente de verdad común.

## Contexto persistente

Propuesta de rutas (adaptar y registrar el esquema elegido):
- `research/index.md`: inventario de investigaciones, responsible, estado, fecha, enlace, coverage y pendientes.
- `research/<area>/<id>.md`: informe por tema con fuentes, versiones y evidencia.
- `compatibility/`: matrices por release/edición, reglas/constraints, resultados, IDs de pruebas y fecha. Versionar los formatos elegidos.
- `docs/adr/`: decisiones arquitectónicas propuestas/aprobadas/rechazadas, motivos, trade-offs y consecuencias.
- `planning/PLAN.md`: alcance MVP, arquitectura candidata, hitos/dependencias, tareas, riesgos, validaciones.
- `planning/STATE.md`: estado verificable de la sesión/proyecto, decisiones, siguiente acción, ramas/commits, fallos y reportes pendientes.
- `planning/OPEN_QUESTIONS.md`: decisiones no resueltas; quién debe resolverlas, prioridad y bloqueo.
- `tests/evidence/` o repositorio de artefactos: resultados de tests sanitizados, manifest, referencia de commit/build, evidencia física/virtual y limitaciones.

Las rutas son sugerencias de organización, no imposiciones de arquitectura. Elegir formatos simples y fáciles de consultar. Actualizar índices y estado después de cambios relevantes, antes de un handoff o de compactar/cerrar una sesión. Referenciar rutas y IDs en lugar de copiar análisis enormes al contexto de cada agente; releer documentos vigentes al retomar. Mantener el historial en Git cuando esté autorizado. No guardar conversaciones completas, reasoning privado, tokens, datos de cuentas, credenciales, rutas privadas ni grandes binarios en el repositorio público.

## Decisiones, calidad y Git

- Preferir versiones/referencias concretas, fuentes primarias, pruebas y resultados reproducibles. Cualquier claim significativo tiene fuente o test; las incertidumbres se etiquetan. Distinguir documentación, prueba VM y hardware real.
- Antes de implementar consultar ADRs y contratos; cambios incompatibles requieren justificar/migrar y coordinar. No elevar una decisión propuesta a aprobada sin el gate correspondiente.
- Evitar sobreingeniería: reutilizar instaladores, repos y desktop upstream si cumplen; solo construir componentes diferenciales. No añadir servicios, dependencias o IA que no aporten valor real.
- Código pequeño, mantenible, validación de entrada, menor privilegio y tests apropiados. Operaciones destructivas requieren consentimiento; no probar sobre dispositivos físicos del usuario ni sistemas de producción.
- No sobrescribir trabajo ajeno. Usar ramas/worktrees/commits coherentes, revisiones y cambios acotados cuando proceda; no rebase destructivo ni force-push sin autorización. La estrategia concreta de Git se acuerda según entorno.
- No introducir secretos ni aceptar licencias de terceros automáticamente. No inventar credenciales, usar software pirata, sustituir fuentes oficiales por downloads no verificables, ni deshabilitar mecanismos de seguridad para que algo funcione.
- No commit de artefactos enormes/ISO al historial normal; evaluar GitHub Releases u otra distribución de artefactos con límites y coste. No publicar un release si los gates fallan.

## Finalizar una sesión

Registrar qué se logró, qué no, instrucciones para reproducirlo, rutas de artefactos y resultados, cambios/commits, riesgos y siguiente paso prioritario. Los entregables deben ser revisables por un agente que no estuvo en la sesión. Si se agota contexto, escribir un checkpoint y reanudar con el índice y los reportes relevantes; no reducir la calidad de investigación solo para terminar en una ventana de contexto.
