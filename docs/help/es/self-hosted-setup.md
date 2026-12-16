---
title: Ejecuta The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Gratis, con tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
Usa The Machine en tu propio ordenador gratis. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla necesitas un terminal. Para conectar tus cuentas, no.

## Qué necesitas

- OpenClaw 2026.11.10 o posterior, el agente de código abierto en el que se ejecuta The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o posterior y Node.js 24 (24.22.1 o posterior) o 26.12.1 o posterior, pero no la versión 25.
- Tailscale, para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instálala

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (beta), se ejecuta dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Esto configura WSL2 con Ubuntu y todo lo que necesita la app, y luego ejecuta `./install.sh`.

¿Ya has iniciado sesión en Claude Code y tienes un plan de pago de Claude? El instalador te pregunta si tu Machine puede usarlo, así no tienes que volver a iniciar sesión en un modelo.

El instalador detecta tus cuentas, las conecta una por una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalarla

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, justo debajo aparece **Usar tu propia app**.
- Luego pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** si usas Outlook). El correo y el calendario se conectan a la vez.
- Si omitiste la vista previa, tu Machine empezará su primera revisión en cuanto tu IA supere una breve prueba y llegue el primer correo. **Tareas** muestra el progreso y luego lo que ha leído.
- Para conectar otras fuentes, ve a **Conexiones** y elige el tipo de fuente. Para usar tu propio cliente de Google o una app de Entra: `assistant connect` en un terminal.
- En el ordenador donde se ejecuta tu Machine, `assistant open` abre el panel sin Tailscale. La primera vez, se abrirá al final de la instalación. Mantendrás la sesión iniciada en ese navegador durante 30 días desde la última vez que lo usaste. `assistant open --sign-out` cierra la sesión. Todavía no se ha probado en Mac ni en Windows.
- Comprueba que todo funciona con `assistant doctor`. Muestra cómo solucionar cada problema.
- Instala la versión firmada más reciente y se actualiza cada noche, solo con versiones firmadas, cuando no haya nada en ejecución. En Linux y Windows se usa un temporizador del sistema; en Mac, una tarea en segundo plano. Si el Mac ha estado dormido toda la noche, se actualiza al reactivarse. Si falla una actualización o tu Machine lleva una semana sin estar actualizada, aparece una tarea. Para actualizarla a mano, establece `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincula tu Machine a tu cuenta y la app móvil la abrirá cuando inicies sesión. El instalador te lo ofrece al final; si quieres hacerlo más tarde, ejecuta `assistant pair`. Para quitar la vinculación, ejecuta `assistant unpair`.

Encontrarás la guía completa en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
