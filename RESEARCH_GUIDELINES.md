# Guía de investigación técnica y evidencia

## Mandato

Antes de decidir arquitectura o implementar, realizar deep research distribuida con subagentes sobre cada familia tecnológica relevante y cada edición objetivo. Un agente coordinador recibe resultados, verifica cobertura y contradicciones, y utiliza los reportes para comparar alternativas y producir la matriz de compatibilidad y el plan. La investigación cubre tecnologías elegidas y alternativas razonables; no se trata de confirmar una preferencia.

El coordinador decide cantidad, agrupación, modelo de colaboración, orden y granularidad según dependencias, contexto, presupuesto y capacidades reales. Puede paralelizar por base, módulo o tema, repetir investigaciones discrepantes, usar agentes especializados, dividir reportes y revisar resultados posteriormente. No imponer un paradigma de orquestación; sí exigir evidencia y trazabilidad.

## Preguntas que debe responder la investigación

| Área | Preguntas mínimas |
|---|---|
| Releases upstream | ¿Qué release exacto de Debian y Fedora, y qué snapshot/fecha de Arch? ¿Qué ciclo, EOL, repos, kernel, arquitecturas, glibc, init, firmware, versiones gráficas y restricciones tienen? ¿Cómo quedan identificadas en la versión zmxOS? |
| ISO/build | Mecanismos nativos (p. ej. live-build, Kickstart/Anaconda, archiso y alternativas) vs capas comunes; UEFI/Secure Boot, Live, initramfs, firmware, netinstall, offline, tamaño, reproducibilidad, licencias, CI/hosting de artefactos. |
| Instalador y recuperación | Comparar instaladores existentes/extensibilidad frente a desarrollo propio; particionado, cifrado, dual boot, sesión Live, importación de perfiles, hooks de provisioning, failure recovery, UX y accessibility. |
| Desktop | KDE, GNOME, COSMIC, Xfce, Hyprland, Sway, alternativas; versiones exactas, Wayland/X11/XWayland, login/session manager, portals, screen-sharing, keyring, audio, energy, lock, theming, tiling, GPU y dependencias. |
| Hardware | Kernel/firmware/microcode, AMD/Intel/NVIDIA, hybrid, Wi-Fi/Bluetooth, almacenamiento, Secure Boot, firma módulos, laptop, suspensión, docks, periféricos, hardware IDs y estrategia de detección/fallback. |
| GPU | CUDA, ROCm, Intel oneAPI/Level Zero, OpenCL, Vulkan, GPU IDs, toolkit/driver/kernel/OS matrices, container acceleration y pruebas. Separar soporte oficial, comunitario y experimental. |
| Catálogo y provisioning | Paquetes nativos, Flatpak, Snap, Nix, AppImage, AUR/Copr, SDK managers, direct vendor packages, containerized tools. Version constraints, repo trust, instalaciones idempotentes, dry-run, update/uninstall, scope, conflicts, licencia, lockfiles, mapeo lógico ↔ variantes concretas. |
| Lenguajes/editors y Dev | Todos los grupos SOFTWARE_CATALOG.md; investigar qué método y versión es razonable por edición, entorno de proyecto, PATH, cohabitación de managers, dependencias, test simple. |
| AI y MCP | Identidad oficial de Codex, Claude Code, OpenCode, Hermes (resolver ambigüedad), demás agentes y modelos/runtimes; auth, términos, permisos, fuente, dependencia, coste, GPU/CPU, licencias de pesos, prueba sin secretos. |
| Gaming | Steam y Proton oficiales por edición, Proton-GE, Wine, launchers, Vulkan, multilib, GPU, codecs, licencias, anti-cheat, vías de prueba sin credenciales y limitaciones. |
| DevOps/DB/virtualización | Containers rootless/permisos, SDK/cloud CLI, repos, servicios, virtualización, KVM, redes, puertos, multi-edición, consumo. |
| Control Center y perfiles | Candidatos GUI (toolkits, native integration), CLI, mecanismos de privilegios, estado deseado/detectado, operaciones seguras, catálogo común, UX, schema y migración de perfiles, evitar duplicar funcionalidades upstream. |
| Updates y seguridad | Modelo de updates, snapshot/rollback, backups, recuperación de boot, kernel/driver coherencia, CVE, firmas de release/repos/llaves, SBOM/provenance, SELinux/AppArmor, privacy, secretos, licencias/marcas. |
| QA y publicación | VMs/hardware, matrices, pairwise/risk-based, install/reboot/update/recovery, versiones, coste CI y almacenamiento, gates, docs, EOL. |
| Proyectos relacionados | Evaluar lecciones y componentes reutilizables de distribuciones/instaladores/provisioners (p. ej. Omarchy, NixOS, Bazzite, Universal Blue, Ubuntu Autoinstall); no clonar identidad ni asumir mejor solución por popularidad. |

La tabla es una cobertura mínima, no un calendario ni una lista fija de agentes. Completar por grupos y generar referencias cruzadas para todos los candidatos relevantes, incluyendo los no viables.

## Fuentes y método

1. Consultar fuentes primarias: documentación upstream por versión, release notes, repositorios oficiales y metadatos de paquetes, matrices de vendors, changelogs/issue trackers oficiales, licencias y políticas. Evitar afirmaciones basadas únicamente en tutoriales de terceros o respuestas de IA.
2. Registrar URL exacta, título, versión, fecha de consulta, qué afirma y qué NO demuestra. Distinguir fecha real de release y fecha de acceso. Un package list no demuestra que funcione en un hardware concreto.
3. Comparar alternativas contra criterios comunes: compatibilidad, seguridad, mantenibilidad, UX, performance, calidad del upstream, licencias, coste, portabilidad y facilidad de pruebas. No escoger por hype o stack preferido.
4. Si hay evidencia contradictoria, identificar la versión y el contexto de cada fuente; resolver o marcar incertidumbre. No inventar una disponibilidad ni un resultado. Si una fuente no se puede consultar en el entorno, registrarlo.
5. En Plan Mode, priorizar consultas/documentación, lectura y verificaciones no destructivas permitidas. No instalar drivers/sistemas en la máquina host, cambiar permisos, flashear, tocar particiones ni implementar producto. Los experimentos se ejecutan únicamente en entorno desechable y solo si las reglas del modo lo permiten; si no, quedan planificados. Nunca describir como ejecutada una prueba que no se hizo.
6. Evitar investigación repetida: registrar hallazgos con IDs, notas y referencias; reutilizar evidencia vigente, revalidar cuando cambie la versión. Preferir reportes escritos y síntesis breves en chat.

## Entregable de cada investigación

Formato recomendado (adaptable sin perder campos):
- Research ID, tema, agente/responsable, alcance, fecha, estado y versiones evaluadas.
- Requisitos Rxx y catálogo relacionados.
- Resumen ejecutivo: conclusión, recomendación, alternativas y condiciones.
- Tabla comparativa con criterios y fuentes.
- Tabla de compatibilidad por edición, versión upstream, arquitectura, kernel/driver/desktop si aplica; método de instalación, dependencia, conflicto, nivel/evidencia/limitaciones.
- Licencia, redistribución y confianza de fuentes; coste/cuenta/credenciales si aplica.
- Hallazgos, riesgos y mitigaciones; incógnitas, bloqueos, preguntas y próximos experimentos.
- Propuesta de tests y definición de éxito; resultados reales con comando/salida sanitizada/artefacto si permitidos.
- Referencias primarias enlazadas y fechadas.
- Mensaje al coordinador con ruta del reporte, resultados clave, decisiones bloqueadas y tareas dependientes.

## Matriz consolidada por versión de zmxOS

El coordinador entregará una matriz humana y una representación consumible por herramientas (formato a decidir) con, al menos:
- zmxOS release/build, edition, upstream distro/release o snapshot, fecha, arch, repos/channels, kernel, firmware/driver, desktop/compositor/protocolo, hardware profile/GPU IDs cuando aplique.
- capability/tool logical ID, versión exacta o rango justificado, package ID/canal, método y scope, dependencias/conflictos, requisitos de auth/licencia/red/privilegios.
- level, evidence_type, test_id, source IDs/URLs, last_checked/last_tested, notas, fallos, fallback y responsable. Una combinación no evaluada es Unknown, no Unsupported.
- Nivel por release, no una afirmación global para todas las versiones; almacenar diferencias de upstream y compatibilidad por combinación. No es necesario materializar un producto cartesiano gigante: usar reglas/constraints y suites de prueba rastreables.

| Estado de soporte | Criterio |
|---|---|
| Candidate / Unknown | Candidato o combinación no investigada/sin evidencia suficiente. No mostrar como verificada. |
| Certified | Combinación exacta cubierta por suite de instalación, funcionamiento, update/recovery aplicable y hardware real si el requisito depende de él; evidencia registrada y compromiso de soporte para el release. |
| Supported | Disponibilidad documentada más validación aplicable básica propia; limitaciones claras, evidencia registrada. No equiparar documentación sola a prueba. |
| Experimental | Disponibilidad plausible/documentada o prueba parcial, riesgo explícito, sin garantía. Debe requerir opt-in. |
| Unsupported | Incompatibilidad o decisión de no soportar sustentada, con motivo y posible alternativa. |

Ejemplo conceptual, no evidencia: `zmxOS=<pendiente>; base=Fedora <versión pendiente>; tool=rocm; gpu=<ID>; status=Unknown; sources=<pendiente>; test=<pendiente>`. No convertir marcadores en resultados.

## Consolidación y ADRs

El coordinador revisa reportes, detecta huecos y solicita aclaraciones/experimentos con agentes cuando convenga; decide versiones candidatas mediante criterios transparentes. Documentar ADRs con contexto, opciones, trade-offs, decisión propuesta, evidencia, consecuencias, reversibilidad y pendientes. Consolidar contratos comunes antes de dividir implementación en ediciones. Planificar backlogs e hitos con IDs Rxx/ACxx, dependencias, pruebas, riesgos, presupuestos y entregables.

**Gate de investigación:** cobertura trazable de cada área, matriz inicial honesta por edición/release, informes de riesgos, ADRs propuestos, plan de validación y preguntas realmente bloqueantes. No se exige certificar paquetes antes de implementar; sí explicar qué sabemos y cómo se verificará.
