---
title: Microsoft To Do
area: connections
summary: Importa tus tareas abiertas de Microsoft To Do a The Machine y consulta allí también tus tareas. Si completas una en cualquiera de las dos, se completa en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 1ad6df7af223a3bb
---
## Mueve tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas antes. Se importan con sus títulos y fechas de vencimiento. Las listas compartidas quedan excluidas. Cada tarea se asigna a Trabajo o Personal según el tema, igual que las tareas que añades. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa área. Las tareas completadas recientemente se conservan como contexto y no se convierten en tareas.

Si mueves una tarea entre esas dos listas, la tarea correspondiente también se mueve. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias rondas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas se han importado. Después, se importan las tareas nuevas y las que vencen hoy o están vencidas desde hace poco, cuando son relevantes. Los correos marcados llevan a Outlook. Si la misma conversación ya tiene una tarea abierta de tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como Hecho en Microsoft To Do, aquí se cierra la tarea. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si mueves una tarea a un día posterior, su tarea se pospone hasta entonces. Si la mueves a hoy o a un día anterior, se recupera la tarea pospuesta. Las tareas con Enviar más tarde mantienen la hora programada.
- Si eliminas una de tus tareas en Microsoft To Do, se rompe el vínculo y la tarea se mantiene aquí.

## Tus tareas en Microsoft To Do

Tus tareas abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea original: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre a estas listas. Las tareas cuyo ámbito aún no está claro se asignan a Trabajo y se mueven cuando se determina su ámbito.

Los mensajes de la tarea se quedan aquí. Una lista llamada **The Machine** que ya existía pasa a llamarse **Trabajo - The Machine**, y conserva sus tareas.

Microsoft To Do no puede recibir órdenes de otras apps, así que las copias que requieren tu atención se marcan como importantes y las que están en espera o pospuestas, no. Ordena una lista por importancia para verlas arriba. Si cambias la importancia manualmente, se mantiene hasta que se mueva la tarea.

Cuando pospones una tarea, su copia sigue abierta y pasa al día en que vuelve. Cuando está en espera de otras personas, su copia recibe la categoría **En espera** y pasa al día en que toca hacer seguimiento. La fecha límite original se mantiene en la tarea de The Machine. Tus notas se conservan tal como las escribiste.

Una copia retenida para una notificación programada sigue abierta y pasa a esa fecha hasta que se cierre la tarea o termine la retención. Si no, una tarea que parece completada se marca como hecha en Microsoft To Do y vuelve a abrirse si reaparece. Si cambias aquí el título de una tarea, también cambia el de su copia, a menos que hayas cambiado el título en Microsoft To Do desde entonces. En ese caso, prevalece el título de Microsoft To Do.

Si una de estas listas está compartida, no se envían copias a ella. Si mueves una copia a otra de tus listas no compartidas, se conserva el vínculo. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Marcar una tarea aquí como Hecho o No hace falta la completa en Microsoft To Do, incluidas tus propias tareas cuando las cierras tú. **Deshacer** la vuelve a abrir allí. Tus propias tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede mover tareas entre listas, así que, si una copia cambia de área, se crea otra en la lista correspondiente y se elimina la anterior. Las copias a las que hayas añadido notas, un recordatorio o un archivo se quedan donde están.
- Si eliminas una copia en Microsoft To Do, aquí se cierra su tarea como No hace falta. Puedes usar **Deshacer** para recuperarla.
- Si marcas una tarea como Hecho en Microsoft To Do, aquí se cierra, igual que ocurre con tus propias tareas.

Si tienes conectadas varias apps de tareas, como Microsoft To Do y Todoist o dos cuentas de Microsoft To Do, todas reciben cada tarea. Si completas una en una app, aquí se cierra la tarea y también sus copias en las demás apps.

Para evitarlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviará a Microsoft To Do lo que decidas a partir de ese momento.

## Conecta la app

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do y, después, **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, del trabajo o del centro educativo. No te pregunta si es Trabajo o Personal: su tarjeta muestra **Trabajo y personal**. En una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si gestionas The Machine por tu cuenta, vincúlala primero a tu cuenta.

## Desconecta la app

En **Conexiones**, abre Microsoft To Do y selecciona **Detalles** y **Desconectar**. En una Machine alojada, selecciona **Quitar** en la página de configuración. Las tareas que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
