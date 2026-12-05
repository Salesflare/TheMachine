---
title: Google Tasks
area: connections
summary: Importa tus tareas pendientes de Google Tasks a The Machine y consúltalas también allí. Si completas una tarea en cualquiera de las dos, se completa en ambas.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## Importa tus tareas

Conecta Google Tasks para importar las tareas abiertas de tus listas. También se importan sus títulos y fechas de vencimiento. Las tareas completadas recientemente se conservan como contexto y no se convierten en tareas pendientes.

Las listas grandes pueden tardar varias pasadas. **Actividad** muestra cuántas tareas se importaron cuando termina la importación. Después, se importan las tareas nuevas y las que vencen hoy o llevan poco tiempo vencidas, cuando sean relevantes. Las tareas que creas desde un mensaje de Gmail incluyen un enlace a ese mensaje. Si esa conversación ya tiene una tarea pendiente abierta desde la misma dirección de Gmail, la tarea se incorpora a ella.

## Qué se sincroniza

- Si completas una tarea en Google Tasks, aquí se cierra la tarea pendiente. **Deshacer** la recupera.
- Si vuelves a abrir una tarea en Google Tasks, también puede volver a abrirse aquí. Los cambios en el título o la fecha de vencimiento de una tarea abierta también se reflejan aquí.
- Si eliminas una de tus tareas en Google Tasks, se cierra el enlace y la tarea pendiente se queda aquí.

## Tus tareas en Google Tasks

Tus tareas pendientes de **Para ti** también aparecen en Google Tasks, con su fecha de vencimiento y un enlace a la tarea pendiente en las notas de la tarea: las personales, en una lista llamada **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estas listas. Las tareas pendientes cuya área todavía no está clara se añaden a Trabajo y se mueven cuando se conoce su área.

El contenido de los mensajes de las tareas pendientes se queda aquí. Si mueves una copia a otra lista, el enlace se conserva siempre que las notas sigan incluyéndolo.

- Si marcas una tarea como Hecho o No hace falta aquí, se completa en Google Tasks, incluso si es una tarea tuya que cierras tú. **Deshacer** la vuelve a abrir allí. No se elimina nada en Google Tasks.
- Si eliminas una copia en Google Tasks, su tarea pendiente se cierra aquí como No hace falta. Puedes usar **Deshacer** para recuperarla.
- Si completas una tarea en Google Tasks, su tarea pendiente se cierra aquí, igual que con tus propias tareas.

Si conectas varias aplicaciones de tareas (Google Tasks y Todoist, o dos cuentas de Google Tasks), cada una recibe todas las tareas pendientes. Si completas una tarea en una aplicación, se cierra aquí y también se cierran sus copias en las demás aplicaciones.

Para detener esto, desactiva **Puede hacer cosas** en **Detalles**. Tus tareas seguirán importándose. Si vuelves a activarlo, solo se enviarán a Google Tasks las tareas que decidas a partir de ese momento.

## Conecta Google Tasks

En **Conexiones**, pulsa **+ Añadir** y elige Google Tasks. Después, selecciona **Iniciar sesión con Google** y permite el acceso a tus tareas. Google te lo pide directamente, solo cuando añades Google Tasks. Al iniciar sesión en Google por primera vez, este permiso no se incluye. Si no lo permites, no cambia nada más: Gmail y Calendar siguen conectados como antes. Si gestionas The Machine por tu cuenta, vincúlala primero a tu cuenta.

## Desconecta Google Tasks

En **Conexiones**, abre Google Tasks y selecciona **Detalles** y **Desconectar**. Esto solo revoca el acceso a tus tareas: Gmail y Calendar siguen conectados. Las tareas pendientes que ya se hayan importado se quedan aquí y tus listas de Google Tasks siguen igual.
