---
title: Microsoft To Do
area: connections
summary: Trae tus tareas abiertas de Microsoft To Do a The Machine y consulta también allí tus tareas pendientes. Si las completas en una app, también aparecerán como completadas en la otra.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9e501138245af7ea
---
## Pasa tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas antes. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añadas. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa área. Las tareas completadas hace poco se conservan como contexto, pero no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, también se mueve su tarea pendiente. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden necesitar varios intentos. Cuando termine la importación, en **Actividad** verás cuántas tareas pendientes se han importado. Después, se importarán las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, según corresponda. Los correos marcados enlazan con Outlook. Si ya hay una tarea pendiente abierta para esa conversación en tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se mantiene sincronizado

- Si completas una tarea en Microsoft To Do, se cierra aquí. **Deshacer** la restaura.
- Si vuelves a abrir una tarea en Microsoft To Do, puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si pasas una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la pasas a hoy o a una fecha anterior, se reactiva. Las tareas pendientes con la opción Enviar más tarde conservan la hora.
- Si eliminas una de tus tareas en Microsoft To Do, se rompe el vínculo, pero la tarea pendiente se queda aquí.

## Tus tareas pendientes en Microsoft To Do

Tus tareas pendientes abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea pendiente. Las personales aparecen en una lista llamada **Personal - The Machine** y las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre. Las tareas pendientes cuya área aún no está clara se asignan a Trabajo y se mueven cuando se determina el área.

Los mensajes de la tarea pendiente se quedan aquí. Si ya tenías una lista llamada **The Machine**, pasa a llamarse **Trabajo - The Machine** y conserva sus tareas.

Microsoft To Do no puede recibir la prioridad de otras apps, así que las copias que requieren tu atención se marcan como importantes, y las que están en espera o pospuestas no. Ordena una lista por importancia para verlas arriba. Si cambias la importancia manualmente, se mantiene así hasta que se mueva la tarea pendiente.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve. Cuando está en espera de otras personas, su copia recibe la categoría **En espera** y se mueve al día en que toca hacer seguimiento. La fecha límite original se conserva en la tarea pendiente de The Machine. Tus notas se mantienen tal como las escribiste.

Si mueves una copia a un día posterior, la tarea pendiente y sus otras copias también se mueven. Una fecha que haya puesto The Machine nunca cuenta como una nueva posposición.

Una copia retenida para una notificación programada sigue abierta y adopta esa fecha hasta que se cierre su tarea pendiente o termine la retención. En los demás casos, si una tarea pendiente parece completada, se marca como completada en Microsoft To Do y vuelve a abrirse si reaparece. Si cambias el título aquí, también cambia el de su copia, salvo que hayas cambiado el título en Microsoft To Do desde entonces. En ese caso, se conserva el tuyo.

Si una de estas listas está compartida, no se envían copias a ella. Si mueves una copia a otra de tus listas privadas, el vínculo se mantiene. Si mueves una tarea a una lista compartida, o compartes su lista, tu Machine deja de modificarla.

- Si la marcas como Hecho o No hace falta aquí, la tarea se completa en Microsoft To Do, incluidas tus propias tareas cuando las cierras tú. **Deshacer** vuelve a abrirla allí. Tus propias tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede mover una tarea entre listas, así que, cuando una copia cambia de área, se crea otra en la lista correspondiente y se elimina la anterior. Una copia a la que hayas añadido notas, un recordatorio o un archivo se queda donde está.
- Si eliminas una copia en Microsoft To Do, su tarea pendiente se cierra aquí como No hace falta, con la opción **Deshacer**.
- Si completas una tarea en Microsoft To Do, su tarea pendiente se cierra aquí, igual que ocurre con tus propias tareas.

Si conectas varias apps de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas pendientes. Si completas una en una app, la tarea pendiente se cierra aquí y también se cierran sus copias en las demás apps.

Para que esto deje de ocurrir, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Microsoft To Do las tareas que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do y selecciona **Iniciar sesión con Microsoft**. Después, permite el acceso. Puedes usar una cuenta personal, de trabajo o de estudios. No te pregunta si quieres Trabajo o Personal: su tarjeta muestra **Trabajo y personal**. En una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si gestionas The Machine por tu cuenta, primero vincúlala con tu cuenta.

## Quítala

En **Conexiones**, abre Microsoft To Do y selecciona **Detalles** y **Desconectar**. En una Machine alojada, selecciona **Quitar** en la página de configuración. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
