---
title: Habilidades
area: getting-started
summary: Instrucciones que sigue tu Machine. Escribe las tuyas, impórtalas desde Claude o ChatGPT, o busca una en ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: 664eb2f74e585a9b
---
Una habilidad enseña a tu Machine a hacer un tipo de tarea, como «responder preguntas sobre precios». Solo contiene instrucciones: nunca cambia lo que tu Machine puede hacer.

## Escribe una habilidad

En **Aprendizaje**, **Habilidades**, pulsa **Nueva habilidad** o **Empezar desde un ejemplo**. Añade un **Nombre**, **Cuándo usarla** y las **Instrucciones**; después, pulsa **Guardar**.

## Cuándo se usa

Cada tarea que prepara tu Machine recibe la habilidad que le corresponde, sin que tengas que pedirlo: una cuyo nombre coincida exactamente con el de su tablero, proyecto o título. También se muestran las demás habilidades para que se sigan las que correspondan a ese tipo de trabajo, como responder en un tipo de hilo conocido o actualizar un CRM.

## Ejecuta una habilidad por separado

En una habilidad, elige **Ejecutar cuando…** y di qué la activa, como «un cliente informa de un error». También puedes elegir una frecuencia, como «todos los lunes a las 9». **Pruébala** la abre en [Rutinas](routines.md) y la prueba con mensajes anteriores. Allí, **Pruébala con el más reciente.** ejecuta la habilidad con uno de esos mensajes y muestra el resultado. No envía ni guarda nada. También puedes probar una habilidad desactivada.

**Añadir** la guarda como una rutina que siempre sigue esta habilidad. Las rutinas solo leen y preparan borradores: si una habilidad termina enviando o publicando algo, se detiene en un borrador para que lo revises.

Cuando se ejecuta por separado, la rutina entrega un borrador como una tarea marcada **De tu rutina**. Cualquier otro resultado aparece en su tarjeta de Rutinas. Para detenerla, elige **Pausar** o **Detener** en el menú ⋯ de la tarjeta, o desactiva la habilidad. Tras dos ejecuciones fallidas, la rutina espera a que se actualice la habilidad. Al volver a activarla, se elimina esa espera. Una rutina que hayas pausado seguirá en pausa.

## Usa una habilidad en otra IA

Pídele a una [IA conectada](ai-connections.md) que enumere tus habilidades activas o que use una por su nombre. Las aplicaciones compatibles con prompts de MCP también pueden mostrarlas como comandos de barra diagonal. Basta con el acceso de **Leer**.

Cada fuente debe estar dentro del ámbito de la conexión, incluidos los mensajes relacionados que se hayan leído durante la preparación, además de los propios mensajes de la tarea. Una habilidad que abarque Trabajo y Personal, o que hayas escrito tú, necesita acceso a ambos.

Las habilidades desactivadas, pendientes de aprobación, creadas a partir de notas o basadas en fuentes privadas, no disponibles o no registradas se quedan en tu Machine. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**. Una IA conectada lee las instrucciones escritas por una IA como datos, incluso después de que las apruebes.

## Importa habilidades

Pulsa **Importar**:

- **De Claude** o **De ChatGPT** y, después, **Buscar mis habilidades**. La búsqueda se hace en esa cuenta, desde el navegador de tu Machine.
- También puedes añadir una habilidad tú: **Subir .skill o .zip**, **Subir una carpeta** o **Pegar un SKILL.md**.

Elige las que quieras y pulsa **Importar seleccionadas**. Solo se importan las instrucciones, nunca los scripts.

## Busca en ClawHub

Encuentra habilidades que hayan publicado otras personas. Lee una antes de instalarla: las crean otras personas, no The Machine.

## A partir de tus notas

Cuando muchas de tus notas tratan sobre un mismo tipo de tarea, una tarea puede sugerirte una habilidad. Primero comprueba tus habilidades:

- Si una ya hace ese trabajo, **Actualizar <skill>** muestra esa habilidad junto con lo que enseñan las notas y resalta los cambios. Solo **Actualizar habilidad** la modifica.
- Si una está relacionada, pero es distinta, la tarea lo explica en una línea y también ofrece **Crear habilidad**.

**Ahora no** deja las notas como están. Las habilidades que tu Machine propone en Aprendizaje > Habilidades se comprueban del mismo modo.

## A partir de una tarea

Pide una habilidad en una tarea y tu Machine la escribirá ahí. Abre **Leer la habilidad** y luego pulsa **Crear habilidad** (o **Actualizar habilidad** si ya tienes una). No se instala nada hasta que lo hagas. ¿La descartaste en Aprendizaje > Habilidades? La tarea muestra **Habilidad descartada** y sigue abierta para que la cierres.

## Comparte una habilidad

Comparte una habilidad con un amigo o alguien de tu equipo. La otra persona la lee y decide si quiere instalarla. Si más adelante la editas, solo recibirá los cambios si vuelves a compartirla.
