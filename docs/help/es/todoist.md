---
title: Todoist
area: connections
summary: Tus tareas de Todoist que importan ahora se convierten en tareas de The Machine, y tus tareas de The Machine aparecen en Todoist. Si la marcas como hecha en cualquiera de los dos, queda hecha en ambos.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 5ca0d2b87655fe23
---
## Qué lee

Tus propias tareas de Todoist. Una tarea de Todoist se convierte en una tarea de The Machine cuando es relevante ahora:

- Vence hoy o venció en las últimas dos semanas.
- Se añadió en la última semana.

El resto de la lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), pero no se convierte en tarea. Una tarea se convierte en tarea de The Machine cuando vence.

El título y la fecha de vencimiento siguen siendo los tuyos. The Machine completa el resto, como con cualquier tarea que añadas.

Los proyectos compartidos quedan fuera, igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea se asigna a Trabajo o Personal según el tema, como una tarea que añadas. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** van a esa categoría. Si las mueves a la otra, su tarea de The Machine también se mueve. Todoist nunca se comparte con un Fleet de trabajo.

## Hecho en ambos lados

- Si marcas una tarea como hecha en Todoist, su tarea de The Machine se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea periódica, su tarea de The Machine se cierra en esa ocasión; si la mueves a otro día, su tarea también se mueve.
- Si vuelves a abrir una tarea en Todoist, su tarea de The Machine también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea de The Machine se actualiza.
- Si mueves una tarea a un día posterior en Todoist, su tarea de The Machine se pospone hasta entonces. Si la mueves a hoy o a una fecha anterior, vuelve a aparecer aunque estuviera pospuesta. Una tarea con **Enviar más tarde** conserva su hora.
- Si eliminas una tarea en Todoist, su tarea de The Machine se queda aquí, pero deja de estar vinculada a ella.

## Tus tareas de The Machine en Todoist

Tus tareas abiertas también aparecen en Todoist, incluidas las pospuestas y las que están en espera, con su título y fecha de vencimiento: las personales, en un proyecto llamado **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiarles el nombre. Una tarea cuyo ámbito aún no está claro se asigna a Trabajo y se mueve cuando se determina su ámbito.

En el plan gratuito de Todoist, si no queda espacio para otro proyecto, las tareas van a la bandeja de entrada. También van allí si compartes ese proyecto. Cada tarea incluye un enlace **Abrir en The Machine** en la descripción. A una copia creada sin ese enlace se le pone la etiqueta **Machine**.

Cuando pospones una tarea, su copia sigue abierta y se mueve al día en que volverá a aparecer. Si está en espera de otras personas, su copia se mueve a la fecha en que toque hacer seguimiento. La fecha límite original se mantiene en The Machine y en el campo de fecha límite de Todoist en los planes Pro y Business, a menos que ya hayas fijado allí una fecha límite.

En cada proyecto, tu Machine añade tres secciones, en el mismo orden que tus tareas en The Machine: **Te necesita** arriba, luego **En espera** y, por último, **Más tarde** (pospuestas), cada una con la fecha en que volverán a aparecer. Se crean una vez y nunca se eliminan. Las secciones que hayas creado se quedan como están. Si arrastras una copia a otra sección, se queda allí hasta que su tarea se mueva a otra sección.

Una copia retenida para una notificación programada sigue abierta y adopta esa fecha hasta que se cierre su tarea o termine la retención. En los demás casos, una tarea que parezca hecha se marca como completada en Todoist y vuelve a abrirse si reaparece. Si cambias el título aquí, también se actualiza en la copia, a menos que hayas cambiado el título en Todoist desde entonces. En ese caso, prevalece el tuyo.

Los mensajes de la tarea se quedan aquí. Si ya tenías un proyecto llamado **The Machine**, pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si mueves una copia a un día posterior en Todoist, su tarea se pospone hasta entonces y conserva su fecha de vencimiento.
- Si marcas una tarea como hecha o como **No hace falta** aquí, también se completa en Todoist, incluso si era una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada en Todoist.
- Si eliminas la copia en Todoist, su tarea se cierra como **No hace falta**, y puedes **Deshacer** la acción.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si completas una tarea en Todoist, su tarea también se cierra aquí, igual que con tus propias tareas.

Si tienes conectadas varias apps de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas. Si completas una tarea en una app, se cierra aquí y también se cierran sus copias en las demás apps.

Para detener esto, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento.

## Conectar Todoist

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. También puedes hacerlo en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo con tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión al momento y se muestra tu cuenta de Todoist.

No te pregunta si es Trabajo o Personal: la tarjeta muestra **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Todoist y ve a **Detalles**. Luego pulsa **Desconectar**. Lo que ya se haya importado se queda, y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist, ve a **Ajustes**, **Integraciones**, **Conectado** y quita The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
