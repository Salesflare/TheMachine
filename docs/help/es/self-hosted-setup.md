---
title: Ejecuta The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Gratis, con tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
Ejecuta The Machine gratis en tu propio ordenador. Es de código abierto (AGPL) y tus datos siguen siendo tuyos. Para instalarla necesitas usar un terminal. Para conectar tus cuentas, no.

## Requisitos

- OpenClaw 2026.11.10 o posterior, el agente de código abierto que usa The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o posterior y Node.js 24 (24.22.1 o posterior) o 26.12.1 o posterior, pero no la versión 25.
- Tailscale, para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instalarla

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (beta), se ejecuta dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app, y después ejecuta `./install.sh`.

El instalador encuentra tus cuentas, las conecta una a una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalarla

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, justo debajo encontrarás **Usar tu propia app**.
- Después, pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** si usas Outlook). El correo y el calendario se conectan a la vez.
- Para otras fuentes, ve a **Conexiones** y selecciona el tipo de fuente. Para usar tu propio cliente de Google o tu propia app de Entra: ejecuta `assistant connect` en un terminal.
- Comprueba que todo funciona con `assistant doctor`. El comando muestra cómo solucionar cada problema.
- Instala la versión firmada más reciente y se actualiza cada noche, solo con versiones firmadas y cuando no haya nada en ejecución. En Linux y Windows, se usa un temporizador del sistema; en un Mac, una tarea en segundo plano. Si el Mac ha estado apagado toda la noche, se actualiza cuando se enciende. Si falla una actualización o tu Machine lleva una semana sin estar al día, aparecerá una tarea pendiente para avisarte. Para actualizarla manualmente, configura `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincúlala a tu cuenta y la app móvil la abrirá cuando inicies sesión. El instalador te ofrece hacerlo al final; más adelante, ejecuta `assistant pair`. Si la desvinculas, se elimina esa conexión.

La guía completa está en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
