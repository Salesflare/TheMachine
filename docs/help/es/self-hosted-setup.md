---
title: Ejecuta The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Gratis, con tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
Ejecuta The Machine gratis en tu propio ordenador. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla necesitas usar un terminal. Conectar tus cuentas no.

## Requisitos

- OpenClaw 2026.11.10 o posterior, el agente de código abierto que usa The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o posterior y Node.js 24 (24.22.1 o posterior) o 26.12.1 o posterior, no la versión 25.
- Tailscale, para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instalación

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (beta), se ejecuta dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app, y luego ejecuta `./install.sh`.

¿Ya has iniciado sesión en Claude Code allí con un plan de Claude de pago? El instalador te pregunta si tu Machine puede usarlo, así no tienes que volver a iniciar sesión en un modelo.

El instalador encuentra tus cuentas, las conecta una por una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de la instalación

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla con tu cuenta. Si no tienes cuenta, justo debajo aparece **Usar tu propia app**.
- Luego pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** si usas Outlook). El correo y el calendario se conectan a la vez.
- Otras fuentes: **Conexiones** y luego el tipo de fuente. Para usar tu propio cliente de Google o tu propia app de Entra: ejecuta `assistant connect` en un terminal.
- Comprueba que todo funciona con `assistant doctor`. Muestra cómo solucionar cada problema.
- Instala la versión firmada más reciente y se actualiza cada noche solo con versiones firmadas, cuando no se está ejecutando nada. En Linux y Windows usa un temporizador del sistema; en Mac, una tarea en segundo plano. Si el Mac ha estado suspendido durante la noche, se actualiza al activarlo. Si falla una actualización o tu Machine lleva una semana sin actualizarse, aparece una tarea que te avisa. Para actualizarla manualmente, establece `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincúlala con tu cuenta y la app móvil la abrirá cuando inicies sesión. El instalador te ofrece hacerlo al final; más adelante, ejecuta `assistant pair`. Para deshacerlo, ejecuta `assistant unpair`.

La guía completa está en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
