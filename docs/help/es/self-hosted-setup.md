---
title: Usa The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Gratis, con tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
Usa The Machine en tu propio ordenador gratis. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla necesitas usar un terminal. Para conectar tus cuentas, no.

## Qué necesitas

- Una IA: tu plan de ChatGPT o Claude, o una clave de API.
- Python 3.12 o posterior y Node.js 24 (24.16 o posterior) o 26.1 o posterior, no la versión 25.
- Tailscale, para acceder a tu panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instálala

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

En Windows (beta), funciona dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app, y después ejecuta `./install.sh`.

¿Ya has iniciado sesión en Claude Code en ese ordenador con un plan de pago de Claude? El instalador te preguntará si tu Machine puede usarlo, así no tendrás que volver a iniciar sesión en un modelo. Si no, puedes elegir tu IA en el panel: consulta [Elige tu IA](choose-your-ai.md).

¿Ya usas OpenClaw en ese ordenador? Tu Machine funcionará con OpenClaw y usará el modelo y la sesión que tengas allí.

El instalador detecta tus cuentas, las conecta una a una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalar

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, verás **Usar tu propia app** justo debajo.
- Después, pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** si usas Outlook). El correo y el calendario se conectan a la vez.
- Si te saltaste la vista previa, tu Machine empezará a revisar todo en cuanto tu IA supere una prueba breve y llegue el primer correo. **Tareas** muestra el progreso y, después, lo que ha leído.
- Otras fuentes: **Conexiones** y, después, el tipo de fuente. Para usar tu propio cliente de Google o una app de Entra: `assistant connect` en un terminal.
- En el ordenador donde se ejecuta tu Machine, `assistant open` abre tu panel sin Tailscale. Si es la primera instalación, se abrirá al final del proceso. El navegador mantendrá la sesión iniciada durante 30 días desde la última vez que lo usaste. `assistant open --sign-out` cierra la sesión. Aún no se ha probado en Mac ni en Windows.
- Comprueba que todo funciona con `assistant doctor`. Muestra una solución para cada problema.
- Instala la versión firmada más reciente y se actualiza cada noche, solo con versiones firmadas y cuando no hay nada en ejecución. En Linux y Windows se usa un temporizador del sistema; en Mac, una tarea en segundo plano. Si un Mac ha estado suspendido durante la noche, se actualiza al reactivarse. Si falla una actualización o tu Machine lleva una semana sin estar al día, aparecerá una tarea. Para actualizarla manualmente, establece `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincula tu cuenta y, después de iniciar sesión, la app del móvil abrirá tu panel. El instalador te lo ofrece al final; más adelante, ejecuta `assistant pair`. Para deshacerlo, ejecuta `assistant unpair`.

La guía completa está en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
