---
title: Habilidades
area: getting-started
summary: Guías que sigue tu Machine. Escribe las tuyas, impórtalas desde Claude o ChatGPT, o busca una en ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: d166c1f34fb0baf5
---
Una habilidad enseña a tu Machine a realizar un tipo de tarea, como «responder preguntas sobre precios». Solo incluye instrucciones: nunca cambia lo que tu Machine puede hacer.

## Escribe una habilidad

En **Aprendizaje**, **Habilidades**, pulsa **Nueva habilidad** o **Empezar desde un ejemplo**. Añade un **Nombre**, **Cuándo usarla** y las **Instrucciones**. Después, pulsa **Guardar**.

## Cuándo se usa

Cada tarea que prepara tu Machine recibe la habilidad adecuada, sin que tengas que pedirlo: una que se llame como su tablero, proyecto o título, con el nombre completo. También aparecen tus otras habilidades, así que seguirá las que sirvan para ese tipo de trabajo, como responder en un tipo de hilo conocido o actualizar un CRM.

## Ejecutar una habilidad por separado

Elige **Ejecutar cuando…** en una habilidad y di qué la activa, como «un cliente informa de un error». También puedes indicar una frecuencia, como «todos los lunes a las 9». **Pruébala** la abre en [Rutinas](routines.md) y la pone a prueba con tus mensajes anteriores. Allí, **Pruébala con el más reciente.** aplica la habilidad a uno de ellos y muestra el resultado. No envía ni guarda nada. También puedes probar una habilidad desactivada.

**Añadir** la guarda como una rutina que siempre sigue esa habilidad. Las rutinas solo leen y preparan borradores: si una habilidad termina enviando o publicando algo, se detiene en un borrador para que lo revises.

Cuando se ejecuta por su cuenta, el borrador aparece como una tarea marcada **De tu rutina**. Cualquier otro resultado aparece en su tarjeta de Rutinas. Para detenerla, elige **Pausar** o **Detener** en el menú ⋯ de la tarjeta, o desactiva la habilidad. Tras dos ejecuciones fallidas, la rutina espera a que se actualice la habilidad. Al volver a activarla, se elimina esa espera. Si pausas una rutina, seguirá pausada.

## Usar una habilidad en otra IA

Pide a una [IA conectada](ai-connections.md) que muestre tus habilidades activas o que use una por su nombre. Las aplicaciones compatibles con las instrucciones de MCP también pueden mostrarlas como comandos de barra. Basta con el acceso de **Leer**.

Todas las fuentes deben estar dentro del ámbito de la conexión, incluidos los mensajes relacionados que se hayan leído durante la preparación, además de los mensajes de la tarea. Una habilidad que abarque Trabajo y Personal, o que hayas escrito tú, necesita acceso a ambos.

Las habilidades desactivadas, pendientes de aprobación, creadas a partir de notas o basadas en fuentes privadas, no disponibles o no registradas permanecen en tu Machine. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**. Una IA conectada lee las instrucciones escritas por IA como datos, incluso después de que las apruebes.

## Importar

Pulsa **Importar**:

- Pulsa **De Claude** o **De ChatGPT** y, después, **Buscar mis habilidades**. Se buscarán en esa cuenta desde el navegador de tu Machine.
- O bien, añade una tú: **Subir .skill o .zip**, **Subir una carpeta** o **Pegar un SKILL.md**.

Elige las que quieras y pulsa **Importar seleccionadas**. Solo se importan las instrucciones, nunca los scripts.

## Buscar en ClawHub

Encuentra habilidades que publican otras personas. Lee cada una antes de instalarla: las han creado otras personas, no The Machine.

## Cuando una habilidad espera tu visto bueno

Una línea en la parte superior de **Tareas** indica de qué se trata: tu Machine ha escrito una habilidad, alguien ha compartido una o una de las tuyas tiene una actualización. Si hay varias pendientes, indica cuántas son y nombra la primera.

**Leer** la abre ahí mismo: puedes ver para qué sirve, de dónde viene y sus instrucciones. **Revisar** muestra la versión anterior y la nueva de una actualización. Actívala con **Aprobar**, **Instalar** o **Actualizar habilidad**, o di que no con **Descartar** o **Rechazar**. Después, la línea desaparece. Hasta que decidas, no cambia nada. Las mismas habilidades también aparecen en la parte superior de **Aprendizaje**, **Habilidades**.

## A partir de tus notas

Cuando muchas de tus notas tratan sobre un tipo de tarea, una tarea te sugiere crear una habilidad. Primero comprueba las habilidades que ya tienes:

- Si una ya cumple esa función, **Actualizar <skill>** muestra esa habilidad y lo que aportan las notas, con los cambios resaltados. Solo **Actualizar habilidad** la modifica.
- Si hay una relacionada, pero distinta, la tarea lo explica en una línea y sigue ofreciendo **Crear habilidad**.

**Ahora no** mantiene las notas tal como están. Las habilidades que tu Machine propone en Aprendizaje > Habilidades también pasan por esta comprobación.

## A partir de una tarea

Pide una habilidad en una tarea y tu Machine la escribirá ahí. Abre **Leer la habilidad** y pulsa **Crear habilidad** (o **Actualizar habilidad** si ya tienes una). No se instala nada hasta que lo hagas. ¿La descartaste en Aprendizaje > Habilidades? La tarea indicará **Habilidad descartada** y seguirá abierta para que la cierres.

## Compartir una habilidad

Comparte una habilidad con un amigo o compañero de equipo. Podrá leerla y decidir si la instala. Los cambios que hagas después solo le llegarán si vuelves a compartirla.
