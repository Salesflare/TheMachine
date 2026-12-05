---
title: Microsoft To Do
area: connections
summary: Lleva tus tareas pendientes de Microsoft To Do a The Machine y consúltalas allí también. Si completas una tarea en una app, se completa en las dos.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: db9c2aa2e6a13624
---
## Traslada tus tareas

Conecta Microsoft To Do para importar las tareas pendientes de tus propias listas. No hace falta exportarlas antes. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según su contenido, igual que una tarea que añadas. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa área. Las tareas completadas hace poco se conservan como contexto, pero no se convierten en tareas pendientes.

Si mueves una tarea entre esas dos listas, su tarea pendiente también se mueve. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Es posible que las listas grandes necesiten varias pasadas. Cuando termine la importación, **Actividad** muestra cuántas tareas pendientes se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas cuando corresponda. Los correos marcados enlazan con Outlook. Si ya hay una tarea pendiente abierta de esa conversación en tu buzón conectado de Outlook, la tarea se añade a ella.

## Qué se mantiene sincronizado

- Si completas una tarea en Microsoft To Do, aquí se cierra la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, es posible que aquí también se vuelva a abrir la tarea pendiente. Si cambias el título o la fecha de vencimiento de una tarea abierta, aquí también se actualizan.
- Si mueves una tarea a un día posterior, su tarea pendiente se pospone hasta ese día. Si la mueves a hoy o a un día anterior, se recupera si estaba pospuesta. Las tareas pendientes con la opción Enviar más tarde mantienen la hora.
- Si eliminas una de tus tareas en Microsoft To Do, se rompe el vínculo y la tarea pendiente se queda aquí.

## Tus tareas pendientes en Microsoft To Do

Las tareas pendientes de **Para ti** también aparecen en Microsoft To Do, con su fecha de vencimiento y un enlace a la tarea pendiente: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre. Si aún no se sabe a qué área pertenece una tarea pendiente, se asigna a Trabajo y se mueve cuando se determina el área.

Los mensajes de la tarea pendiente se quedan aquí. Si ya había una lista llamada **The Machine**, pasa a llamarse **Trabajo - The Machine** y conserva sus tareas.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve a estar activa. Si está pendiente de otras personas, su copia recibe la categoría **En espera** y se mueve al momento en que toque hacer seguimiento. La fecha de vencimiento de la tarea pendiente se conserva como una línea «Vence» en las notas de la tarea, a menos que las notas tengan formato: esas nunca se modifican. En **Para ti**, solo se envía lo que haya añadido tu Machine.

Si compartes una de estas listas, no se envían copias allí. Si mueves una copia a otra de tus listas no compartidas, se conserva el vínculo. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si aquí marcas una tarea como Hecho o No hace falta, se completa en Microsoft To Do, también cuando cierras tus propias tareas. **Deshacer** la vuelve a abrir allí. Tus propias tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede mover una tarea entre listas, así que, si una copia cambia de área, se crea de nuevo en la otra lista y se elimina la anterior. Si añadiste notas, un recordatorio o un archivo a una copia, esta se queda donde está.
- Si eliminas una copia en Microsoft To Do, su tarea pendiente se cierra aquí como No hace falta, con **Deshacer**.
- Si completas una tarea en Microsoft To Do, su tarea pendiente se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias apps de tareas, como Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do, cada una recibe todas las tareas pendientes. Si completas una tarea en una app, la tarea pendiente se cierra aquí y también se cierran sus copias en las demás apps.

Para detenerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviará a Microsoft To Do lo que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do, selecciona **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, de trabajo o educativa. No te pregunta si quieres Trabajo o Personal: en su ficha aparece **Trabajo y personal**. Si usas una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si ejecutas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctala

En **Conexiones**, abre Microsoft To Do y selecciona **Detalles** y **Desconectar**. Si usas una Machine alojada, selecciona **Quitar** en la página de configuración. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
