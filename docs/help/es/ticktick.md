---
title: TickTick
area: connections
summary: Importa tus tareas de TickTick y mantenlas al día con tus tareas pendientes.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## Conectar TickTick

En **Conexiones**, elige **+ Añadir** y luego **TickTick**. Elige **Iniciar sesión con TickTick** si está disponible. También puedes abrir **Ajustes** en TickTick, elegir **Cuenta** y luego **Token de API**. Copia el token y pégalo en The Machine. Elige **Añadir otro** para conectar otra cuenta. The Machine rechaza los inicios de sesión que reconoce como ya conectados.

Si TickTick establece una fecha de caducidad para tu inicio de sesión, la conexión te pide que vuelvas a conectarla una semana antes de que caduque. Vuelve a conectarla con la misma cuenta de TickTick. Si The Machine no puede verificar que sea la misma cuenta, conserva el inicio de sesión anterior y te pide que añadas otra cuenta.

Si The Machine se hizo cargo de tu conexión de TickTick creada por tu cuenta, seguirá leyendo solo las tareas. Activa **Añadir y cerrar tareas** o vuelve a conectar la cuenta para sincronizar los cambios.

Cuando desconectas TickTick, The Machine elimina el inicio de sesión guardado y pide a TickTick que lo revoque. El token de API que pegaste sigue siendo válido en TickTick hasta que lo sustituyas allí.

## Qué se importa

The Machine lee las tareas abiertas de tus proyectos y de la Bandeja de entrada, incluidas las tareas sin fecha. No se importan los proyectos compartidos, las tareas asignadas a otra persona ni las notas. Las copias de The Machine no vuelven a aparecer como tareas nuevas.

Las tareas que vencen hoy o que vencieron en las últimas dos semanas se convierten en tareas pendientes. También se convierten las tareas que se detectan por primera vez después de la comprobación inicial.

Al marcar una tarea como hecha en TickTick, normalmente se cierra la tarea pendiente vinculada en uno o dos minutos, también en el caso de las tareas recurrentes. Si cambias o saltas la fecha de una tarea recurrente sin marcarla como hecha, solo cambia la fecha.

## Qué se sincroniza con TickTick

Si activas **Añadir y cerrar tareas**, las demás tareas pendientes se copian en **Trabajo - The Machine** o **Personal - The Machine**. Cada copia incluye el título, la fecha y, si está disponible, un enlace a la tarea original. The Machine nunca elimina nada de TickTick.

Los estados Hecho y No hace falta, así como volver a abrir una tarea, se sincronizan cuando TickTick lo permite. Si cambias el nombre o la fecha en TickTick, el cambio se refleja en la tarea pendiente. Posponer una copia cambia su fecha de vencimiento, pero no modifica la fecha de inicio, la zona horaria ni la opción de todo el día. Cuando vuelve a aparecer, recupera su fecha de vencimiento anterior, salvo que la hayas cambiado en TickTick.

Si eliminas tu propia tarea en TickTick, la tarea pendiente se conserva aquí y se desvincula. Si eliminas una copia, la tarea pendiente puede pasar a No hace falta cuando The Machine pueda confirmar que se eliminó. Si no puede saber si la tarea se eliminó o dejó de estar visible, no modifica la tarea pendiente.

Si una tarea se mueve a otro proyecto privado, conserva el vínculo cuando The Machine detecta el cambio. Al archivar un proyecto, se pausan sus vínculos hasta que lo desarchives. The Machine deja de seguir las tareas de un proyecto que pasa a ser compartido.

## Qué no puede hacer The Machine en TickTick

The Machine puede ordenar las copias de un proyecto, pero TickTick no permite organizarlas en secciones. Las comprobaciones completas se realizan aproximadamente cada cinco minutos. Si una comprobación no puede confirmar qué ocurrió con una tarea, The Machine no modifica la tarea pendiente.

En el caso de una tarea recurrente, The Machine espera a que ya no puedas deshacer la acción Hecho antes de completar esa repetición en TickTick. No termina la serie. TickTick no permite que The Machine deshaga una repetición completada. Si una repetición completada podría pertenecer a más de una serie, The Machine no modifica la tarea pendiente, salvo que la fecha de vencimiento anterior permita identificar la serie.

La extensión de navegador The Machine: Tasks no añade botones a TickTick.
