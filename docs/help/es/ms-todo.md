---
title: Microsoft To Do
area: connections
summary: Trae a The Machine tus tareas abiertas de Microsoft To Do y consúltalas también allí. Si las completas en cualquiera de las dos, se completan en ambas.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## Pasa tus tareas

Conecta Microsoft To Do para importar las tareas abiertas de tus listas. No hace falta exportarlas antes. También se importan sus títulos y fechas de vencimiento. Las listas compartidas no se importan. Las tareas completadas recientemente se conservan como contexto y no se convierten en tareas.

Las listas grandes pueden tardar varios intentos. **Actividad** muestra cuántas tareas se han importado cuando termina la importación. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando sean relevantes. Los correos marcados incluyen un enlace a Outlook. Si ya hay una tarea abierta para esa conversación en tu buzón de Outlook conectado, se añade a esa tarea.

## Qué se mantiene sincronizado

- Si marcas una tarea como completada en Microsoft To Do, se cierra aquí. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Microsoft To Do, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si eliminas una de tus tareas en Microsoft To Do, se rompe el vínculo y la tarea se queda aquí.

## Tus tareas en Microsoft To Do

Las tareas que tienes en **Para ti** también aparecen en Microsoft To Do, con su fecha de vencimiento y un enlace a la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Las tareas cuyo ámbito aún no está claro se añaden a Trabajo y se mueven cuando se conoce su ámbito.

Los mensajes de la tarea se quedan aquí. Si ya tenías una lista llamada **The Machine**, pasa a llamarse **Trabajo - The Machine** y conserva sus tareas.

Cuando una tarea deja de estar en **Para ti** (porque está pendiente de otras personas o la pospones), su copia se marca como completada en Microsoft To Do. Se vuelve a abrir cuando la tarea vuelve a **Para ti**. Si compartes una de estas listas, no se añaden copias a ella. Si mueves una copia a otra de tus listas no compartidas, se mantiene el vínculo. Si mueves una tarea a una lista compartida o compartes su lista, tu Machine deja de modificarla.

- Si aquí marcas una tarea como **Hecho** o **No hace falta**, se completa en Microsoft To Do, incluso si la creaste tú y la completas por tu cuenta. **Deshacer** la vuelve a abrir allí. Tus tareas nunca se eliminan de Microsoft To Do. Microsoft To Do no permite mover una tarea entre listas, así que, si cambia de ámbito, se crea de nuevo en la otra lista y se elimina la copia anterior. Si añades notas, un recordatorio o un archivo a una copia, se queda donde está.
- Si eliminas una copia en Microsoft To Do, su tarea se cierra aquí como **No hace falta**, con la opción de **Deshacer**.
- Si marcas una tarea como completada en Microsoft To Do, también se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias apps de tareas (Microsoft To Do y Todoist, o dos cuentas de Microsoft To Do), cada una recibe todas las tareas. Si completas una tarea en una app, se cierra aquí y también en las demás.

Para detenerlo, desactiva **Puede hacer cosas** en **Detalles**. Tus tareas se seguirán importando. Cuando vuelvas a activarlo, solo se enviará a Microsoft To Do lo que decidas a partir de ese momento.

## Conéctalo

En **Conexiones**, pulsa **+ Añadir**, elige Microsoft To Do y, después, **Iniciar sesión con Microsoft** y permite el acceso. Puedes usar una cuenta personal, del trabajo o del centro educativo. Si tienes una Machine alojada, también puedes encontrarla en **Más fuentes**, en la página de configuración. Si ejecutas The Machine por tu cuenta, primero vincúlala a tu cuenta.

## Desconéctalo

En **Conexiones**, abre Microsoft To Do y ve a **Detalles** y **Desconectar**. Si tienes una Machine alojada, usa **Quitar** en la página de configuración. Las tareas que ya se hayan importado se quedan aquí y tus listas de Microsoft To Do no cambian.
