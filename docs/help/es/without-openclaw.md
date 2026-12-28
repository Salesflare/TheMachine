---
title: Deja de usar OpenClaw en tu propio ordenador
area: getting-started
summary: Deja que una Machine que instalaste con OpenClaw trabaje por su cuenta, con el modelo y las claves que ya tienes.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
Para una Machine que instalaste con OpenClaw en tu propio ordenador. Puede hacer todo el trabajo por su cuenta y no tienes que volver a configurar nada. OpenClaw sigue siendo tuyo: su propia IA, sus claves, herramientas, chats y archivos siguen como están. Solo se desactiva allí el complemento de The Machine y se instala uno pequeño que mantiene las claves fuera de sus chats guardados, como hasta ahora. ¿No quieres eso? Añade `--without-key-guard` en el paso 3.

## Si usas OpenClaw y quieres que The Machine trabaje sin él

1. En un terminal, ejecuta `assistant openclaw unused`. Todavía no cambia nada: muestra qué se mantiene, qué no y qué funciona con limitaciones.
2. Si te pide iniciar sesión, ejecuta `assistant openclaw sign-ins` y abre el enlace. Para usar un **Plan de ChatGPT**, tienes que iniciar sesión en The Machine y activar **También para el trabajo que hace por su cuenta**. El **Plan de Claude** se configura con Claude Code en ese ordenador.
3. ¿Te parece bien la lista? Ejecuta `assistant openclaw unused --yes`. Tu Machine te hace primero una pregunta breve sobre cada clave y dirección. Si alguna no recibe respuesta, sigue usando OpenClaw y te explica por qué.

Un modelo que solo interviene si falla el principal y que no tiene una sesión iniciada aquí se queda atrás. La lista lo indica.

A partir de entonces, elige la IA en **Ajustes**, **Modelo**. Los cambios que hagas en OpenClaw ya no se aplican a The Machine.

Conserva la carpeta de OpenClaw, `~/.openclaw`. Las notas y habilidades de tu asistente, sus reglas para las herramientas y los servidores de herramientas siguen ahí. Es posible que el programa de OpenClaw deje de funcionar. Si ya no está la carpeta, el panel te indica qué falta.

## Usa The Machine desde OpenClaw

Tus chats con OpenClaw dejarán de tener las herramientas del complemento de The Machine. Para volver a usar The Machine desde allí, conéctala como IA. Consulta «Desde OpenClaw» en [Conexiones de IA](ai-connections.md).

- Vuelven a funcionar: tus tareas, lo que The Machine ha aprendido, recordar algo, las rutinas y modificar un borrador.
- Solo desde el panel: olvidar algo, supervisar una página web e informar de un error.

## Volver atrás

Para volver atrás, inicia OpenClaw y ejecuta `assistant openclaw back`. Así se vuelve a activar allí el complemento de The Machine. Si tu Machine no se inicia así, seguirá funcionando sin OpenClaw como antes. De lo contrario, volverá a usar los ajustes de OpenClaw y eliminará su propia copia de las claves, incluidas las que hayas añadido en The Machine desde entonces.
