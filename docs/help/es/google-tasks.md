---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consúltalas también allí. Si las completas en un sitio, quedan completadas en los dos.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b095632d297baaa2
---
## Mover tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas, con sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, igual que las tareas que añades. Si añades una tarea a **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área y su tarjeta muestra **Trabajo y personal**. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas.

Si mueves una tarea entre esas dos listas, su tarea correspondiente también se mueve. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden necesitar varias pasadas. Cuando termine la importación, **Actividad** muestra cuántas tareas se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponda. Si creaste una tarea a partir de un mensaje de Gmail, incluye un enlace a ese mensaje. Si esa conversación ya tiene una tarea abierta de la misma dirección de Gmail, se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como completada en Google Tasks, aquí se cierra la tarea correspondiente. **Deshacer** la vuelve a abrir.
- Si vuelves a abrir una tarea en Google Tasks, aquí también puede volver a abrirse. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea correspondiente se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se vuelve a mostrar la tarea pospuesta. Las tareas con un Enviar más tarde mantienen la hora programada.
- Si eliminas una de tus tareas en Google Tasks, se rompe el enlace y la tarea correspondiente se queda aquí.

## Tus tareas en Google Tasks

Tus tareas abiertas también aparecen en Google Tasks, incluidas las pospuestas y las que están a la espera, con su fecha de vencimiento y un enlace a la tarea correspondiente en las notas: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre a estas listas. Las tareas cuya área aún no está clara se asignan a Trabajo y se mueven cuando se determina el área.

Las copias mantienen el mismo orden que tus tareas en The Machine: primero las que requieren tu atención, después las que están a la espera y, por último, las pospuestas, cada una con la fecha en que vuelve a aparecer. Si arrastras una copia a otro sitio, se queda allí hasta que cambie el orden en The Machine.

Cuando pospones una tarea, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Cuando queda a la espera de otras personas, en sus notas aparece una línea «A la espera de otras personas» y se mueve a la fecha en que toca hacer seguimiento. La fecha de vencimiento de la tarea se mantiene en las notas como una línea «Vence». En **Para ti**, solo aparece lo que haya añadido tu Machine.

Si una tarea parece completada, se marca como tal en Google Tasks y vuelve a abrirse si reaparece. Si cambias aquí el título, también se actualiza en la copia, a menos que hayas cambiado el título en Google Tasks desde entonces. En ese caso, se conserva el título de Google Tasks.

Los mensajes de la tarea se quedan aquí. Si mueves una copia a otra lista, el enlace se conserva siempre que sus notas sigan incluyéndolo.

- Si marcas una tarea como **Hecho** o **No hace falta** aquí, se completa en Google Tasks, también cuando cierras tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada de Google Tasks.
- Si eliminas una copia en Google Tasks, aquí se cierra la tarea correspondiente como **No hace falta**, y puedes usar **Deshacer**.
- Si completas una tarea en Google Tasks, aquí también se cierra la tarea correspondiente, igual que con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas, como Google Tasks y Todoist o dos cuentas de Google Tasks, cada una recibe todas tus tareas. Si completas una tarea en una aplicación, se cierra aquí y también en las copias de las demás aplicaciones.

Para dejar de hacerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Las tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Google Tasks las tareas que decidas a partir de ese momento.

## Conectar

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks, pulsa **Iniciar sesión con Google** y permite el acceso a tus tareas. Google solo te lo pide cuando añades Google Tasks. La primera vez que inicias sesión con Google no se incluye este permiso. Si no lo permites, no cambia nada más: Gmail y Calendar siguen conectados como hasta ahora. Si ejecutas The Machine por tu cuenta, vincúlala primero a tu cuenta.

## Desconectar

En **Conexiones**, abre Google Tasks y selecciona **Detalles** y **Desconectar**. Esto solo elimina el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas que ya se hayan importado se quedan aquí y tus listas de Google Tasks no cambian.
