---
title: Microsoft To Do
area: connections
summary: Importa tus tareas abiertas de Microsoft To Do en The Machine y consulta allí también tus tareas pendientes. Si completas una tarea en cualquiera de las dos, queda completada en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9b0bfc5f6eb183b2
---
## Traslada tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas primero. Se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según el tema, igual que las tareas pendientes que añades. Si añades una tarea a **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área. Las tareas completadas hace poco se conservan como contexto y no se convierten en tareas pendientes.

Si trasladas una tarea entre esas dos listas, su tarea pendiente también se traslada. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias sincronizaciones. **Actividad** muestra cuántas tareas pendientes se han importado cuando termina la importación. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, según corresponda. Los correos marcados enlazan con Outlook. Si la misma conversación ya tiene una tarea pendiente abierta de tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se sincroniza

- Si marcas una tarea como completada en Microsoft To Do, aquí se cierra la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, también puede volver a abrirse aquí la tarea pendiente. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si trasladas una tarea a un día posterior, su tarea pendiente se pospone hasta entonces. Si la trasladas a hoy o a un día anterior, se recupera la tarea pendiente pospuesta. Una tarea pendiente con la opción Enviar más tarde conserva la hora.
- Si eliminas una de tus tareas en Microsoft To Do, se interrumpe el vínculo y la tarea pendiente se queda aquí.

## Tus tareas pendientes en Microsoft To Do

Tus tareas pendientes abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea pendiente: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Una tarea pendiente cuya área aún no está clara se asigna a Trabajo y se traslada cuando se determina el área.

Los mensajes de la tarea pendiente se quedan aquí. Una lista llamada **The Machine** que ya existía pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

Microsoft To Do no permite que otras aplicaciones definan la importancia de una tarea. Por eso, las copias que requieren tu atención se marcan como importantes, y las que están en espera o pospuestas no. Ordena una lista por importancia para verlas arriba. Si cambias la importancia manualmente, se mantiene así hasta que se traslade la tarea pendiente.

Cuando pospones una tarea pendiente, su copia sigue abierta y se traslada al día en que vuelve a estar activa. Cuando está en espera de otras personas, a su copia se le asigna la categoría **En espera** y se traslada al momento de hacer el seguimiento. La fecha límite original se conserva en la tarea pendiente de The Machine. Tus propias notas se mantienen tal como las escribiste.

Si una tarea pendiente parece completada, se marca como tal en Microsoft To Do y se vuelve a abrir si se recupera. Si cambias aquí el título, también se actualiza su copia, salvo que hayas cambiado el título en Microsoft To Do desde entonces. En ese caso, prevalece el tuyo.

Si alguna de estas listas está compartida, no se envían copias a esa lista. Si trasladas una copia a otra lista tuya que no esté compartida, el vínculo se mantiene. Si trasladas una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si marcas una tarea como **Hecho** o **No hace falta** aquí, se completa en Microsoft To Do, también en el caso de tus propias tareas cuando las cierras tú. **Deshacer** la vuelve a abrir allí. Tus propias tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no permite trasladar una tarea entre listas, así que si una copia cambia de área, se crea de nuevo en la otra lista y se elimina la copia anterior. Si añadiste notas, un recordatorio o un archivo a una copia, esta se queda donde está.
- Si eliminas una copia en Microsoft To Do, su tarea pendiente se cierra aquí como **No hace falta**, con **Deshacer**.
- Si marcas una tarea como completada en Microsoft To Do, su tarea pendiente también se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, la tarea pendiente se cierra aquí y también sus copias en las demás aplicaciones.

Para detener esta sincronización, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Microsoft To Do las tareas que decidas a partir de ese momento.

## Conéctala

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do, pulsa **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, de trabajo o educativa. No te pregunta si es para Trabajo o Personal: la tarjeta muestra **Trabajo y personal**. En una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si alojas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Elimínala

En **Conexiones**, abre Microsoft To Do y pulsa **Detalles** y **Desconectar**. En una Machine alojada, pulsa **Quitar** en la página de configuración. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
