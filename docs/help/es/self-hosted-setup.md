---
title: Ejecuta The Machine en tu propio ordenador
area: getting-started
summary: Instala la app de código abierto en Linux, macOS o Windows. Es gratis y puedes usar tu propio modelo y tus propios datos.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
Usa The Machine gratis en tu propio ordenador. Es de código abierto (AGPL) y tus datos se quedan contigo. Para instalarla, necesitas usar el terminal. Conectar tus cuentas no.

## Qué necesitas

- OpenClaw 2026.11.10 o una versión posterior, el agente de código abierto que usa The Machine. El instalador te ofrece instalarlo.
- Python 3.12 o una versión posterior y Node.js 24 (24.22.1 o una versión posterior) o 26.12.1 o una versión posterior. No uses la versión 25.
- Tailscale para acceder al panel desde el móvil.
- Una cuenta de usuario normal, no root.

## Instálala

En Linux o macOS (macOS está en fase beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

En Windows (versión beta), se ejecuta en WSL2. En PowerShell, ejecuta `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu y todo lo que necesita la app y, después, ejecuta `./install.sh`.

El instalador encuentra tus cuentas, las conecta de una en una y muestra una vista previa de la semana pasada antes de activar nada.

## Después de instalarla

- Conecta tu correo: en la parte superior de **Tareas**, pulsa **Gmail** (o **Outlook**) y, después, **Vincular esta Machine** para vincularla a tu cuenta. Si no tienes una cuenta, justo debajo encontrarás **Usar tu propia app**.
- Después, pulsa **Iniciar sesión con Google** (o **Iniciar sesión con Microsoft** si usas Outlook). El correo y el calendario se conectan a la vez.
- Otras fuentes: **Conexiones** y, después, el tipo de fuente. Para usar tu propio cliente de Google o tu propia app de Entra: ejecuta `assistant connect` en un terminal.
- Comprueba que todo funciona con `assistant doctor`. Te indica cómo solucionar cada problema.
- Instala la versión firmada más reciente. Las actualizaciones también se distribuyen como versiones firmadas.
- Vincúlala a tu cuenta y la app móvil la abrirá cuando inicies sesión. Si la desvinculas, se elimina esa conexión.

Encontrarás la guía completa en el repositorio: [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
