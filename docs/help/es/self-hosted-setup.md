---
title: Ejecuta The Machine en tu ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Es gratis y puedes usar tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
Ejecuta The Machine gratis en tu ordenador. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla necesitas usar un terminal. Conectar tus cuentas no.

## Requisitos

- OpenClaw 2026.11.10 o una versión posterior, el agente de código abierto que usa The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o una versión posterior y Node.js 24 (24.22.1 o una versión posterior) o 26.12.1 o una versión posterior, pero no la 25.
- Tailscale, para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instálala

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (beta), se ejecuta dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app, y luego ejecuta `./install.sh`.

¿Ya has iniciado sesión en Claude Code y tienes allí un plan de pago de Claude? El instalador te pregunta si tu Machine puede usarlo, para que no tengas que volver a iniciar sesión en un modelo.

El instalador busca tus cuentas, las conecta una a una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalarla

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, justo debajo encontrarás **Usar tu propia app**.
- Luego pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** para Outlook). El correo y el calendario se conectan a la vez.
- Para otras fuentes, ve a **Conexiones** y pulsa el tipo de fuente. Para usar tu propio cliente de Google o una app de Entra: `assistant connect` en un terminal.
- En el ordenador donde se ejecuta tu Machine, `assistant open` abre el panel sin Tailscale. El navegador mantendrá la sesión iniciada durante 30 días desde la última vez que lo usaste. `assistant open --sign-out` cierra la sesión. Todavía no se ha probado en Mac ni en Windows.
- Comprueba que todo funciona con `assistant doctor`. Muestra cómo solucionar cada problema.
- Instala la versión firmada más reciente y se actualiza cada noche, solo con versiones firmadas y cuando no haya nada en ejecución. En Linux y Windows usa un temporizador del sistema; en Mac, una tarea en segundo plano. Si el Mac ha estado en reposo toda la noche, se actualiza al activarse. Si falla una actualización o tu Machine lleva una semana sin actualizarse, aparecerá una tarea para avisarte. Para actualizarla manualmente, configura `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincula tu Machine a tu cuenta y la app del móvil la abrirá cuando inicies sesión. El instalador te ofrece hacerlo al final; también puedes ejecutar `assistant pair` más tarde. Para deshacerlo, ejecuta `assistant unpair`.

Consulta la guía completa en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
