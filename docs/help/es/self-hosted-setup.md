---
title: Ejecuta The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Es gratis y usas tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
Ejecuta The Machine gratis en tu propio ordenador. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla, necesitas usar el terminal. Para conectar tus cuentas, no.

## Requisitos

- OpenClaw 2026.11.10 o posterior, el agente de código abierto que usa The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o posterior y Node.js 24 (24.22.1 o posterior) o 26.12.1 o posterior, no la versión 25.
- Tailscale, para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instalarla

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (beta), se ejecuta dentro de WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app, y luego ejecuta `./install.sh`.

El instalador detecta tus cuentas, las conecta una a una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalarla

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y luego **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, justo debajo encontrarás **Usar tu propia app**.
- Luego pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** si usas Outlook). El correo y el calendario se conectan a la vez.
- Otras fuentes: **Conexiones** y luego el tipo de fuente. Para usar tu propio cliente de Google o tu propia app de Entra: ejecuta `assistant connect` en un terminal.
- Comprueba que todo funcione con `assistant doctor`. Muestra cómo solucionar cada problema.
- Instala la versión firmada más reciente y se actualiza cada noche, solo con versiones firmadas y cuando no se está ejecutando nada. En Linux y Windows usa un temporizador del sistema; en Mac, una tarea en segundo plano. Si el Mac ha estado dormido toda la noche, se actualiza al activarse. Si una actualización falla o tu Machine lleva una semana sin actualizarse, aparecerá una tarea para avisarte. Si prefieres actualizarla manualmente, configura `"auto_update": false` en config.json y vuelve a ejecutar `./install.sh`.
- Vincúlala a tu cuenta y la app del móvil la abrirá después de iniciar sesión. Si la desvinculas, se elimina ese vínculo.

Encontrarás la guía completa en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
