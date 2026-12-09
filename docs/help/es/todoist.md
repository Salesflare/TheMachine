---
title: Todoist
area: connections
summary: Las tareas de Todoist que importan ahora se convierten en tareas de The Machine, y tus tareas de The Machine también aparecen en Todoist. Si completas una tarea en cualquiera de las dos, se completa en ambas.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 145c570782bd4727
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en una tarea de The Machine cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- Se añadió en la última semana.

El resto de tu lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), pero no crea ninguna tarea de The Machine. Una tarea se convierte en una tarea de The Machine cuando vence.

El título y la fecha de vencimiento siguen siendo los tuyos. The Machine completa el resto, como con cualquier tarea que añadas.

Los proyectos compartidos quedan fuera, al igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea se asigna a Trabajo o Personal según el tema, igual que una tarea que añadas. Las tareas que pongas en **Trabajo - The Machine** o **Personal - The Machine** van a esa categoría. Muévelas a la otra y la tarea de The Machine también se moverá. Todoist nunca se comparte con un Fleet de trabajo.

## Hecho en cualquiera de las dos apps

- Si completas una tarea en Todoist, su tarea de The Machine se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea periódica, su tarea de The Machine se cierra por esa vez; si la mueves a otro día, su tarea también se mueve.
- Si vuelves a abrir una tarea en Todoist, su tarea de The Machine también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea de The Machine se actualiza.
- Si mueves una tarea a un día posterior en Todoist, su tarea de The Machine se pospone hasta entonces. Si la mueves a hoy o a una fecha anterior, la tarea pospuesta vuelve a aparecer. Las tareas con la opción Enviar más tarde conservan la hora.
- Si eliminas una tarea en Todoist, la tarea de The Machine se queda aquí, pero deja de estar vinculada a la tarea de Todoist.

## Tus tareas de The Machine en Todoist

Tus tareas abiertas también aparecen en Todoist, incluidas las pospuestas y las que están en espera, con su título y fecha de vencimiento: las tareas personales, en un proyecto llamado **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Las tareas cuya categoría aún no está clara van a Trabajo y se mueven cuando se determina su categoría.

En el plan gratuito de Todoist, si no queda espacio para otro proyecto, las tareas van a la Bandeja de entrada. También van allí si compartes ese proyecto. Cada tarea tiene un enlace **Abrir en The Machine** en su descripción. Si haces una copia sin ese enlace, se le añade la etiqueta **machine**.

Cuando pospones una tarea, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Cuando está esperando a otras personas, su copia se mueve a la fecha en que toca hacer seguimiento. La fecha de vencimiento de la tarea se mantiene como fecha límite (con Todoist Pro y Business, a menos que ya tenga una fecha límite tuya) o como una línea «Vence» en su descripción. En **Para ti** solo aparecen las tareas que haya añadido tu Machine.

En cada proyecto, tu Machine añade tres secciones, en el mismo orden que tus tareas en The Machine: **Te necesita** arriba, luego **En espera** y, por último, **Más tarde** (pospuestas), cada una con la fecha en que vuelve a aparecer. Se crean una vez y nunca se eliminan, y tus propias secciones se mantienen tal como están. Si arrastras una copia a otro lugar, se queda allí hasta que su tarea pase a otra sección.

Las tareas que parecen completadas se marcan como hechas en Todoist y vuelven a abrirse si reaparecen. Si cambias aquí el título, también cambia en la copia, a menos que hayas cambiado el título en Todoist desde entonces. En ese caso, prevalece el de Todoist.

Los mensajes de la tarea se quedan aquí. Si ya tenías un proyecto llamado **The Machine**, pasa a llamarse **Trabajo - The Machine**, con sus tareas.

- Si mueves una copia a un día posterior en Todoist, su tarea de The Machine se pospone hasta entonces y conserva su fecha de vencimiento.
- Si completas una tarea o la marcas como «No hace falta» aquí, también se completa en Todoist, incluso si es una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada de Todoist.
- Si eliminas la copia en Todoist, su tarea de The Machine se cierra como «No hace falta», con la opción **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si completas una tarea en Todoist, su tarea de The Machine también se cierra aquí, igual que con tus propias tareas.

Si tienes conectadas varias apps de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas de The Machine. Si completas una tarea en una app, se cierra aquí y también se cierran sus copias en las demás apps.

Para desactivar esta opción, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarla, solo se enviará a Todoist lo que decidas a partir de ese momento.

## Conectarlo

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión al momento y aparece tu cuenta de Todoist.

No te pregunta si es para Trabajo o Personal: la tarjeta muestra **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia el token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Todoist y ve a **Detalles**. Después, pulsa **Desconectar**. Lo que ya se haya importado se queda y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist, ve a **Ajustes**, **Integraciones**, **Conectado** y elimina The Machine. Si usaste un token, restablécelo en **Desarrollador**.
