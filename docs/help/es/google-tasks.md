---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consulta allí también tus tareas. Si marcas una como hecha en cualquiera de las dos, aparecerá como hecha en ambas.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## Mueve tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas, con sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, como las tareas que añades. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a ese ámbito y su tarjeta muestra **Trabajo y personal**. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas.

Si mueves una tarea entre esas dos listas, su tarea correspondiente también se mueve. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas se han añadido. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, según corresponda. Las tareas que crees desde un mensaje de Gmail enlazan con él. Si esa conversación ya tiene una tarea abierta de la misma dirección de Gmail, la nueva tarea se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como hecha en Google Tasks, aquí se cierra la tarea correspondiente. **Deshacer** la vuelve a abrir.
- Si vuelves a abrir una tarea en Google Tasks, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si eliminas una de tus tareas en Google Tasks, se rompe el enlace y la tarea permanece aquí.

## Tus tareas en Google Tasks

Tus tareas de **Para ti** también aparecen en Google Tasks, con su fecha de vencimiento y un enlace a la tarea en las notas de la tarea de Google Tasks: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Las tareas cuyo ámbito aún no está claro se asignan a Trabajo y se mueven cuando se sabe cuál es.

Los mensajes de la tarea siguen aquí. Si mueves una copia a otra lista, el enlace se conserva siempre que las notas mantengan ese enlace.

- Si aquí marcas una tarea como Hecha o No hace falta, se completa en Google Tasks, incluidas las tareas que creaste tú y que cierras personalmente. **Deshacer** vuelve a abrirla allí. No se elimina nada de Google Tasks.
- Si eliminas una copia en Google Tasks, la tarea correspondiente se cierra aquí como No hace falta. Puedes usar **Deshacer** para recuperarla.
- Si marcas una tarea como hecha en Google Tasks, la tarea correspondiente se cierra aquí, igual que las tareas que creaste tú.

Si tienes conectadas varias aplicaciones de tareas (Google Tasks y Todoist, o dos cuentas de Google Tasks), todas reciben cada tarea. Si completas una tarea en una aplicación, se cierra aquí y también en las otras aplicaciones.

Para dejar de hacerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Las tareas seguirán importándose. Si vuelves a activar la opción, solo se enviará a Google Tasks lo que decidas a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks y, después, **Iniciar sesión con Google** y permite el acceso a tus tareas. Google te lo pide por separado y solo cuando añades Google Tasks. No se incluye en tu primer inicio de sesión en Google. Si dices que no, no cambia nada más: Gmail y Calendar siguen conectados como estaban. Si usas The Machine por tu cuenta, vincúlala primero a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Google Tasks y, después, **Detalles** y **Desconectar**. Esto solo revoca el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas que ya se habían importado permanecen aquí y tus listas de Google Tasks no cambian.
