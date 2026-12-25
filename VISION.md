# Visión de zmxOS

**Estado:** especificación de producto inicial, sin implementación aprobada.

## Problema

Preparar un equipo Linux de desarrollo requiere repetir instalaciones, ajustar el escritorio, instalar runtimes y gestores de versiones, resolver drivers y aceleración GPU, configurar herramientas, y mantener esa combinación funcionando después de actualizaciones. La elección de distribución, desktop y stack suele venir acoplada a preferencias de terceros. Replicar el entorno en otro equipo resulta costoso.

## Propuesta

zmxOS permitirá construir y mantener un entorno Linux personal de forma modular, guiada, transparente y reproducible. El usuario elige una distribución base, un entorno gráfico compatible, herramientas y perfiles. La instalación y un centro de configuración posterior comparten el mismo catálogo y modelo de estado deseado.

No es un escritorio impuesto ni una imagen que contenga todo el software posible. Es una experiencia coherente que organiza componentes existentes y permite seleccionar los que el usuario necesita.

## Ediciones

| Edición | Base | Gestor nativo | Principio |
|---|---|---|---|
| Debian | Debian | APT | Priorizar disponibilidad y estabilidad del release seleccionado. |
| Fedora | Fedora | DNF | Seguir el ciclo y las convenciones de Fedora. |
| Arch | Arch Linux | Pacman | Respetar rolling release y las prácticas upstream. |

El objetivo es publicar tres ISOs, una por base (no una ISO por combinación de escritorio/stack). Los releases exactos, arquitecturas, ventanas de soporte, orden de lanzamiento y método de generación se decidirán con evidencia. Una versión zmxOS identificará la base exacta usada por cada edición; Arch requiere además identificar snapshot/fecha y resolver cómo sostener actualizaciones.

Flatpak y otros mecanismos de distribución de aplicaciones podrán coexistir cuando estén soportados: no se intenta hacer que APT, DNF y Pacman administren la misma raíz del sistema.

## Usuarios y escenarios

- Desarrollador que reinstala o cambia de computadora y desea recuperar su entorno en minutos, sujeto a descarga, hardware y autenticación.
- Profesional de backend, datos, IA, infraestructura, frontend, embedded o desarrollo general que elige exclusivamente sus componentes.
- Usuario que quiere elegir entre un escritorio convencional y una sesión tiling/keyboard-first sin perder consistencia.
- Desarrollador que usa GPU para inferencia, entrenamiento o gaming y necesita drivers, runtimes y validación explícita.
- Usuario avanzado que prefiere modificar el sistema directamente sin que zmxOS sobrescriba sus cambios.

## Principios de producto

1. Libertad de elección con límites de soporte honestos.
2. Una sola experiencia y fuente de verdad para tres bases; no tres proyectos inconexos.
3. Componer sobre upstream; mantener el mínimo de código propio que aporte valor. No parchear o bifurcar componentes por reflejo.
4. Seguridad, recuperación, privacidad, accesibilidad y portabilidad desde el diseño.
5. Base mínima utilizable; módulos adicionales opt-in. Ninguna herramienta de IA, gaming, licencia propietaria o servicio de pago se instala sin selección informada.
6. Instalación y gestión posterior comparten perfiles, catálogo y operación idempotente; respetar modificaciones externas.
7. Mostrar diferencias de base, fuentes, licencias, tamaños, dependencias y conflictos antes de ejecutar. El usuario conserva control.
8. Escritorio visualmente propio, moderno y flexible sin copiar diseños propietarios ni depender de una estética única. La identidad visual definitiva está abierta.
9. No prometer universalidad: una combinación ausente o no probada no es certificada.
10. Pragmatismo: primero probar el contrato común end-to-end en una edición, o una estrategia equivalente justificada; escalar sin triplicar lógica ni costo.

## Resultados deseados

- Menos tiempo y pasos manuales necesarios para obtener un entorno funcional frente a una instalación normal.
- Repetibilidad: instalar, exportar un perfil sin secretos e importarlo en otra máquina con resultados explicables.
- Instalación robusta, diagnóstico comprensible, recuperación probada y cambios reversibles cuando el sistema lo permita.
- Distribuciones base actualizables con las herramientas nativas, sin bloquear su gestión ordinaria.
- Compatibilidad trazable y clara para cada versión/edición, y posibilidad de añadir herramientas sin reescribir toda la aplicación.

Medir tiempo hasta escritorio y hasta primer proyecto funcional, errores por fase, éxito de reintento, éxito de importación, recuperación y coste de mantenimiento. Establecer umbrales y equipos de referencia durante investigación, no inventarlos ahora.

## No objetivos iniciales

- Crear un kernel, drivers, gestor de paquetes, entorno de escritorio o ecosistema de repositorios propio sin necesidad demostrada.
- Mezclar gestores nativos de bases distintas en el sistema raíz.
- Garantizar todo hardware, toda versión, todos los desktops o todas las aplicaciones.
- Incluir credenciales, cuentas, suscripciones, modelos enormes, repositorios privados o binarios que no se puedan redistribuir.
- Ejecutar automatizaciones de IA con permisos ilimitados o esconder efectos de una instalación.
- Hacer un fork visual o funcional idéntico de otra distro; aprender de proyectos similares sin copiar su branding.

## Decisiones abiertas

Versiones upstream y arquitectura inicial (x86_64 es una hipótesis razonable; ARM64 a evaluar), escritorio de rescate, instalación online/offline, niveles de soporte, modelo de actualización, formatos de perfil y catálogo, stack de UI y aprovisionamiento, licencias, identidad, requisitos mínimos y alcance MVP. Estas decisiones requieren investigación comparativa y ADRs.
