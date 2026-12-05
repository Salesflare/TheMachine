---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consulta allí también tus tareas. Si las marcas como hechas en un sitio, también aparecerán como hechas en el otro.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 9f64aef6d942ab94
---
## Traslada tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, igual que las tareas que añades. Si colocas una tarea en **Trabajo - The Machine** o **Personal - The Machine**, irá a esa sección y su tarjeta mostrará **Trabajo y personal**. Las tareas completadas recientemente se conservan como contexto, pero no se convierten en tareas.

Si trasladas una tarea entre esas dos listas, su tarea también se traslada. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponda. Si creaste una tarea a partir de un mensaje de Gmail, incluirá un enlace al mensaje. Si esa conversación ya tiene una tarea abierta de la misma dirección de Gmail, la tarea se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como hecha en Google Tasks, aquí se cierra la tarea correspondiente. **Deshacer** la vuelve a abrir.
- Si vuelves a abrir una tarea en Google Tasks, es posible que aquí también se vuelva a abrir. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si trasladas una tarea a un día posterior, su tarea se pospone hasta ese día. Si la trasladas a hoy o a un día anterior, una tarea pospuesta vuelve a aparecer. Una tarea con la opción Enviar más tarde conserva la hora.
- Si eliminas una de tus tareas en Google Tasks, se rompe el vínculo y la tarea se queda aquí.

## Tus tareas en Google Tasks

Tus tareas de **Para ti** también aparecen en Google Tasks, con su fecha de vencimiento y un enlace a la tarea en las notas: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Si todavía no se sabe a qué área pertenece una tarea, se asigna a Trabajo y se traslada cuando se determina el área.

Cuando pospones una tarea, su copia sigue abierta y se traslada al día en que volverá a aparecer. Si está a la espera de otras personas, en sus notas aparece la línea «A la espera de otras personas» y se traslada al momento de hacer el seguimiento. La fecha de vencimiento de la tarea se conserva como una línea «Vence» en las notas. En **Para ti**, solo se envía lo que añadió tu Machine.

Los mensajes de la tarea se quedan aquí. Si trasladas una copia a otra lista, el vínculo se conserva siempre que las notas lo incluyan.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Google Tasks, también si es una tarea tuya que cierras manualmente. **Deshacer** la vuelve a abrir allí. No se elimina nada de Google Tasks.
- Si eliminas una copia en Google Tasks, su tarea se cierra aquí como No hace falta y puedes usar **Deshacer**.
- Si marcas una tarea como hecha en Google Tasks, su tarea se cierra aquí, igual que las tareas que creaste tú.

Si conectas varias aplicaciones de tareas, como Google Tasks y Todoist, o dos cuentas de Google Tasks, cada una recibe todas tus tareas. Si marcas una tarea como hecha en una aplicación, se cierra aquí y también se cierran sus copias en las demás aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviará a Google Tasks lo que decidas a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks y, después, **Iniciar sesión con Google** y permite el acceso a tus tareas. Google te lo pide directamente, solo cuando añades Google Tasks. La primera vez que inicies sesión con Google no se incluye este permiso. Si lo rechazas, no cambia nada más: Gmail y Calendar siguen conectados como antes. Si ejecutas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Google Tasks y, después, **Detalles** y **Desconectar**. Esto solo revoca el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas que ya se habían importado se quedan aquí y tus listas de Google Tasks no cambian.
