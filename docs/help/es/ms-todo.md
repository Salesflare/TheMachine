---
title: Microsoft To Do
area: connections
summary: Importa tus tareas abiertas de Microsoft To Do a The Machine y consulta también tus tareas pendientes allí. Si completas una tarea en una de las dos, queda completada en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 59997092f0868d94
---
## Mueve tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas antes. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según el tema, igual que las tareas que añades. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa categoría. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, también se mueve su tarea pendiente. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas pendientes se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponda. Los correos marcados con una bandera incluyen un enlace a Outlook. Si ya hay una tarea pendiente abierta de esa misma conversación en tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como completada en Microsoft To Do, aquí se cierra la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea pendiente se pospone hasta ese día. Si la mueves a hoy o a un día anterior, se recupera la tarea pendiente pospuesta. Las tareas pendientes con la opción Enviar más tarde conservan la hora.
- Si eliminas una de tus tareas en Microsoft To Do, se desvincula y la tarea pendiente se queda aquí.

## Tus tareas pendientes en Microsoft To Do

Tus tareas pendientes abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea pendiente: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Las tareas pendientes cuya categoría aún no está clara se asignan a Trabajo y se mueven cuando se determina la categoría.

Los mensajes de la tarea pendiente se quedan aquí. Si ya había una lista llamada **The Machine**, pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

Microsoft To Do no puede respetar el orden de otras aplicaciones. Por eso, las copias que requieren tu atención se marcan como importantes, y las que están en espera o pospuestas no. Ordena una lista por importancia para verlas arriba. Si cambias la importancia manualmente, se mantiene así hasta que se mueva la tarea pendiente.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve a estar activa. Si está a la espera de otras personas, su copia recibe la categoría **En espera** y se mueve al momento en que toca hacer seguimiento. La fecha límite original se conserva en la tarea pendiente de The Machine. Tus notas se mantienen tal como las escribiste.

Si mueves una copia manualmente a un día posterior, la tarea pendiente también se mueve, junto con sus otras copias. Una fecha asignada por The Machine nunca cuenta como una nueva posposición.

Si una copia está en espera de una notificación programada, sigue abierta y conserva esa fecha hasta que se cierre la tarea pendiente o termine la espera. En los demás casos, si una tarea pendiente parece completada, se marca como completada en Microsoft To Do y vuelve a abrirse si se reactiva. Si cambias el título aquí, también cambia en su copia, a menos que hayas cambiado el título en Microsoft To Do desde entonces. En ese caso, prevalece el tuyo.

Si una de estas listas está compartida, no se envían copias a ella. Si mueves una copia a otra de tus listas no compartidas, se mantiene el vínculo. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si aquí marcas una tarea como Hecho o No hace falta, se completa en Microsoft To Do. Esto también se aplica a tus propias tareas cuando las cierras tú. **Deshacer** vuelve a abrirla allí. Tus propias tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede mover una tarea entre listas, así que, si una copia cambia de categoría, se crea de nuevo en la otra lista y se elimina la copia anterior. Si has añadido notas, un recordatorio o un archivo a una copia, se queda donde está.
- Si eliminas una copia en Microsoft To Do, su tarea pendiente se cierra aquí como No hace falta, con la opción **Deshacer**.
- Si marcas una tarea como completada en Microsoft To Do, su tarea pendiente se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, se cierra aquí y también se cierran sus copias en las demás aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviará a Microsoft To Do lo que decidas a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do, pulsa **Sign in with Microsoft** y autoriza el acceso. Puedes usar una cuenta personal, del trabajo o de un centro educativo. No te pregunta si es para Trabajo o Personal: en su tarjeta aparece **Trabajo y personal**. Si usas una Machine alojada, también puedes encontrarlo en **Más fuentes**, en la página de configuración. Si gestionas The Machine por tu cuenta, primero tienes que vincularla a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Microsoft To Do y pulsa **Detalles** y **Desconectar**. Si usas una Machine alojada, **Quitar ↗** abre la página de configuración: pulsa **Quitar** allí. Las tareas pendientes ya importadas se quedan aquí y tus listas de Microsoft To Do no cambian.
