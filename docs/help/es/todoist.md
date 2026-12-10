---
title: Todoist
area: connections
summary: Las tareas de Todoist que importan ahora se convierten en tareas, y tus tareas también aparecen en Todoist. Si completas una en cualquiera de los dos sitios, se completa en ambos.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76253a3d285f53b
---
## Qué lee

Tus propias tareas de Todoist. Una tarea aparece aquí cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- Se añadió en la última semana.

El resto de la lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), sin crear una tarea. Una tarea aparece aquí cuando vence.

El título y la fecha de vencimiento siguen siendo los que tú hayas puesto. The Machine completa el resto, como con cualquier tarea que añadas.

Los proyectos compartidos quedan excluidos, igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea se asigna a Trabajo o Personal según corresponda, igual que las tareas que añades. Si pones una tarea en **Trabajo - The Machine** o **Personal - The Machine**, se asigna a ese ámbito. Si la mueves al otro, también se mueve la tarea correspondiente. Todoist nunca se comparte con un Fleet de trabajo.

## Hecho en cualquiera de los dos sitios

- Si completas una tarea en Todoist, la tarea correspondiente se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea periódica, la tarea correspondiente se cierra solo esa vez; si la mueves a otro día, la tarea también se mueve.
- Si vuelves a abrir una tarea en Todoist, la tarea correspondiente también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea correspondiente se actualiza.
- Si mueves una tarea a un día posterior en Todoist, se pospone hasta ese día. Si la mueves a hoy o a una fecha anterior, vuelve a aparecer. Si tiene la opción Enviar más tarde, conserva la hora.
- Si eliminas una tarea en Todoist, la tarea correspondiente se queda aquí, pero deja de estar vinculada a esa tarea.

## Tus tareas en Todoist

Tus tareas abiertas también aparecen en Todoist, incluidas las pospuestas y las que están esperando, con su título y fecha de vencimiento: las de Personal, en un proyecto llamado **Personal - The Machine**; las de Trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Una tarea cuyo ámbito aún no está claro se asigna a Trabajo y se mueve cuando se determina su ámbito.

En el plan gratuito de Todoist, si no hay espacio para otro proyecto, las tareas van a tu bandeja de entrada. También van allí si compartes ese proyecto. Cada una incluye un enlace **Abrir en The Machine** en la descripción. Las copias que se hagan sin ese enlace llevan la etiqueta **machine**.

Cuando pospones una tarea, su copia sigue abierta y pasa al día en que vuelve a aparecer. Si está esperando a otras personas, su copia pasa al día en que toca hacer seguimiento. La fecha límite original se conserva en The Machine y en el campo de fecha límite de Todoist en los planes Pro y Business, a menos que ya hayas configurado allí una fecha límite.

En cada proyecto, tu Machine crea tres secciones, en el mismo orden que tus tareas en The Machine: **Te necesita** arriba, después **En espera** y, por último, **Más tarde** (pospuestas), cada una con la fecha en que vuelve a aparecer. Se crean una sola vez y nunca se eliminan; tus secciones se mantienen tal cual. Si arrastras una copia a otra sección, se queda allí hasta que su tarea pase a otra sección.

Una tarea que parece completada aparece marcada en Todoist y vuelve a abrirse si vuelve a aparecer. Si cambias el título aquí, también se actualiza en su copia, a menos que hayas cambiado el título en Todoist desde entonces. En ese caso, prevalece el título de Todoist.

Los mensajes de la tarea se quedan aquí. Un proyecto llamado **The Machine** que ya existía pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si mueves una copia a un día posterior en Todoist, la tarea se pospone hasta ese día y conserva su fecha de vencimiento.
- Si marcas una tarea como Hecho o No hace falta aquí, también se completa en Todoist, aunque sea una tarea tuya. **Deshacer** la vuelve a abrir allí. No se elimina nada en Todoist.
- Si eliminas la copia en Todoist, la tarea se cierra como No hace falta, con **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si completas una tarea en Todoist, la tarea correspondiente también se cierra aquí, igual que las tareas que hayas creado tú.

Si tienes conectadas varias aplicaciones de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas tus tareas. Si completas una en una aplicación, la tarea se cierra aquí y también sus copias en las demás aplicaciones.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento.

## Conectar

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión al instante y aparece tu cuenta de Todoist.

No te pregunta si es para Trabajo o Personal: la tarjeta muestra **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**: copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Todoist, **Detalles** y luego **Desconectar**. Lo que ya se haya importado se queda aquí y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist: **Ajustes**, **Integraciones**, **Conectado** y luego quita The Machine. Si usaste un token, restablécelo en **Desarrollador**.
