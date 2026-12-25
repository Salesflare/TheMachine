---
title: Deja de usar OpenClaw en tu propio ordenador
area: getting-started
summary: Deja que una Machine instalada con OpenClaw trabaje por su cuenta, con el modelo y las claves que ya tienes.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
Para una Machine instalada con OpenClaw en un ordenador tuyo. Puede hacer todo el trabajo por su cuenta, sin que tengas que volver a configurar nada. OpenClaw sigue siendo tuyo: su propia IA, sus claves, herramientas, chats y archivos se quedan como están. Solo se desactiva allí el complemento de The Machine y se instala uno pequeño que mantiene las claves fuera de sus chats guardados, como antes. ¿No quieres eso? Añade `--without-key-guard` en el paso 3.

## Si usas OpenClaw y quieres que The Machine funcione sin él

1. En un terminal, ejecuta `assistant openclaw unused`. Todavía no cambia nada: muestra qué se conserva, qué no y qué deja de funcionar igual.
2. Si te pide iniciar sesión, ejecuta `assistant openclaw sign-ins` y abre el enlace. Un **Plan de ChatGPT** requiere que inicies sesión en The Machine, con **También para el trabajo que hace por su cuenta** activado. Un **Plan de Claude** se configura a través de Claude Code en ese ordenador.
3. ¿Te parece bien la lista? Ejecuta `assistant openclaw unused --yes`. Tu Machine te hace primero una pregunta breve sobre cada clave y dirección. Si alguna no responde, sigue usando OpenClaw y te explica por qué.

Un modelo que solo entra en acción si falla el principal y en el que no has iniciado sesión aquí se queda fuera. La lista lo indica.

A partir de entonces, eliges la IA en **Ajustes**, **Modelo**. Lo que cambies en OpenClaw ya no afectará a The Machine.

Conserva la carpeta de OpenClaw, `~/.openclaw`. Las notas y habilidades de tu asistente, sus reglas para las herramientas y los servidores de herramientas siguen ahí. Puede que el propio programa OpenClaw se detenga. Si ya no está la carpeta, el panel te dirá qué falta.

Para volver, inicia OpenClaw y ejecuta `assistant openclaw back`. Así se vuelve a activar allí el complemento de The Machine. Si tu Machine no arranca así, seguirá funcionando sin OpenClaw como antes. Si no, volverá a usar los ajustes de OpenClaw y borrará su propia copia de las claves, incluidas las que hayas añadido en The Machine desde entonces.
