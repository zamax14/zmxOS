# Criterios de aceptación

Los criterios se aplican al alcance aprobado de cada release y edición. Una capacidad diferida no es un fallo de un MVP solo si está explícitamente fuera de alcance, rastreada y no se anuncia como soportada. P0 bloquea publicar cualquier edición que prometa la capacidad; P1/P2 se activan al incluir el módulo. Los criterios no sustituyen validación técnica por hardware.

## Gate A. Investigación y plan (antes de implementar)

| ID | Criterio | Evidencia |
|---|---|---|
| AC-A01 | Reportes de agentes cubren las áreas de RESEARCH_GUIDELINES.md, catálogo y requisitos; fuentes/versiones/fechas reales, límites, alternativas. | Índice de reportes y matriz de cobertura. |
| AC-A02 | Versiones upstream exactas o candidatos justificados; matriz consolidada zmxOS por edición con estados Unknown/Experimental/Supported/Certified/Unsupported honestos. | Matriz versionada y refs/evidencias. |
| AC-A03 | ADRs propuestos para ISO, install, desktop, catálogo/aprovisionamiento, privilegios/seguridad, recuperación, releases/QA. Contratos comunes, dependencias y trade-offs. | ADRs y plan. |
| AC-A04 | Plan MVP e implementación posterior, prioridades, trabajo delegable, tests/criterios, riesgos, decisiones pendientes y estrategia de contexto. Toda exclusión explícita. | Plan revisable, backlog, mapping Rxx ↔ ACxx. |
| AC-A05 | En Plan Mode no se ha implementado producto ni publicado artefactos como si fueran releases; experimentos realizados solo si permitidos y resultados no inventados. | Estado de repositorio y reporte de experimentos. |

## Gate B. Build y boot (R01, R02, R13, R14)

| ID | Criterio | Verificación |
|---|---|---|
| AC-B01 | Cada edición anunciada genera una ISO desde inputs versionados, sin estado secreto/dependencia implícita del builder. | Pipeline desde entorno limpio, commit, manifest, logs, hash y build ID. |
| AC-B02 | ISO arranca Live e instalador en configuraciones de arranque y arquitecturas declaradas. Fallback gráfico/rescate accesible. | VM UEFI; BIOS/Secure Boot solo si ofrecidos, prueba documentada. |
| AC-B03 | ISO/release declara edición y upstream exacto, versiones, requisitos mínimos medidos, canal, fecha, EOL y limitaciones. | Manifest y release notes. |
| AC-B04 | Hash/firma de release verificable; manifest/SBOM y proceso de reproducción documentado. No distribuir binarios sin permiso. | Verificación de firma, reporte de licencias y provenance. |
| AC-B05 | Fallo de build o test bloquea una release certificada; outputs experimentales están marcados. Coste/retención publicado razonable. | CI y política de release. |

## Gate C. Instalador, hardware y recuperación inicial (R02, R05, R11)

| ID | Criterio | Verificación |
|---|---|---|
| AC-C01 | Fresh install funciona en disco virtual vacío desde Live hasta reinicio, login y escritorio utilizable, sin configurar manualmente paquetes obligatorios. | Prueba E2E en cada edición candidata. |
| AC-C02 | Identifica discos y particiones; vista previa/confirmación antes de operaciones destructivas. Dual boot/manual/cifrado solo si probados; protege discos no seleccionados. | VMs con disco secundario y datos señuelo, cifrado y dual boot según alcance, inspección. |
| AC-C03 | Locale, teclado, hora, usuario y red quedan configurados; password/key handling seguro. Navegación de teclado y mensajes útiles. | Casos es/en, revisión UX y logs. |
| AC-C04 | Sin red: Live/rescate disponible; firmware crítico incluido donde permitido. Si se anuncia offline base, instala sin conexión; opcionales online se pueden aplazar. | Red desconectada y recuperación/reintento. |
| AC-C05 | Detecta CPU/GPU/PCI/USB/red/audio/almacenamiento/Secure Boot, informa hardware no identificado y no propone driver incompatible como certificado. | Inventarios VM y dispositivos físicos representativos. |
| AC-C06 | Muestra plan de selección, compatibilidad, origen, estimación de espacio/licencia/reinicio; opciones incompatibles se bloquean o se marcan experimental. | Flujos UI y resolver tests. |
| AC-C07 | Interrupción/fallo de descarga, dependencia, disco lleno o cancelación no produce un éxito falso; procedimiento de reintento/rescate documentado. | Inyección de fallos y logs. |

## Gate D. Catálogo, perfiles y provisioning (R04, R07, R09, R10)

| ID | Criterio | Verificación |
|---|---|---|
| AC-D01 | Catálogo único, schema versionado, IDs estables, overrides por edición/release/arch, evidence IDs, dependencia/conflicto, scope, fuentes y licencia. | Validación automatizada, catálogo de fixtures, matriz generada. |
| AC-D02 | Resolver produce plan/diff explicable y determinista para misma entrada/inputs; detecta ciclo/conflicto/missing variant y evita acciones si no resoluble. | Tests unitarios y escenarios negativos. |
| AC-D03 | Aplicar una selección mínima y repetirla sin reinstalaciones/cambios innecesarios; distinguir preexistente, instalado y modificado manualmente. | E2E, estado antes/después. |
| AC-D04 | Instalar, detectar, verificar, actualizar, desinstalar y reintentar al menos una herramienta por método soportado y por edición; no borrar datos/dependencias compartidos sin aprobación. | Tests de adaptadores y logs. |
| AC-D05 | Perfil exportable/importable sin secretos, schema migration, diff de edition/hardware y alternativas explícitas; perfil malformado/referencias ilícitas no ejecutan código. | Export/import en VM nueva, fixtures hostiles, escaneo de secretos. |
| AC-D06 | Múltiples versiones de runtimes soportados por proyecto, PATH/shell coherentes; pruebas simples de ejecución/compilación. | Python/uv, Node/Bun y Rust/Go u otros según catálogo elegido. |
| AC-D07 | Instalador y Control Center/CLI, cuando estén en alcance, comparten datos y motor lógico; al modificar módulos fuera de instalación se informa y valida cambio. | Comparación de planes, tests de gestión posterior. |
| AC-D08 | Los gestores nativos siguen funcionando, no existe mezcla de roots ni override global no justificado. App Flatpak y entorno de usuario pueden coexistir cuando se ofrecen. | Native package install/update y pruebas de cohabitación. |

## Gate E. Escritorio y personalización (R03)

- **AC-E01:** cada sesión anunciada arranca/loguea y permite aplicaciones, terminal, red, audio, file manager, lock, notificaciones, clipboard y logout; funciones faltantes visibles. Probar Wayland/X11/XWayland según declarado.
- **AC-E02:** personalización de tema, fuentes (distribuibles), panel, defaults, atajos y tiling/flotante según capacidad, con restablecer y sin destruir preferencias de usuario. Escalado, pantalla múltiple, accesibilidad y compartir pantalla se prueban cuando se soporte.
- **AC-E03:** si se ofrecen varias sesiones simultáneas, alternar desde login y verificar portals, polkit, keyring/secret service y ajustes sin sesiones incompatibles. Si no es viable, bloquear selección múltiple y explicar.
- **AC-E04:** procedimiento probado para recuperación de un escritorio defectuoso y driver incompatible; estética original, reutilización de assets con licencia.
- Evidencia: screenshots propias, pruebas E2E, logs, matriz por edición/versión/GPU; distinguir rendering software y aceleración.

## Gate F. Hardware real, GPU e IA (R05, R06)

- **AC-F01:** drivers/firmware resueltos por IDs y base exacta. Para GPU, Wi-Fi, Bluetooth, audio, suspensión, docks y monitores, documentar al menos equipos representativos probados y lo que queda sin probar. No certificar hardware con una VM que no lo reproduce.
- **AC-F02:** instalación/actualización de un driver candidato según branch compatible, reinicio y verificación real; probar Secure Boot/firma si se declara. No desactivar controles upstream automáticamente.
- **AC-F03:** CUDA para GPU NVIDIA soportada, **ROCm para AMD soportada**, Intel/otros si ofrecidos: toolkit instalado, versión/driver compatible, prueba mínima real de kernel/cálculo, fallback CPU visible. Si no hay GPU física, marcar Experimental/Unknown y planificar prueba; no falsear outputs.
- **AC-F04:** Codex, Claude Code, OpenCode, Hermes (identidad exacta confirmada) según compatibilidad: instalar desde fuente confiable, CLI inicia/versión correcta, auth mediante usuario y pasos documentados. No tokens en repositorio, ISO, perfil ni logs. Registrar candidato no disponible y explicar alternativa.
- **AC-F05:** inferencia local opcional: test CPU/GPU de modelo que permita uso/redistribución pertinente, tamaño/licencia y memoria explícitos; no descargar pesos sin elección.
- **AC-F06:** Gaming y GPU Computing son módulos independientes: Steam no fuerza CUDA/ROCm, y AI Tools no requiere gaming.

## Gate G. Gaming e infraestructura/productividad (R07, R08)

- **AC-G01:** Steam se instala por canal permitido, inicia y muestra opciones de Proton oficial; dependencias Vulkan/32-bit declaradas y comprobadas si aplican. Test legítimo cuando haya condiciones; no afirmar que cualquier juego/anti-cheat funciona ni requerir cuenta de test privada.
- **AC-G02:** Proton-GE, Wine, Lutris, Heroic, GameMode, MangoHud/Gamescope y demás se ofrecen solamente en combinaciones verificadas o experimental explícito. No juegos, DRM bypass o binarios de origen incierto.
- **AC-G03:** Docker o Podman según elección inicia un contenedor de prueba, rootless y/o privilegios explicados; Compose/CLI si anunciados. No abrir sockets, puertos o VPN/túneles sin permiso.
- **AC-G04:** DB clients y servidor opcional pueden instalar/probar con datos ficticios y local bind; credenciales, persistencia y desinstalación documentadas. VM/KVM prueba real si disponible.
- **AC-G05:** navegadores, apps de productividad, media y accesorios anunciados instalan, inician y se integran con default cuando corresponda; licencias y fuentes registradas.

## Gate H. Updates, rollback, seguridad y UX (R11–R14)

- **AC-H01:** actualizar desde una versión soportada, reiniciar y conservar usuario/perfil/apps/datos; comprobar driver/kernel/desktop después. Arch sin partial upgrade. Proceso EOL/migración y restricciones documentadas.
- **AC-H02:** restaurar tras update defectuoso o fallo inducido, usando snapshots/kernel anterior/Live según capacidad; probar backup y recuperación de datos por separado. No prometer rollback donde no se implementa.
- **AC-H03:** firma y repositorio verificados, no desactivar TLS/GPG/SELinux/AppArmor/Secure Boot silenciosamente, detectar artefacto inválido; revisión de privilege boundaries, entradas no confiables y scripts/recetas.
- **AC-H04:** ISO, perfiles, catálogos, logs y repositorio quedan libres de credenciales, datos personales y llaves privadas. Test de secretos/entradas hostiles y redacción. Telemetría off sin opt-in.
- **AC-H05:** servicios de red, cuentas, licencias propietarias, cambios privilegiados y disco requieren elección apropiada; logs auditables y error útil. UI moderna y original, accesible, localizable, no exige registro.
- **AC-H06:** medir tamaño, tiempo de arranque/instalación, memoria/CPU idle, espacio, descarga y fiabilidad en hardware de referencia; establecer umbrales antes de declarar éxito; documentar resultados, no supuestos.
- **AC-H07:** docs actualizadas y release con estado de soporte, pasos de verificación de ISO, instalación, resolución, limitaciones, reporte de bugs, recuperación y actualizaciones. CI no publica stable si falla un gate.

## Cobertura y clasificación de pruebas

Combinar tests unitarios del catálogo/resolución, integración con adaptadores, VMs por base, desktop principal y alternativos seleccionados mediante riesgo/pairwise, pruebas VM offline/online/disco(s)/cifrado/upgrade/fallos y pruebas físicas representativas. Definir baseline de hardware, fecha, versión, commit, comandos, salida y artefactos por test; sanitizar datos. Tratar GPU híbrida, firmware, suspensión, Secure Boot, Wayland y drivers como combinaciones de mayor riesgo. El coordinador puede usar una estrategia equivalente justificada.

**Definition of Done de una capacidad:** requisito y prueba rastreados; código/config revisado; método de build, instalación, desinstalación, actualización, seguridad y recuperación apropiados; resultado reproducible; documentación y catálogo/matriz sincronizados; limitaciones explícitas. Sin evidencia suficiente, no usar Certified.
