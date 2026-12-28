---
title: Habilidades
area: getting-started
summary: Instrucciones que sigue tu Machine. Escribe las tuyas, impórtalas desde Claude o ChatGPT, o busca una en ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: abcea988767e59ea
---
Una habilidad enseña a tu Machine a hacer un tipo de tarea, como «responder preguntas sobre precios». Solo contiene instrucciones: nunca cambia lo que tu Machine tiene permitido hacer.

## Escribe una habilidad

En **Aprendizaje**, **Habilidades**, pulsa **Nueva habilidad** o **Empezar desde un ejemplo**. Añade un **Nombre**, **Cuándo usarla** y las **Instrucciones**, y pulsa **Guardar**.

## Cuándo se usa

A cada tarea que prepara tu Machine se le aplica la habilidad que mejor encaja, sin que tengas que pedirlo: una cuyo nombre coincida exactamente con el de su tablero, proyecto o título. También se tienen en cuenta las demás habilidades, así que se sigue la que corresponda a ese tipo de trabajo, por ejemplo, responder en un tipo de conversación conocido o actualizar el CRM.

## Ejecuta una habilidad por separado

Elige **Ejecutar cuando…** en una habilidad e indica qué la activa, como «cuando un cliente informe de un error». También puedes elegir una frecuencia, como «todos los lunes a las 9». **Pruébala** la abre en [Rutinas](routines.md) y la prueba con tus mensajes anteriores. Allí, **Pruébala con el más reciente.** aplica la habilidad a uno de esos mensajes y muestra el resultado. No envía ni guarda nada. También puedes probar una habilidad desactivada.

**Añadir** la guarda como una rutina que siempre sigue esta habilidad. Las rutinas solo leen y preparan borradores: si una habilidad termina enviando o publicando algo, se detiene en un borrador para que lo revises.

Cuando se ejecuta por su cuenta, un borrador llega como una tarea marcada **De tu rutina**. Cualquier otro resultado aparece en su tarjeta de Rutinas. Para detenerla, elige **Pausar** o **Detener** en el menú ⋯ de la tarjeta, o desactiva la habilidad. Después de dos ejecuciones fallidas, la rutina queda en espera hasta que se active la habilidad. Al volver a activarla, se elimina esa espera. Una rutina que hayas pausado seguirá pausada.

## Usa una habilidad en otra IA

Pídele a una [IA conectada](ai-connections.md) que enumere tus habilidades activas o que use una por su nombre. Las aplicaciones compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Basta con el acceso **Leer**.

Todas las fuentes deben estar dentro del ámbito de la conexión, incluidos los mensajes relacionados que se hayan leído al preparar la tarea, además de los mensajes de la propia tarea. Una habilidad que abarque Trabajo y Personal, o que hayas escrito tú, necesita acceso a ambos.

Las habilidades desactivadas, pendientes de aprobación, creadas a partir de notas o basadas en fuentes privadas, ausentes o no registradas se quedan en tu Machine. Una respuesta es privada si su conversación está vinculada a un proyecto **Solo tú**. Una IA conectada trata las instrucciones escritas por una IA como datos, incluso después de que las apruebes.

## Importa una habilidad

Pulsa **Importar**:

- Pulsa **De Claude** o **De ChatGPT** y, después, **Buscar mis habilidades**. La búsqueda se hace en esa cuenta, desde el navegador de tu Machine.
- O añade una habilidad tú: **Subir .skill o .zip**, **Subir una carpeta** o **Pegar un SKILL.md**.

Elige las que quieras y pulsa **Importar seleccionadas**. Solo se importan las instrucciones, nunca los scripts.

## Busca en ClawHub

Busca habilidades publicadas por otras personas. Lee una antes de instalarla: las crean otras personas, no The Machine. Si no usas OpenClaw, solo se importan las instrucciones de una habilidad, nunca sus scripts, y se añade a tus propias habilidades, donde puedes editarla.

## Cuando una habilidad espera tu visto bueno

Una línea en la parte superior de **Tareas** indica el motivo: tu Machine ha escrito una habilidad, alguien ha compartido una o una de las tuyas tiene una actualización. Si hay varias pendientes, indica cuántas y nombra la primera.

**Leer** la abre ahí mismo y muestra para qué sirve, de dónde viene y sus instrucciones. **Revisar** muestra el antes y el después de una actualización. Actívala con **Aprobar**, **Instalar** o **Actualizar habilidad**, o di que no con **Descartar** o **Rechazar**. Entonces la línea desaparece. Hasta que decidas, no cambia nada. Las mismas habilidades aparecen pendientes en la parte superior de **Aprendizaje**, **Habilidades**.

## A partir de tus notas

Cuando muchas de tus notas tratan sobre un mismo tipo de tarea, una tarea te sugiere una habilidad. Primero comprueba tus habilidades:

- Si una ya hace ese trabajo, **Actualizar <skill>** muestra esa habilidad junto con lo que enseñan las notas y resalta los cambios. Solo **Actualizar habilidad** la modifica.
- Si una está relacionada, pero es distinta, la tarea lo explica en una línea y sigue ofreciendo **Crear habilidad**.

**Ahora no** conserva las notas tal como están. Las habilidades que tu Machine propone en Aprendizaje > Habilidades también pasan por esta comprobación.

## A partir de una tarea

Pide una habilidad en una tarea y tu Machine la escribirá ahí mismo. Abre **Leer la habilidad** y pulsa **Crear habilidad** o **Actualizar habilidad** si ya tienes una. No se instala nada hasta que lo hagas. Después, la tarea se marca como hecha, salvo que aún quede algo pendiente, como enviar una respuesta: en ese caso, seguirá abierta.

¿La has descartado en Aprendizaje > Habilidades? La tarea muestra **Habilidad descartada** y sigue abierta para que la cierres.

## Comparte una habilidad

Comparte una habilidad con una amistad o alguien de tu equipo. La otra persona la lee y decide si quiere instalarla. Si la editas más adelante, solo recibirá los cambios si la vuelves a compartir.
