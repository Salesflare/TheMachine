---
title: Pasar a Claude Code o Codex
area: cards
summary: Envía una tarea de programación a Claude Code o Codex. El resultado aparece en la tarea.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 5f67204b01ea6dce
---
## Pasar una tarea

1. En la tarea, abre **…**, luego **Pasar…** y elige **Codex** o **Claude Code**. Solo aparecen las herramientas que hayas configurado.
2. Revisa el resumen y lo que hará, añade una nota si quieres y pulsa **Pasar**. **Ver el trabajo completo** muestra todas las instrucciones.

La tarea indica que está en curso y, después, muestra el resultado con **Qué hizo** y **Ver cambios**. **Pedir cambios** le indica qué debe cambiar. **Pasar…**, en **…**, vuelve a empezar. **Ocultar** retira el resultado de la vista. Si pasas una tarea atascada, muestra **Trabajando…** en vez de **Atascada** mientras se ejecuta el trabajo.

El trabajo nunca envía nada en tu nombre. Cuando llega a un paso de publicación o despliegue que te corresponde, **Hazlo** en la tarea ejecuta ese paso. Las respuestas que redacta se quedan como borradores que envías tú.

## En la app de Codex

- **Abrir en Codex** abre el hilo del trabajo en la app de Codex cuando termina.
- **Pedir cambios** continúa en esa misma conversación de Codex, y la tarea sigue el hilo.
- El trabajo se detiene si pasan 30 minutos sin avances o al cabo de 6 horas en total. Si se reinicia, no se detiene.

## Configuración

En **Ajustes**, **Modelo**, en **Codex y Claude Code**:

- **Codex**: dónde se ejecuta. En tu Machine o en tu ordenador no hace falta configurar nada más aquí; **Cambiar** abre la página de configuración.
- **Codex cloud**: el ID del entorno, que encontrarás en Codex, y, si quieres, una **Rama** desde la que empezar.
- **Claude Code**: el enlace a una sesión de Claude Code.

Claude envía el resultado a través del conector de The Machine. Añádelo una vez en claude.ai, en Settings, Connectors, Add custom connector, con la dirección que aparece debajo de la sesión.

## Dónde se ejecuta Codex

Si tienes una Machine alojada, elige dónde se ejecuta en la página de configuración, en **Añadir más cuando quieras**, **Codex**:

- **En tu Machine** (opción predeterminada): pulsa **Conectar Codex** e introduce el código que aparece en OpenAI. Usa el mismo plan de ChatGPT que tu modelo, y los trabajos se ejecutan en tu Machine. No necesitas usar el terminal. Si has iniciado sesión en la misma cuenta de ChatGPT, también permite que tu Machine vea y use los restablecimientos de tu límite de uso.
- **Otras opciones**, **En mi ordenador**: el trabajo se ejecuta en tu propio ordenador, con la sesión de Codex iniciada allí. La conexión está cifrada y solo funciona en ese ordenador. Instala The Machine allí, emparéjala desde la página de tu cuenta, ejecuta `codex login` y mantén The Machine en ejecución. El resultado aparece en la tarea. Si el ordenador está apagado, los trabajos quedan en espera.
- **Otras opciones**, **Codex cloud**: el trabajo se ejecuta en la nube de OpenAI. Pulsa **Conectar Codex**. Usa el mismo plan de ChatGPT que tu modelo, y OpenAI te pedirá un código más, para Codex. Después, introduce el entorno de Codex cloud en Ajustes.

También puedes iniciar sesión desde el panel: **Conexiones**, **Código**, **Codex**, **Recibir un código**. Una Machine autoalojada inicia sesión de la misma manera.

En una Machine alojada, **Codex y Claude Code** aparece en Ajustes cuando conectas GitHub o Codex. Para desarrolladores: la [guía de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
