---
title: Microsoft To Do
area: connections
summary: Trae tus tareas abiertas de Microsoft To Do a The Machine y consulta allí también tus tareas pendientes. Si completas una tarea en cualquiera de las dos, queda completada en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d709207efdc0024c
---
## Traslada tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas antes. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añadas. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asignan a esa misma área. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas pendientes.

Si pasas una tarea de una de estas dos listas a la otra, su tarea pendiente también cambia de área. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas pendientes se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando corresponde. Los correos marcados incluyen un enlace a Outlook. Si ya hay una tarea pendiente abierta de esa misma conversación en tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se mantiene sincronizado

- Si completas una tarea en Microsoft To Do, aquí se cierra la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, también puede volver a abrirse aquí la tarea pendiente. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si pasas una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la pasas a hoy o a un día anterior, se recupera si estaba pospuesta. Una tarea pendiente con la opción Enviar más tarde conserva su hora.
- Si eliminas una de tus tareas en Microsoft To Do, se rompe el vínculo y la tarea pendiente se queda aquí.

## Tus tareas pendientes en Microsoft To Do

Tus tareas pendientes abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están a la espera, con su fecha de vencimiento y un enlace a la tarea pendiente: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Si todavía no se sabe a qué área pertenece una tarea pendiente, se asigna a Trabajo y se mueve cuando se determina el área.

Los mensajes de la tarea pendiente se quedan aquí. Una lista llamada **The Machine** de antes pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Si está a la espera de otras personas, su copia recibe la categoría **En espera** y se mueve al día en que toca hacer un seguimiento. La fecha de vencimiento de la propia tarea pendiente se conserva como una línea «Vence» en las notas de la tarea, a menos que tengan formato: esas notas nunca se modifican. En **Para ti**, solo se envía lo que ha añadido tu Machine.

Si una tarea pendiente parece completada, se marca en Microsoft To Do y se vuelve a abrir si reaparece. Si cambias el título aquí, también se actualiza en su copia, a menos que hayas cambiado el título en Microsoft To Do después: en ese caso, prevalece el tuyo.

Si una de estas listas está compartida, no se añaden copias a ella. Si mueves una copia a otra de tus listas no compartidas, el vínculo se mantiene. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Marcar una tarea como Hecho o No hace falta aquí la completa en Microsoft To Do, también si es una tarea tuya que cierras por tu cuenta. **Deshacer** la vuelve a abrir allí. Tus tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no permite mover una tarea entre listas, así que, si una copia cambia de área, se crea otra en la lista correspondiente y se elimina la anterior. Si añades notas, un recordatorio o un archivo a una copia, se queda donde está.
- Si eliminas una copia en Microsoft To Do, aquí se cierra su tarea pendiente como No hace falta, con **Deshacer**.
- Si completas una tarea en Microsoft To Do, aquí se cierra su tarea pendiente, igual que con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, aquí se cierra la tarea pendiente y también sus copias en las demás aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Microsoft To Do las tareas que decidas enviar a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do y, después, **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, de trabajo o educativa. No te pregunta si es de Trabajo o Personal: la tarjeta muestra **Trabajo y personal**. En una Machine alojada, también puedes encontrarlo en **Más fuentes**, en la página de configuración. Si ejecutas The Machine por tu cuenta, primero tienes que vincularla a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Microsoft To Do y luego **Detalles** y **Desconectar**. En una Machine alojada, usa **Quitar** en la página de configuración. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
