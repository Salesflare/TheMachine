---
title: Microsoft To Do
area: connections
summary: Incorpora tus tareas pendientes de Microsoft To Do a The Machine y consúltalas allí también. Si completas una tarea en cualquiera de las dos, quedará completada en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 150a0831ddb3d939
---
## Pasa tus tareas

Conecta Microsoft To Do para importar las tareas pendientes de tus propias listas. No hace falta exportarlas antes. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añades. Si pones una tarea en **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área. Las tareas completadas recientemente se conservan como referencia y no se convierten en tareas pendientes.

Si pasas una tarea de una de esas listas a la otra, la tarea correspondiente también cambia de área. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden necesitar varias pasadas. Cuando termine la importación, **Actividad** indica cuántas tareas pendientes se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponda. Los correos marcados incluyen un enlace a Outlook. Si la misma conversación ya tiene una tarea pendiente abierta de tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se sincroniza

- Si completas una tarea en Microsoft To Do, aquí se cierra la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, la tarea pendiente también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si eliminas una de tus tareas en Microsoft To Do, se desvincula y la tarea pendiente se mantiene aquí.

## Tus tareas pendientes en Microsoft To Do

Tus tareas pendientes de **Para ti** también aparecen en Microsoft To Do, con su fecha de vencimiento y un enlace a la tarea pendiente: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Las tareas pendientes cuyo ámbito aún no está claro se asignan a Trabajo y se mueven cuando se determina su ámbito.

Los mensajes de la tarea pendiente se quedan aquí. Una lista llamada **The Machine** que ya tuvieras pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

Cuando una tarea pendiente deja de estar en **Para ti** (porque está a la espera de otras personas o porque la pospones), su copia se marca como completada en Microsoft To Do. Se vuelve a abrir cuando la tarea pendiente vuelve a aparecer aquí. Si una de estas listas está compartida, no se envían copias a ella. Si mueves una copia a otra de tus listas no compartidas, se mantiene el vínculo. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si aquí marcas una tarea como Hecho o No hace falta, se completa en Microsoft To Do, también si es una tarea tuya que cierras tú. **Deshacer** la vuelve a abrir allí. Tus tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede mover una tarea entre listas, así que, si cambia de área, se crea una copia en la otra lista y se elimina la anterior. Si añades notas, un recordatorio o un archivo a una copia, se queda donde está.
- Si eliminas una copia en Microsoft To Do, aquí se cierra su tarea pendiente como No hace falta, con **Deshacer**.
- Si completas una tarea en Microsoft To Do, aquí se cierra su tarea pendiente, igual que con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, se cierra aquí y también se cierran sus copias en las demás aplicaciones.

Para evitarlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviará a Microsoft To Do lo que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do, pulsa **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, del trabajo o del centro educativo. No te pregunta si es de Trabajo o Personal: su tarjeta muestra **Trabajo y personal**. Si usas una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si usas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Quítala

En **Conexiones**, abre Microsoft To Do y pulsa **Detalles** y **Desconectar**. Si usas una Machine alojada, pulsa **Quitar** en la página de configuración. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
