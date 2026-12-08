---
title: Microsoft To Do
area: connections
summary: Importa tus tareas abiertas de Microsoft To Do a The Machine y consulta allí también tus tareas. Si completas una en cualquiera de las dos, se completa en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 7a80dc33cae356d7
---
## Traslada tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus propias listas. No hace falta exportarlas primero. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añades. Si añades una tarea a **Trabajo - The Machine** o **Personal - The Machine**, se asigna a esa área. Las tareas completadas recientemente se conservan como contexto y no se convierten en tareas.

Si mueves una tarea entre esas dos listas, su tarea también se mueve. Microsoft To Do nunca se comparte con un Fleet de trabajo.

Las listas grandes pueden tardar varias pasadas en importarse. Cuando termine la importación, **Actividad** muestra cuántas tareas se han importado. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando sean relevantes. Los correos marcados incluyen un enlace a Outlook. Si ya hay una tarea abierta para la misma conversación desde tu buzón de Outlook conectado, la tarea se añade a ella.

## Qué se sincroniza

- Si completas una tarea en Microsoft To Do, se cierra aquí. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si cambias una tarea para que venza más adelante, su tarea se pospone hasta ese día. Si la cambias para que venza hoy o antes, se recupera si estaba pospuesta. Una tarea con **Enviar más tarde** conserva su hora.
- Si eliminas una de tus tareas en Microsoft To Do, se desvincula y la tarea se queda aquí.

## Tus tareas en Microsoft To Do

Tus tareas abiertas también aparecen en Microsoft To Do, incluidas las pospuestas y las que están en espera, con su fecha de vencimiento y un enlace a la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre. Si aún no se sabe a qué área pertenece una tarea, se asigna a Trabajo y se mueve cuando se conoce el área.

Los mensajes de la tarea se quedan aquí. Si ya tenías una lista llamada **The Machine**, pasa a llamarse **Trabajo - The Machine** y conserva sus tareas.

Microsoft To Do no puede recibir instrucciones de otras apps, así que las copias que requieren tu atención se marcan como importantes, pero las que están en espera o pospuestas no. Ordena una lista por importancia para verlas primero. Si cambias la importancia manualmente, se mantiene hasta que la tarea se mueva.

Cuando pospones una tarea, su copia sigue abierta y se mueve al día en que vuelve. Si está en espera de otras personas, su copia recibe la categoría **En espera** y se mueve al día en que toca hacer seguimiento. La fecha de vencimiento de la tarea se conserva en una línea «Vence» en las notas de la tarea, salvo que tengan formato: en ese caso, nunca se modifican. Al volver a **Para ti**, solo se envía lo que añadió tu Machine.

Si una tarea parece completada, se marca como completada en Microsoft To Do y vuelve a abrirse si reaparece. Si cambias el título aquí, también se actualiza en la copia, salvo que hayas cambiado el título en Microsoft To Do desde entonces: en ese caso, prevalece el tuyo.

Si una de estas listas está compartida, no se envían copias a ella. Si mueves una copia a otra de tus listas no compartidas, se conserva el vínculo. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Microsoft To Do, incluidas tus propias tareas cuando las cierras tú. **Deshacer** vuelve a abrirla allí. Tus propias tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no puede mover una tarea entre listas, así que, si una copia cambia de área, se crea otra en la lista correspondiente y se elimina la anterior. Una copia a la que hayas añadido notas, un recordatorio o un archivo se queda donde está.
- Si eliminas una copia en Microsoft To Do, la tarea se cierra aquí como No hace falta, con **Deshacer**.
- Si completas una tarea en Microsoft To Do, se cierra aquí, igual que ocurre con tus propias tareas.

Si conectas varias apps de tareas, como Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do, cada una recibe todas las tareas. Si completas una en una app, la tarea se cierra aquí y también en las copias de las otras apps.

Para detener esta sincronización, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarla, solo se enviarán a Microsoft To Do las tareas que decidas a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do y, después, **Iniciar sesión con Microsoft** y autoriza el acceso. Puedes usar una cuenta personal, del trabajo o del centro educativo. No te pregunta si es de Trabajo o Personal: su tarjeta muestra **Trabajo y personal**. En una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si ejecutas The Machine por tu cuenta, vincúlala primero a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Microsoft To Do y luego **Detalles** y **Desconectar**. En una Machine alojada, usa **Quitar** en la página de configuración. Las tareas que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
