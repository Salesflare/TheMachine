---
title: Microsoft To Do
area: connections
summary: Trae tus tareas abiertas de Microsoft To Do a The Machine y consulta allí también tus tareas. Si las completas en una app, también aparecerán como completadas en la otra.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 33d930e60f0cf7a8
---
## Traslada tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas primero. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según su contenido, igual que las tareas que añadas. Si pones una tarea en **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área. Las tareas completadas recientemente se conservan como contexto y no se convierten en tareas.

Si trasladas una tarea entre esas dos listas, su tarea correspondiente también se traslada. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias rondas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas se han importado. A partir de ahí, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando son relevantes. Los correos marcados enlazan con Outlook. Si ya hay una tarea abierta para la misma conversación en tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se sincroniza

- Si completas una tarea en Microsoft To Do, aquí también se cierra. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, es posible que aquí también se vuelva a abrir. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si trasladas una tarea a un día posterior, su tarea correspondiente se pospone hasta entonces. Si la trasladas a hoy o a un día anterior, se recupera la tarea pospuesta. Las tareas con un **Enviar más tarde** conservan la hora.
- Si eliminas una de tus tareas en Microsoft To Do, se desvincula y la tarea se queda aquí.

## Tus tareas en Microsoft To Do

Tus tareas abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Si aún no se sabe a qué área pertenece una tarea, se asigna a Trabajo y se traslada cuando se determina su área.

Los mensajes de la tarea se quedan aquí. Si ya tenías una lista llamada **The Machine**, pasa a llamarse **Trabajo - The Machine** y conserva sus tareas.

Microsoft To Do no puede recibir un orden de prioridad de otras apps, así que las copias que requieren tu atención se marcan como importantes, pero las que están en espera o pospuestas no. Ordena la lista por importancia para verlas arriba. Si cambias la importancia manualmente, se mantiene hasta que se traslade la tarea.

Cuando pospones una tarea, su copia sigue abierta y se traslada al día en que vuelve. Cuando está en espera de otras personas, su copia recibe la categoría **En espera** y se traslada al momento en que toca hacer seguimiento. La fecha límite original se mantiene en la tarea de The Machine. Tus notas se quedan tal como las escribiste.

Si trasladas una copia a un día posterior, la tarea también se traslada, junto con sus otras copias. Una fecha que haya establecido The Machine nunca cuenta como una nueva posposición.

Una copia retenida para una notificación programada sigue abierta y conserva esa fecha hasta que se cierre la tarea o termine la retención. En los demás casos, si parece que una tarea está completada, se marca como tal en Microsoft To Do y se vuelve a abrir si reaparece. Si cambias el título aquí, también se actualiza en la copia, salvo que hayas cambiado el título en Microsoft To Do desde entonces. En ese caso, prevalece el tuyo.

Si se comparte una de estas listas, no se envían copias a ella. Si trasladas una copia a otra de tus listas no compartidas, se mantiene el enlace. Si trasladas una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Microsoft To Do, también si es una tarea tuya que cierras manualmente. **Deshacer** la vuelve a abrir allí. Tus tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede trasladar una tarea entre listas, así que, si una copia cambia de área, se crea otra en la lista correspondiente y se elimina la anterior. Si has añadido notas, un recordatorio o un archivo a una copia, se queda donde está.
- Si eliminas una copia en Microsoft To Do, su tarea se cierra aquí como No hace falta, con **Deshacer**.
- Si completas una tarea en Microsoft To Do, su tarea se cierra aquí, igual que ocurre con las tuyas.

Si conectas varias apps de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas. Si completas una tarea en una app, se cierra aquí y también en las demás.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Microsoft To Do las tareas que decidas a partir de ese momento.

## Conecta la app

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do y, después, **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, del trabajo o de estudios. No te pregunta si es para Trabajo o Personal: su tarjeta muestra **Trabajo y personal**. Si usas una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si usas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctala

En **Conexiones**, abre Microsoft To Do y selecciona **Detalles** y **Desconectar**. Si usas una Machine alojada, selecciona **Quitar** en la página de configuración. Las tareas que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
