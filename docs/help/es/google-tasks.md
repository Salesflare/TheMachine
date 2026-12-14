---
title: Google Tasks
area: connections
summary: Añade tus tareas abiertas de Google Tasks a The Machine y consúltalas allí también. Si completas una en cualquiera de las dos, se completa en ambas.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 2a81cd677571f29e
---
## Traslada tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añades. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa área y su tarjeta muestra **Trabajo y personal**. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, su tarea pendiente también se mueve. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas en importarse. **Actividad** muestra cuántas tareas pendientes se han importado cuando termina la importación. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponde. Si creaste una tarea desde un mensaje de Gmail, incluye un enlace a ese mensaje. Si esa conversación ya tiene una tarea pendiente abierta de la misma dirección de Gmail, la tarea se añade a ella.

## Qué se sincroniza

- Si completas una tarea en Google Tasks, se cierra aquí. **Deshacer** la vuelve a abrir.
- Si vuelves a abrir una tarea en Google Tasks, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se vuelve a mostrar si estaba pospuesta. Las tareas pendientes con **Enviar más tarde** conservan la hora.
- Si eliminas una de tus tareas en Google Tasks, se desvincula y la tarea pendiente se queda aquí.

## Tus tareas pendientes en Google Tasks

Tus tareas pendientes abiertas también aparecen en Google Tasks, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea pendiente en The Machine, en las notas de la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Si todavía no se sabe a qué área pertenece una tarea pendiente, se asigna a Trabajo y se mueve cuando se determina el área.

Las copias mantienen el mismo orden que tus tareas pendientes en The Machine: primero, las que requieren tu atención; después, las que están en espera; y, por último, las pospuestas, cada una con la fecha en que vuelve a aparecer. Si arrastras una a otro lugar, se queda ahí hasta que cambie el orden en The Machine.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Si está en espera de otras personas, su copia se mueve al momento de hacer el seguimiento. La fecha límite original se conserva en la tarea pendiente de The Machine. Las notas de la copia incluyen una línea de **Abrir en The Machine**, además de cualquier otra cosa que hayas añadido.

Google Tasks solo conserva el día. Si mueves una copia a un día posterior, la tarea pendiente también se mueve, junto con sus otras copias. Una fecha asignada por The Machine nunca cuenta como una nueva posposición.

Una copia retenida para una notificación programada sigue abierta y tiene esa fecha hasta que se cierre la tarea pendiente o termine la retención. En los demás casos, una tarea pendiente que parece completada se marca como hecha en Google Tasks y vuelve a abrirse si reaparece. Si cambias el título aquí, también se actualiza en la copia, a menos que hayas cambiado el título en Google Tasks desde entonces. En ese caso, prevalece tu título.

El contenido de los mensajes de la tarea pendiente se mantiene aquí. Si mueves una copia a otra lista, el enlace se conserva siempre que sus notas sigan incluyéndolo.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Google Tasks, incluso si es una tarea tuya que cierras manualmente. **Deshacer** la vuelve a abrir allí. No se elimina nada en Google Tasks.
- Si eliminas una copia en Google Tasks, la tarea pendiente se cierra aquí como No hace falta, con **Deshacer**.
- Si completas una tarea en Google Tasks, su tarea pendiente se cierra aquí, igual que ocurre con tus propias tareas.

Si conectas varias aplicaciones de tareas, como Google Tasks y Todoist o dos cuentas de Google Tasks, cada una recibe todas tus tareas pendientes. Si completas una tarea en una aplicación, la tarea pendiente se cierra aquí y también sus copias en las demás aplicaciones.

Para detenerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Google Tasks las tareas que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks y, después, **Iniciar sesión con Google** y permite el acceso a tus tareas. Google te lo pide directamente, solo cuando añades Google Tasks. La primera vez que inicias sesión en Google, no se incluye este permiso. Si lo rechazas, no cambia nada más: Gmail y Calendar siguen conectados como antes. Si ejecutas The Machine por tu cuenta, primero vincúlala con tu cuenta.

## Desconéctala

En **Conexiones**, abre Google Tasks y selecciona **Detalles** y **Desconectar**. Esto solo elimina el acceso a tus tareas. Gmail y Calendar siguen conectados. Las tareas pendientes que ya se habían importado se quedan aquí y tus listas de Google Tasks no cambian.
