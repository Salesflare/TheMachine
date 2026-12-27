---
title: Pasar una tarea de programación a Claude Code o Codex
area: cards
summary: Envía una tarea de programación a Claude Code o Codex. El resultado vuelve a la tarea.
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## Pasar una tarea

1. En la tarea, abre **…** y luego **Pasar…**. Elige **Codex** o **Claude Code**. Solo aparecen las herramientas que hayas configurado.
2. Revisa el resumen y lo que recibirá, añade una nota si quieres y pulsa **Pasar**. **Ver el trabajo completo** muestra todas las instrucciones.

La tarea muestra que está en curso y, después, el resultado, con **Qué hizo** y **Ver cambios**. **Pedir cambios** le indica qué debe cambiar. **Pasar…**, en **…**, empieza de nuevo. **Ocultar** aparta el resultado. Si pasas una tarea atascada, mostrará **Trabajando…** en lugar de **Atascada** mientras se ejecuta el trabajo.

El trabajo nunca envía nada en tu nombre. Si te deja un paso de publicación o despliegue, **Hazlo** en la tarea ejecuta ese paso. Las respuestas que redacte se quedan como borradores que tú envías.

## En la app de Codex

- **Abrir en Codex** abre el hilo del trabajo en la app de Codex cuando termina.
- **Pedir cambios** continúa en esa misma conversación de Codex y la tarea sigue sus indicaciones.
- Si el agente modifica un borrador, también puede actualizar una descripción que ya no coincida. Aun así, tú lees y envías el borrador.
- El trabajo se detiene si pasan 30 minutos sin avances o al cabo de 6 horas en total. Reiniciarlo no lo detiene.

## Configuración

En **Ajustes**, **Modelo**, dentro de **Codex y Claude Code**:

- **Codex**: dónde se ejecuta. En tu Machine o en tu ordenador no necesitas configurar nada más aquí. **Cambiar** abre la página de configuración.
- **Codex cloud**: su ID de entorno, que obtienes de Codex, y, si quieres, una **Rama** desde la que empezar.
- **Claude Code**: el enlace a una sesión de Claude Code.

Claude envía el resultado a través del conector de The Machine. Añádelo una vez en claude.ai: Ajustes, Conectores, Añadir conector personalizado. Usa la dirección que aparece debajo de la sesión.

## Dónde se ejecuta Codex

Si tienes una Machine alojada, elígelo en la página de configuración, en **Añadir más cuando quieras**, **Codex**:

- **En tu Machine** (opción predeterminada): pulsa **Conectar Codex** e introduce el código que aparece en OpenAI. Usa el mismo plan de ChatGPT que tu modelo y ejecuta los trabajos en tu Machine. No necesitas usar el terminal. Si has iniciado sesión con la misma cuenta de ChatGPT, también permite que tu Machine vea y use los reinicios de tu límite de uso.
- **Otras opciones**, **En mi ordenador**: el trabajo se ejecuta en tu ordenador con la sesión de Codex que tienes iniciada allí. Se transmite cifrado y solo para ese ordenador. Instala The Machine allí, vincúlalo desde la página de Cuenta, ejecuta `codex login` y mantén The Machine en ejecución. El resultado vuelve a la tarea. Si el ordenador está apagado, los trabajos esperan.
- **Otras opciones**, **Codex cloud**: el trabajo se ejecuta en la nube de OpenAI. Pulsa **Conectar Codex**. Usa el mismo plan de ChatGPT que tu modelo y OpenAI te pide otro código, esta vez para Codex. Después, introduce el entorno de Codex cloud en Ajustes.

También puedes iniciar sesión desde el panel: **Conexiones**, **Código**, **Codex** y, luego, **Copiar el código y abrir OpenAI**. Una Machine autohospedada inicia sesión de la misma forma por sí sola.

En una Machine alojada, **Codex y Claude Code** aparece en Ajustes cuando conectas GitHub o Codex. Para desarrolladores: la [guía de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
