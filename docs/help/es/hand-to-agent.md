---
title: Pasar a Claude Code o Codex
area: cards
summary: Envía una tarea de programación a Claude Code o Codex. El resultado aparece en la tarea.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 578238fcc780c161
---
## Pasar una tarea

1. En la tarea, abre **…**, luego **Pasar…** y elige **Codex** o **Claude Code**. Solo aparecen las herramientas que hayas configurado.
2. Revisa el resumen y lo que recibirá, añade una nota si quieres y pulsa **Pasar**. **Ver el trabajo completo** muestra el informe entero.

La tarea indica que está en curso y, después, muestra el resultado con **Qué hizo** y **Ver cambios**. **Pedir cambios** le indica qué debe cambiar. **Pasar…**, en **…**, permite empezar de nuevo. **Ocultar** aparta el resultado. Si pasas una tarea atascada, mientras se ejecuta el trabajo aparecerá **Trabajando…** en vez de **Atascada**.

El trabajo nunca envía nada por ti. Si te deja un paso de publicación o despliegue, **Hazlo** en la tarea ejecuta ese paso. Las respuestas que redacta siguen siendo borradores que envías tú.

## En la app de Codex

- **Abrir en Codex** abre el hilo del trabajo en la app de Codex cuando el trabajo termina.
- **Pedir cambios** continúa en esa misma conversación de Codex, y la tarea sigue la conversación.
- Si el agente vuelve a redactar un borrador, también puede actualizar una descripción que ya no coincida. Tú sigues revisando y enviando el borrador.
- Un trabajo se detiene tras 30 minutos sin avances o tras 6 horas en total. Reiniciarlo no lo detiene.

## Configurarlo

En **Ajustes**, **Modelo**, en **Codex y Claude Code**:

- **Codex**: dónde se ejecuta. En tu Machine o en tu ordenador no hace falta configurar nada más; **Cambiar** abre tu página de configuración.
- **Codex cloud**: su ID de entorno, que puedes obtener en Codex, y, de forma opcional, una **Rama** desde la que empezar.
- **Claude Code**: el enlace de una sesión de Claude Code.

Claude devuelve el resultado a través del conector de The Machine. Añádelo una vez en claude.ai, en Ajustes, Conectores y Añadir conector personalizado, con la dirección que aparece debajo de la sesión.

## Dónde se ejecuta Codex

En una Machine alojada, selecciónalo en la página de configuración, en **Añadir más cuando quieras**, **Codex**:

- **En tu Machine** (la opción predeterminada): pulsa **Conectar Codex** e introduce el código que aparece en OpenAI. Usa el mismo plan de ChatGPT que tu modelo, y los trabajos se ejecutan en tu Machine. No necesitas usar el terminal. Si has iniciado sesión con la misma cuenta de ChatGPT, también permite que tu Machine consulte y aproveche los reinicios de tu límite de uso.
- **Otras opciones**, **En mi ordenador**: el trabajo se ejecuta en tu propio ordenador, con la sesión de Codex iniciada allí. La conexión está cifrada y solo funciona con ese ordenador. Instala The Machine allí, vincúlalo desde la página de tu cuenta, ejecuta `codex login` y deja The Machine en ejecución. El resultado aparece en la tarea. Si el ordenador está apagado, los trabajos esperan.
- **Otras opciones**, **Codex cloud**: el trabajo se ejecuta en la nube de OpenAI. Pulsa **Conectar Codex**. Usa el mismo plan de ChatGPT que tu modelo, y OpenAI te pide un código más, de Codex. Después, introduce el entorno de Codex cloud en Ajustes.

También puedes iniciar sesión desde el panel: **Conexiones**, **Código**, **Codex**, **Recibir un código**. Una Machine autoalojada realiza ese mismo inicio de sesión por sí sola.

En una Machine alojada, **Codex y Claude Code** aparece en Ajustes cuando se conecta GitHub o Codex. Para desarrolladores: la [guía de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
