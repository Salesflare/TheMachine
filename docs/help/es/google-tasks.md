---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consulta allí también tus tareas pendientes. Si completas una en cualquiera de las dos, se completa en ambas.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 56311b234b9af683
---
## Trae tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, como una tarea que añadas tú. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa área y su tarjeta muestra **Trabajo y personal**. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, también se mueve la tarea pendiente correspondiente. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas. **Actividad** muestra cuántas tareas pendientes se han importado cuando termina la importación. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponda. Si creas una tarea desde un mensaje de Gmail, incluye un enlace al mensaje. Si esa conversación ya tiene una tarea pendiente abierta de la misma dirección de Gmail, la tarea se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como completada en Google Tasks, se cierra aquí. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Google Tasks, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se recupera la tarea pendiente pospuesta. Una tarea pendiente con la opción Enviar más tarde conserva la hora.
- Si eliminas una de tus tareas en Google Tasks, se rompe el vínculo y la tarea pendiente permanece aquí.

## Tus tareas pendientes en Google Tasks

Tus tareas pendientes abiertas también aparecen en Google Tasks, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea pendiente en las notas de la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Una tarea pendiente cuyo área aún no está clara se asigna a Trabajo y se mueve cuando se determina el área.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve. Cuando está a la espera de otras personas, su copia incluye una línea «A la espera de otras personas» en las notas y se mueve al momento de volver a hacer seguimiento. La fecha de vencimiento de la tarea pendiente se mantiene como una línea «Vence» en las notas. En **Para ti**, solo aparece lo que haya añadido tu Machine.

Si una tarea pendiente parece completada, se marca como tal en Google Tasks y vuelve a abrirse si reaparece. Si cambias el título aquí, también se actualiza en su copia, salvo que hayas cambiado el título en Google Tasks desde entonces: en ese caso, prevalece el tuyo.

Los mensajes de la tarea pendiente se quedan aquí. Si mueves una copia a otra lista, el vínculo se mantiene siempre que las notas conserven ese vínculo.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Google Tasks, incluidas las tareas que hayas creado tú y cierres personalmente. **Deshacer** vuelve a abrirla allí. No se elimina nada en Google Tasks.
- Si eliminas una copia en Google Tasks, su tarea pendiente se cierra aquí como No hace falta y puedes **Deshacer** la acción.
- Si marcas una tarea como completada en Google Tasks, su tarea pendiente se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Google Tasks y Todoist, o dos cuentas de Google Tasks), cada una recibe todas las tareas pendientes. Si completas una en una aplicación, la tarea pendiente se cierra aquí y también sus copias en las demás aplicaciones.

Para detenerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Google Tasks las tareas que decidas enviar a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks y, después, **Sign in with Google** y permite el acceso a tus tareas. Google te lo pide directamente, solo cuando añades Google Tasks. La primera vez que inicias sesión en Google no se incluye este permiso. Si dices que no, nada más cambia: Gmail y Calendar siguen conectados como antes. Si ejecutas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Google Tasks y selecciona **Detalles** y **Desconectar**. Esto elimina únicamente el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Google Tasks no cambian.
