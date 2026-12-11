---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consúltalas allí también. Si las completas en una aplicación, aparecerán como completadas en las dos.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: a959c08df30d0958
---
## Mueve tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añadas. Si colocas una tarea en **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área y su tarjeta muestra **Trabajo y personal**. Las tareas completadas recientemente se conservan como referencia, pero no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, también se mueve la tarea pendiente correspondiente. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varios intentos en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas pendientes se han añadido. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponde. Si creas una tarea a partir de un mensaje de Gmail, se enlaza con ese mensaje. Si esa conversación ya tiene una tarea pendiente abierta de la misma dirección de Gmail, la tarea se añade a ella.

## Qué se sincroniza

- Si completas una tarea en Google Tasks, se cierra aquí la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Google Tasks, puede volver a abrirse aquí la tarea pendiente. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se recupera la tarea pendiente pospuesta. Una tarea pendiente con un Enviar más tarde conserva su hora.
- Si eliminas una de tus tareas en Google Tasks, se rompe el enlace y la tarea pendiente se queda aquí.

## Tus tareas pendientes en Google Tasks

Tus tareas pendientes abiertas también aparecen en Google Tasks, incluidas las pospuestas y las que están a la espera de alguien, con su fecha de vencimiento y un enlace a la tarea pendiente en The Machine, en las notas de la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre a estas listas. Si todavía no se sabe a qué área pertenece una tarea pendiente, se asigna a Trabajo y se mueve cuando se determina el área.

Las copias mantienen el mismo orden que tus tareas pendientes en The Machine: primero las que requieren tu atención, después las que están a la espera de alguien y, por último, las pospuestas, cada una con la fecha en que vuelve. Si arrastras una a otro lugar, se queda allí hasta que cambie el orden en The Machine.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve. Si está a la espera de otras personas, su copia se mueve a la fecha en que toca hacer seguimiento. La fecha límite original se conserva en la tarea pendiente de The Machine. Las notas de una copia incluyen una línea **Abrir en The Machine**, además de lo que hayas añadido.

Si una copia está retenida por una notificación programada, sigue abierta y conserva esa fecha hasta que se cierre la tarea pendiente o termine la retención. En los demás casos, una tarea pendiente que parece completada se marca como tal en Google Tasks y vuelve a abrirse si regresa. Si cambias el título aquí, también se actualiza en la copia, a menos que hayas cambiado el título en Google Tasks desde entonces: en ese caso, prevalece el tuyo.

Los mensajes de la tarea pendiente se quedan aquí. Si mueves una copia a otra lista, se conserva el enlace, siempre que las notas sigan incluyéndolo.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Google Tasks, también si la creaste tú y la cierras. **Deshacer** la vuelve a abrir allí. No se elimina nada en Google Tasks.
- Si eliminas una copia en Google Tasks, la tarea pendiente se cierra aquí como No hace falta, y puedes usar **Deshacer**.
- Si completas una tarea en Google Tasks, se cierra aquí la tarea pendiente, igual que con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Google Tasks y Todoist, o dos cuentas de Google Tasks), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, se cierra aquí la tarea pendiente y también sus copias en las otras aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Google Tasks las tareas que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks, pulsa **Sign in with Google** y permite el acceso a tus tareas. Google solo te lo pide cuando añades Google Tasks. La primera vez que inicies sesión en Google, no se incluye este permiso. Si lo rechazas, no cambia nada más: Gmail y Calendar siguen conectados como antes. Si ejecutas The Machine por tu cuenta, primero vincúlala con tu cuenta.

## Desconéctala

En **Conexiones**, abre Google Tasks y pulsa **Detalles** y **Desconectar**. Esto solo revoca el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas pendientes que ya se importaron se quedan aquí y tus listas de Google Tasks siguen igual.
