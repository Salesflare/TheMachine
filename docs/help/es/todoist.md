---
title: Todoist
area: connections
summary: Las tareas de Todoist que importan ahora se convierten en tareas pendientes, y tus tareas pendientes aparecen en Todoist. Si completas una en cualquiera de las dos aplicaciones, se completa en ambas.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 88577d16388ca126
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en tarea pendiente cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- Se añadió en la última semana.

El resto de tu lista queda en segundo plano: ayuda a responder preguntas y a completar tu [Graph](graph.md), pero no se convierte en tarea pendiente. Una tarea se convierte en tarea pendiente cuando llega su fecha de vencimiento.

El título sigue siendo el que le pusiste, y lo mismo ocurre con su fecha de vencimiento. The Machine completa el resto, como con cualquier tarea pendiente que añadas.

Los proyectos compartidos quedan excluidos, igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea pendiente que añadas. Una tarea que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asigna a esa categoría. Si la cambias a la otra, su tarea pendiente también cambia. Todoist nunca se comparte con un Fleet de trabajo.

## Completar en cualquiera de las dos aplicaciones

- Si completas una tarea en Todoist, su tarea pendiente se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea recurrente, su tarea pendiente se cierra para esa ocasión. Si la tarea pasa a otro día, su tarea pendiente también cambia de día.
- Si vuelves a abrir una tarea en Todoist, su tarea pendiente también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, el cambio se aplica a su tarea pendiente.
- Si pasas una tarea a un día posterior en Todoist, su tarea pendiente se pospone hasta ese día. Si la pasas a hoy o a un día anterior, la tarea pendiente pospuesta vuelve a aparecer. Una tarea pendiente con la opción Enviar más tarde conserva la hora.
- Si eliminas una tarea en Todoist, su tarea pendiente se queda aquí, pero deja de estar vinculada a ella.

## Tus tareas pendientes en Todoist

Tus tareas pendientes abiertas también aparecen en Todoist, incluidas las pospuestas y las que están en espera, con su título y fecha de vencimiento: las personales en un proyecto llamado **Personal - The Machine** y las de trabajo en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Una tarea pendiente cuya categoría aún no está clara se asigna a Trabajo y cambia de categoría cuando se sabe cuál le corresponde.

Con el plan gratuito de Todoist, si no hay espacio para otro proyecto, las tareas van a la bandeja de entrada. También van allí si compartes ese proyecto. Cada una tiene un enlace **Abrir en The Machine** en la descripción. Si haces una copia sin ese enlace, se le asigna la etiqueta **machine**.

Cuando pospones una tarea pendiente, su copia sigue abierta y pasa al día en que vuelve a estar activa. Si está en espera de otras personas, su copia pasa al momento en que toca hacer seguimiento. La fecha límite original se conserva en The Machine y en el campo de fecha límite de Todoist con los planes Pro y Business, a menos que ya hayas definido allí una fecha límite.

Si tú mismo pasas una copia a un día posterior, la tarea pendiente y sus otras copias también cambian de día. Una fecha que haya puesto The Machine nunca cuenta como una nueva posposición.

En cada proyecto, tu Machine añade tres secciones, en el mismo orden que tus tareas pendientes en The Machine: **Te necesita** arriba, luego **En espera** y después **Más tarde** (pospuestas), cada una con la fecha en que vuelve a estar activa. Se crean una sola vez y nunca se eliminan. Tus propias secciones no cambian. Si arrastras una copia a otra sección, se queda allí hasta que su tarea pendiente pase a otra sección.

Una copia retenida para una notificación programada sigue abierta y adopta esa fecha hasta que se cierra su tarea pendiente o termina la retención. En los demás casos, una tarea pendiente que parece completada se marca como completada en Todoist y vuelve a abrirse si vuelve a aparecer. Si cambias aquí el título, también cambia en su copia, a menos que hayas cambiado el título en Todoist desde entonces. En ese caso, prevalece el tuyo.

El contenido de los mensajes de la tarea pendiente se queda aquí. Un proyecto anterior llamado **The Machine** pasa a llamarse **Trabajo - The Machine**, con sus tareas.

- Si pasas una copia a un día posterior en Todoist, su tarea pendiente se pospone hasta ese día y conserva su fecha de vencimiento.
- Si la marcas como Hecho o No hace falta aquí, su tarea también se completa en Todoist, aunque sea una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada en Todoist.
- Si eliminas la copia en Todoist, su tarea pendiente se cierra como No hace falta, con la opción **Deshacer**.
- Si pasas una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de cambiarla.
- Si completas una tarea en Todoist, su tarea pendiente también se cierra aquí, igual que ocurre con tus propias tareas.

Si conectas varias aplicaciones de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas pendientes. Si completas una en una aplicación, la tarea pendiente se cierra aquí y también sus copias en las demás aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento.

## Conectar

1. En el panel de control: **Conexiones**, **+ Añadir**, Todoist. También puedes hacerlo en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y autoriza el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión enseguida y aparece tu cuenta de Todoist.

No pregunta si es Trabajo o Personal. En su tarjeta aparece **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitar la conexión

- En el panel de control: **Conexiones**, abre Todoist, pulsa **Detalles** y luego **Desconectar**. Lo que ya se haya importado se queda, y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist: **Ajustes**, **Integraciones**, **Conectado** y luego quita The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
