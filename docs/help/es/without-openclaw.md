---
title: Deja de usar OpenClaw en tu propio ordenador
area: getting-started
summary: Deja que una Machine que instalaste con OpenClaw trabaje por su cuenta, con el modelo y las claves que ya tienes.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
Para una Machine instalada con OpenClaw en tu propio ordenador. Puede hacer todo el trabajo por su cuenta, sin que tengas que volver a configurar nada. OpenClaw sigue siendo tuyo: su propia IA, sus claves, herramientas, chats y archivos siguen igual. Solo se desactiva allí el plugin de The Machine.

## Si usas OpenClaw y quieres que The Machine funcione sin él

1. En un terminal, ejecuta `assistant openclaw unused`. Todavía no cambia nada: muestra qué se mantiene, qué no y qué funciona con menos opciones.
2. Si te pide que inicies sesión, ejecuta `assistant openclaw sign-ins` y abre el enlace. Para usar un **Plan de ChatGPT**, tienes que iniciar sesión en The Machine, con **También para el trabajo que hace por su cuenta** activado. El **Plan de Claude** se conecta mediante Claude Code en ese ordenador.
3. ¿Te parece bien la lista? Ejecuta `assistant openclaw unused --yes`. Tu Machine te hace primero una pregunta breve sobre cada clave y dirección. Si alguna no responde, sigue usando OpenClaw y te explica por qué.

Un modelo que solo interviene si falla el principal y que no tiene una sesión iniciada aquí se queda atrás. La lista lo indica.

A partir de entonces, eliges la IA en **Ajustes**, **Modelo**. Los cambios que hagas en OpenClaw ya no se aplican a The Machine.

Conserva la carpeta de OpenClaw, `~/.openclaw`. Las notas y habilidades de tu asistente, sus reglas para las herramientas y tus servidores de herramientas seguirán allí. El propio programa OpenClaw puede dejar de funcionar. Si falta la carpeta, el panel te indica qué falta.

Para volver atrás, inicia OpenClaw y ejecuta `assistant openclaw back`. Así se vuelve a activar allí el plugin de The Machine. Si tu Machine no se inicia así, seguirá funcionando sin OpenClaw como antes. En caso contrario, vuelve a usar los ajustes de OpenClaw y elimina su propia copia de las claves, incluidas las que hayas añadido en The Machine desde entonces.
