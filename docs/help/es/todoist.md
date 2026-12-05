---
title: Todoist
area: connections
summary: Las tareas de Todoist que importan ahora se convierten en tareas pendientes, y tus tareas pendientes también aparecen en Todoist. Si marcas una como hecha en cualquiera de las dos aplicaciones, queda hecha en ambas.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 9ce07ab0d6bc55cb
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en tarea pendiente cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- Se añadió durante la última semana.

El resto de tu lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), pero no se convierte en tarea pendiente. Una tarea se convierte en tarea pendiente cuando vence.

El título y la fecha de vencimiento se mantienen. The Machine completa el resto, como con cualquier tarea pendiente que añadas.

Los proyectos compartidos quedan excluidos, igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea va a Trabajo o Personal según el tema, igual que una tarea pendiente que añadas. Si colocas una tarea en **Trabajo - The Machine** o **Personal - The Machine**, irá a esa sección. Si la mueves a la otra, su tarea pendiente también se moverá. Todoist nunca se comparte con un Fleet de trabajo.

## Hecho en cualquiera de las dos aplicaciones

- Si la marcas como hecha en Todoist, su tarea pendiente se cierra automáticamente. **Deshacer** la vuelve a abrir. Si marcas como hecha una tarea periódica, su tarea pendiente se cierra esa vez; si la mueves a otro día, su tarea pendiente también se mueve.
- Si la vuelves a abrir en Todoist, su tarea pendiente también se abre.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea pendiente se actualiza.
- Si la mueves a un día posterior en Todoist, su tarea pendiente se pospone hasta ese día. Si la mueves a hoy o a un día anterior, la tarea pendiente pospuesta vuelve. Las tareas pendientes con **Enviar más tarde** mantienen su hora.
- Si la eliminas en Todoist, su tarea pendiente permanece aquí, pero deja de estar vinculada a esa tarea.

## Tus tareas pendientes en Todoist

Tus tareas pendientes de **Para ti** también aparecen en Todoist, con la etiqueta **machine** y su fecha de vencimiento: las personales, en un proyecto llamado **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre a estos proyectos. Una tarea pendiente cuya área aún no está clara va a Trabajo y se mueve cuando se determina su área.

En el plan gratuito de Todoist, si no hay espacio para otro proyecto, las tareas van a tu Bandeja de entrada. También van allí si compartes ese proyecto. Cada tarea incluye un enlace a la tarea pendiente y a su chat.

Cuando pospones una tarea pendiente, su copia sigue abierta y se mueve al día en que vuelve. Cuando está pendiente de otras personas, su copia lleva la etiqueta **en espera** y se mueve al día en que toca hacer seguimiento. La fecha de vencimiento de la tarea pendiente se mantiene como fecha límite de la tarea (con Todoist Pro y Business, salvo que tenga una fecha límite tuya) o como una línea «Vence» en su descripción. En **Para ti**, solo se mueve lo que haya añadido tu Machine.

Los mensajes de la tarea pendiente se quedan aquí. Un proyecto anterior llamado **The Machine** pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si mueves una copia a un día posterior en Todoist, su tarea pendiente se pospone hasta ese día y conserva su fecha de vencimiento.
- Si marcas como hecha o como **No hace falta** una tarea aquí, también se marca como hecha en Todoist, incluso si es una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada en Todoist.
- Si eliminas la copia en Todoist, su tarea pendiente se cierra como **No hace falta**, con la opción **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si marcas una tarea como hecha en Todoist, su tarea pendiente se cierra aquí, igual que con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas pendientes. Si marcas una como hecha en una aplicación, la tarea pendiente se cierra aquí y también se cierran sus copias en las demás aplicaciones.

Para dejar de hacerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento.

## Conectarlo

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión enseguida y aparece tu cuenta de Todoist.

No te pregunta si es Trabajo o Personal: en su tarjeta aparece **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitarla

- En el panel: **Conexiones**, abre Todoist y selecciona **Detalles** y luego **Desconectar**. Lo que ya se haya importado se queda, y nada cambia en Todoist. Tu Machine olvida la sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist: **Ajustes**, **Integraciones**, **Conectado** y luego quita The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
