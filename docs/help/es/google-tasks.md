---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consulta también allí tus tareas pendientes. Si completas una en cualquiera de las dos, se completa en ambas.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1f99fc56da4a1429
---
## Trae tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según de qué trate, igual que una tarea que añadas. Una tarea que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asigna a esa categoría y su tarjeta muestra **Trabajo y personal**. Las tareas completadas hace poco se conservan como contexto, pero no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, también se mueve la tarea pendiente correspondiente. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varios ciclos en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas pendientes se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, según corresponda. Si creaste una tarea a partir de un mensaje de Gmail, se incluye un enlace al mensaje. Si esa conversación ya tiene una tarea pendiente abierta de la misma dirección de Gmail, la tarea se añade a ella.

## Qué se mantiene sincronizado

- Si completas una tarea en Google Tasks, se cierra aquí la tarea pendiente correspondiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Google Tasks, también puede volver a abrirse aquí la tarea pendiente correspondiente. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se recupera la tarea pendiente pospuesta. Una tarea pendiente con la opción **Enviar más tarde** conserva su hora.
- Si eliminas una de tus tareas en Google Tasks, se interrumpe el vínculo y la tarea pendiente se conserva aquí.

## Tus tareas pendientes en Google Tasks

Tus tareas pendientes abiertas también aparecen en Google Tasks, incluidas las pospuestas y las que están esperando, con su fecha de vencimiento y un enlace a la tarea pendiente en las notas de la tarea: las personales, en una lista llamada **Personal - The Machine**, y las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Una tarea pendiente cuya categoría aún no está clara se asigna a Trabajo y se mueve cuando se determina su categoría.

Las copias aparecen en el mismo orden que tus tareas pendientes en The Machine: primero las que requieren tu atención, luego las que están esperando y, por último, las pospuestas, cada una con la fecha en que vuelve a aparecer. Si arrastras una copia a otro lugar, se queda allí hasta que cambie el orden en The Machine.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Cuando está esperando a otras personas, su copia se mueve al momento de hacer seguimiento. La fecha límite original se conserva en la tarea pendiente de The Machine. En las notas de la copia hay una línea **Abrir en The Machine**, además de cualquier otra cosa que hayas añadido.

En Google Tasks, las tareas pendientes que parecen completadas aparecen marcadas. Si vuelven a aparecer, se abren de nuevo. Si cambias aquí el título, también se actualiza en la copia, a menos que hayas cambiado el título en Google Tasks desde entonces. En ese caso, prevalece el tuyo.

Los mensajes de la tarea pendiente se mantienen aquí. Si mueves una copia a otra lista, el vínculo se conserva siempre que las notas sigan incluyéndolo.

- Si marcas una tarea como completada o como **No hace falta** aquí, se completa en Google Tasks, también si es una tarea tuya que cierras. **Deshacer** la vuelve a abrir allí. No se elimina nada en Google Tasks.
- Si eliminas una copia en Google Tasks, la tarea pendiente correspondiente se cierra aquí como **No hace falta**, y puedes usar **Deshacer**.
- Si completas una tarea en Google Tasks, se cierra aquí la tarea pendiente correspondiente, igual que con tus propias tareas.

Si conectas varias aplicaciones de tareas (Google Tasks y Todoist, o dos cuentas de Google Tasks), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, se cierra aquí la tarea pendiente y también sus copias en las demás aplicaciones.

Para dejar de hacerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas se seguirán importando. Cuando vuelvas a activarlo, solo se enviará a Google Tasks lo que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks y, después, **Iniciar sesión con Google** y permite el acceso a tus tareas. Google solo te pide este permiso cuando añades Google Tasks. No se incluye la primera vez que inicias sesión con Google. Si dices que no, no cambia nada más: Gmail y Calendar siguen conectados como antes. Si ejecutas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctala

En **Conexiones**, abre Google Tasks y, después, **Detalles** y **Desconectar**. Esto solo quita el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas pendientes que ya se importaron se conservan aquí y tus listas de Google Tasks siguen igual.
