---
title: Ejecuta The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Gratis, con tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
Ejecuta The Machine gratis en tu ordenador. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla necesitas usar la terminal. Para conectar tus cuentas, no.

## Qué necesitas

- OpenClaw 2026.11.10 o posterior, el agente de código abierto sobre el que funciona The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o posterior y Node.js 24 (24.22.1 o posterior) o 26.12.1 o posterior, pero no la versión 25.
- Tailscale para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instalación

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (fase beta), se ejecuta dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app, y luego ejecuta `./install.sh`.

¿Ya has iniciado sesión en Claude Code ahí con un plan de pago de Claude? El instalador te pregunta si tu Machine puede usarlo, para que no tengas que volver a iniciar sesión en un modelo.

El instalador busca tus cuentas, las conecta una por una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalar

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, justo debajo está **Usar tu propia app**.
- Luego pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** para Outlook). El correo y el calendario se conectan a la vez.
- Otras fuentes: **Conexiones** y luego el tipo de fuente. Para usar tu propio cliente de Google o una app de Entra, ejecuta `assistant connect` en una terminal.
- En el ordenador donde se ejecuta tu Machine, `assistant open` abre el panel sin Tailscale. Si es la primera instalación, se abre al final. El navegador mantiene la sesión iniciada durante 30 días desde la última vez que lo usaste. `assistant open --sign-out` cierra la sesión. Aún no se ha probado en Mac ni en Windows.
- Compruébalo todo con `assistant doctor`. Muestra una solución para cada problema.
- Se instala la versión firmada más reciente y se actualiza cada noche, solo con versiones firmadas y cuando no hay nada en ejecución. En Linux y Windows se usa un temporizador del sistema; en Mac, una tarea en segundo plano. Si el Mac ha estado en reposo durante la noche, se actualiza al despertar. Si falla una actualización o tu Machine lleva una semana sin estar al día, aparece una tarea avisándote. Para actualizarla manualmente, establece `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincula tu Machine a tu cuenta y la app móvil la abrirá cuando inicies sesión. El instalador te ofrece vincularla al final; más adelante, ejecuta `assistant pair`. Para deshacerlo, ejecuta `assistant unpair`.

La guía completa está en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
