---
title: GitHub
area: connections
summary: Consulta solicitudes de revisión, menciones, asignaciones y respuestas. Solo crea incidencias cuando lo confirmas.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: c8e25b1286741b48
---
## Qué lee

Tus notificaciones de GitHub: solicitudes de revisión, menciones, asignaciones y respuestas. Nunca las marca como leídas.

## Comprobaciones fallidas

Las comprobaciones fallidas (GitHub Actions) solo se reciben si tienes una [rutina](routines.md) que se ejecuta cuando fallan, como «Cuando falle una comprobación en main en GitHub, dime qué ha fallado y por qué». Solo llegan a esa rutina: nunca se convierten en tareas por sí solas.

- Dónde busca: en la rama predeterminada de los repositorios a los que se ha enviado código en las últimas dos semanas, hasta un máximo de 20. Indica el nombre de un repositorio o una rama en la rutina para buscar ahí. Ve lo mismo que te muestra tu cuenta de GitHub, sin acceso adicional.
- Qué cuenta: un mensaje por cada commit, aunque fallen varias comprobaciones. Si una comprobación falla y se vuelve a ejecutar, no se recibe nada más. Las comprobaciones de las solicitudes de incorporación de cambios no cuentan.
- Cuándo: busca cada 10 minutos y lee el final del registro de la comprobación fallida para explicar por qué ha fallado. Si pausas o detienes la rutina, deja de buscar.

## Qué puede hacer

Leer no cambia nada en GitHub. Cuando una tarea termina con un paso de GitHub, como crear una incidencia, la tarea te lo indica y el paso solo se ejecuta cuando pulsas **Confirmar** o cuando lo has pedido exactamente así en su chat. Las capturas de pantalla se añaden a través del navegador de tu Machine. Si GitHub no está conectado, la tarea indica que usará el navegador y muestra **Conectar GitHub**.

## Conectarlo

En una Machine alojada:

1. Abre **Conexiones**, luego **Código** y elige GitHub.
2. Elige **Trabajo** o **Personal** y pulsa **Iniciar sesión con GitHub**.
3. Pulsa **Abrir GitHub ↗**, introduce el código que aparece y autoriza el acceso. Se conecta automáticamente.

La página de configuración en app.themachine.computer/setup tiene la misma opción para iniciar sesión en **Más fuentes**.

En tu propio ordenador:

1. Abre **Conexiones**, luego **Código** y elige GitHub.
2. Elige **Trabajo** con su empresa o **Personal**, y pulsa **Conectar**.
3. Si se te pide, pulsa **Abrir GitHub ↗**, introduce el código y autoriza el acceso. Se conecta automáticamente.

O ejecuta `assistant connect github` y confirma el inicio de sesión en GitHub.

## Quitar la conexión

- Abre **Conexiones**, luego GitHub, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya recibido se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a GitHub en la página de configuración.

## Desinstalarlo en GitHub

En GitHub, abre Ajustes, Aplicaciones, Aplicaciones OAuth autorizadas y revoca GitHub CLI. En tu propio ordenador, `gh auth logout` también cerrará la sesión.
