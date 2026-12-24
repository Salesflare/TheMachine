---
title: Google Tasks
area: connections
summary: Trae tus tareas abiertas de Google Tasks a The Machine y consúltalas también allí. Si las marcas como hechas en una app, también aparecen como hechas en la otra.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 67d671646ed82eba
---
## Pasa tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Cada tarea se asigna a Trabajo o Personal según el tema, igual que las tareas que añades. Si pones una tarea en **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área y su tarjeta muestra **Trabajo y personal**. Las tareas completadas hace poco se conservan como contexto, pero no se convierten en tareas.

Si mueves una tarea entre esas dos listas, también se mueve su tarea correspondiente. Google Tasks nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varios intentos en importarse. **Actividad** muestra cuántas tareas se han importado cuando termina el proceso. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando sea necesario. Si creaste una tarea desde un mensaje de Gmail, incluye un enlace al mensaje. Si esa conversación ya tiene una tarea abierta de la misma dirección de Gmail, la tarea se añade a ella.

## Qué se mantiene sincronizado

- Si marcas una tarea como hecha en Google Tasks, se cierra aquí. **Deshacer** la vuelve a abrir.
- Si vuelves a abrir una tarea en Google Tasks, puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea correspondiente se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se vuelve a mostrar la tarea pospuesta. Las tareas con un Enviar más tarde conservan la hora.
- Si eliminas una de tus tareas en Google Tasks, se rompe el vínculo y la tarea se queda aquí.

## Tus tareas en Google Tasks

Tus tareas abiertas también aparecen en Google Tasks, incluidas las pospuestas y las que están en espera. Incluyen su fecha de vencimiento y un enlace a la tarea en The Machine, en las notas de la tarea: las personales aparecen en una lista llamada **Personal - The Machine** y las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Si todavía no se sabe a qué área pertenece una tarea, se asigna a Trabajo y se mueve cuando se determina el área.

Las copias mantienen el mismo orden que tus tareas en The Machine: primero, las que requieren tu atención; después, las que están en espera; y, por último, las pospuestas, cada una con la fecha en que vuelve a aparecer. Si arrastras una a otro sitio, se queda allí hasta que cambie el orden en The Machine.

Cuando pospones una tarea, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Si está en espera de otras personas, su copia se mueve al momento en que toca hacer seguimiento. La fecha límite original se mantiene en la tarea de The Machine. Las notas de una copia incluyen una línea de **Abrir en The Machine**, junto a cualquier otra nota que hayas añadido.

Google Tasks solo conserva el día. Si mueves una copia a un día posterior, la tarea también se mueve, junto con sus otras copias. Una fecha asignada por The Machine nunca cuenta como una nueva posposición.

Una copia retenida para una notificación programada sigue abierta y conserva esa fecha hasta que se cierre la tarea o termine la retención. En los demás casos, una tarea que parece hecha se marca como completada en Google Tasks y vuelve a abrirse si reaparece. Si cambias el título aquí, también se actualiza en su copia, salvo que hayas cambiado el título en Google Tasks desde entonces. En ese caso, prevalece el tuyo.

Los mensajes de la tarea se quedan aquí. Si mueves una copia a otra lista, se conserva el vínculo siempre que las notas sigan incluyendo ese enlace.

- Si marcas una tarea como hecha o como No hace falta aquí, se completa en Google Tasks, incluidas las tareas que creaste tú y cierras manualmente. **Deshacer** la vuelve a abrir allí. No se elimina nada en Google Tasks.
- Si eliminas una copia en Google Tasks, su tarea se cierra aquí como No hace falta, con **Deshacer**.
- Si marcas una tarea como hecha en Google Tasks, se cierra aquí, igual que las tareas que creaste tú.

Si conectas varias apps de tareas, como Google Tasks y Todoist, o dos cuentas de Google Tasks, cada una recibe todas tus tareas. Si completas una tarea en una app, se cierra aquí y también se cierran sus copias en las demás apps.

Para evitarlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Google Tasks las tareas que decidas a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Google Tasks, pulsa **Iniciar sesión con Google** y permite el acceso a tus tareas. Google solo te lo pide por su cuenta cuando añades Google Tasks. La primera vez que inicies sesión en Google, no se incluye este permiso. Si dices que no, no cambia nada más: Gmail y Calendar siguen conectados como antes. Si ejecutas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Google Tasks y pulsa **Detalles** y **Desconectar**. Esto solo revoca el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas que ya se hayan importado se quedan aquí y tus listas de Google Tasks no cambian.
