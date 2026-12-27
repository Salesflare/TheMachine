---
title: Pasa tareas a Claude Code o Codex
area: cards
summary: Envía una tarea de programación a Claude Code o Codex. El resultado aparece en la tarea.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## Pasa una tarea

1. En la tarea, abre **…**, luego **Pasar…** y elige **Codex** o **Claude Code**. Solo aparecen las herramientas que hayas configurado.
2. Revisa el resumen y lo que recibirá, añade una nota si quieres y pulsa **Pasar**. **Ver el trabajo completo** muestra todas las instrucciones.

La tarea indica que está en marcha y, después, muestra el resultado, junto con **Qué hizo** y **Ver cambios**. **Pedir cambios** le indica qué debe cambiar. **Pasar…**, en **…**, permite empezar de nuevo. **Ocultar** aparta el resultado. Si pasas una tarea atascada, aparece **Trabajando…** en lugar de **Atascada** mientras se ejecuta el trabajo.

El trabajo nunca envía nada por ti. Si te deja un paso de publicación o despliegue, **Hazlo** en la tarea ejecuta ese paso. Las respuestas que redacta se quedan como borradores para que las envíes tú.

## En la app de Codex

- **Abrir en Codex** abre el hilo del trabajo en la app de Codex cuando termina.
- **Pedir cambios** continúa en esa misma conversación de Codex y la tarea sigue el hilo.
- Si el agente reescribe un borrador, también puede actualizar una descripción que ya no coincida. Tú sigues revisando y enviando el borrador.
- El trabajo se detiene si pasan 30 minutos sin avances o al cabo de 6 horas en total. Si se reinicia, no se detiene.

## Configuración

En **Ajustes**, **Modelo**, en **Codex y Claude Code**:

- **Codex**: dónde se ejecuta. En tu Machine o en tu ordenador no hace falta configurar nada más aquí; **Cambiar** abre la página de configuración.
- **Codex cloud**: su ID de entorno, que encontrarás en Codex, y, si quieres, una **Rama** desde la que empezar.
- **Claude Code**: el enlace a una sesión de Claude Code.

Claude envía el resultado a través del conector de The Machine. Añádelo una vez en claude.ai, en Settings, Connectors, Add custom connector, con la dirección que aparece debajo de la sesión.

## Dónde se ejecuta Codex

En una Machine alojada, elige la opción en la página de configuración, en **Añadir más cuando quieras**, **Codex**:

- **En tu Machine** (la opción predeterminada): pulsa **Conectar Codex** e introduce el código que aparece en OpenAI. Usa el mismo plan de ChatGPT que tu modelo y ejecuta los trabajos en tu Machine. No necesitas usar el terminal. Si has iniciado sesión con la misma cuenta de ChatGPT, también permite que tu Machine vea cuándo se restablece tu límite de uso y lo aproveche.
- **Otras opciones**, **En mi ordenador**: el trabajo se ejecuta en tu ordenador, con la sesión de Codex iniciada allí. Se transmite cifrado y solo para ese ordenador. Instala The Machine allí, vincúlala desde la página de Cuenta, ejecuta `codex login` y deja The Machine en marcha. El resultado aparece en la tarea. Si el ordenador está apagado, los trabajos esperan.
- **Otras opciones**, **Codex cloud**: el trabajo se ejecuta en la nube de OpenAI. Pulsa **Conectar Codex**. Usa el mismo plan de ChatGPT que tu modelo y OpenAI te pide otro código para Codex. Después, introduce el entorno de Codex cloud en Ajustes.

También puedes iniciar sesión desde el panel: **Conexiones**, **Código**, **Codex** y, después, **Copiar el código y abrir OpenAI**. Una Machine autohospedada inicia sesión por sí misma de la misma manera.

En una Machine alojada, **Codex y Claude Code** aparece en Ajustes cuando conectas GitHub o Codex. Para desarrolladores: la [guía de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
