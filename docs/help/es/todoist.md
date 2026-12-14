---
title: Todoist
area: connections
summary: Tus tareas de Todoist que importan ahora se convierten en tareas, y tus tareas aparecen en Todoist. Si las marcas como hechas en cualquiera de los dos sitios, se marcan como hechas en ambos.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c78d25f8ee88375d
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en una tarea cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- Se añadió en la última semana.

El resto de tu lista queda en segundo plano: ayuda a responder preguntas y a completar tu [Graph](graph.md), pero no se convierte en una tarea. Una tarea se convierte en tarea cuando vence.

El título sigue siendo el que le diste, y lo mismo ocurre con la fecha de vencimiento. The Machine completa el resto, como con cualquier tarea que añadas.

Los proyectos compartidos quedan fuera, al igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea se clasifica en Trabajo o Personal según el tema, igual que las tareas que añades. Una tarea que pongas en **Work - The Machine** o **Personal - The Machine** va a esa categoría. Muévela a la otra y su tarea también se moverá. Todoist nunca se comparte con un Fleet de trabajo.

## Hecha en cualquiera de los dos sitios

- Si la marcas como hecha en Todoist, su tarea se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea periódica, su tarea se cierra por esa vez. Si la mueves a otro día, su tarea también se mueve.
- Si la vuelves a abrir en Todoist, su tarea también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea se actualiza.
- Si la mueves a un día posterior en Todoist, la tarea se pospone hasta ese día. Si la mueves a hoy o a un día anterior, la tarea pospuesta vuelve. Una tarea con Enviar más tarde conserva la hora.
- Si la eliminas en Todoist, la tarea se queda aquí, pero deja de estar vinculada a la tarea de Todoist.

## Tus tareas en Todoist

Tus tareas abiertas también aparecen en Todoist, incluidas las pospuestas y las que están en espera, con su título y fecha de vencimiento: las personales en un proyecto llamado **Personal - The Machine** y las de trabajo en **Work - The Machine**. Puedes cambiarles el nombre. Una tarea cuya categoría aún no está clara se añade a Trabajo y se mueve cuando se conoce su categoría.

En el plan gratuito de Todoist, si no hay espacio para otro proyecto, las tareas se añaden a tu bandeja de entrada. También se añaden allí si compartes ese proyecto. Cada una incluye un enlace **Abrir en The Machine** en la descripción. Una copia sin ese enlace lleva la etiqueta **machine**.

Cuando pospones una tarea, su copia sigue abierta y se mueve al día en que vuelve. Cuando está a la espera de otras personas, su copia se mueve al momento en que toca comprobarlo. La fecha límite original se conserva en The Machine y en el campo de fecha límite de Todoist en los planes Pro y Business, a menos que ya hayas establecido allí una fecha límite.

Si mueves una copia a un día posterior, la tarea también se mueve, junto con sus otras copias. Una fecha que haya establecido The Machine nunca cuenta como un nuevo aplazamiento.

En cada proyecto, tu Machine añade tres secciones, en el mismo orden que tus tareas en The Machine: **Te necesita** arriba, luego **En espera** y después **Más tarde** (pospuestas), cada una con la fecha en que vuelve. Se crean una vez y nunca se eliminan, y tus propias secciones se mantienen igual. Si arrastras una copia a otra sección, se queda ahí hasta que su tarea pase a otra sección.

Una copia retenida para una notificación programada sigue abierta y conserva esa fecha hasta que se cierre su tarea o termine la retención. En los demás casos, una tarea que parece hecha se marca como completada en Todoist y se vuelve a abrir si regresa. Si cambias el título aquí, también se actualiza en su copia, a menos que hayas cambiado el título en Todoist desde entonces. En ese caso, prevalece el tuyo.

Los mensajes de la tarea se quedan aquí. Un proyecto llamado **The Machine** que ya existía pasa a llamarse **Work - The Machine**, junto con sus tareas.

- Si mueves una copia a un día posterior en Todoist, la tarea se pospone hasta ese día y conserva su fecha de vencimiento.
- Si la marcas como hecha o como No hace falta aquí, la tarea también se marca como hecha en Todoist, incluso si es una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada de Todoist.
- Si eliminas la copia en Todoist, su tarea se cierra como No hace falta y aparece **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si la marcas como hecha en Todoist, su tarea se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas. Si marcas una como hecha en una aplicación, la tarea se cierra aquí y también en las copias de las demás aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si lo vuelves a activar, solo se enviarán a Todoist las tareas que decidas a partir de entonces.

## Conectarlo

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión de inmediato y aparece tu cuenta de Todoist.

No te pregunta si es Trabajo o Personal: en su tarjeta aparece **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Todoist, **Detalles** y, después, **Desconectar**. Lo que ya se haya importado se queda, y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist: **Ajustes**, **Integraciones**, **Conectado** y, después, elimina The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
