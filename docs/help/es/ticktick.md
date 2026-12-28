---
title: TickTick
area: connections
summary: Importa tus tareas de TickTick y mantenlas sincronizadas con tus tareas pendientes.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 09ba3d17b03bb4af
---
## Conectar TickTick

En **Conexiones**, abre **Proyectos y tareas** y luego **TickTick**. Elige **Iniciar sesión con TickTick** si aparece. También puedes abrir **Ajustes** en TickTick y seleccionar **Cuenta** y luego **Token de API**. Copia el token y pégalo en The Machine. Elige **Añadir otro** para añadir una cuenta distinta. The Machine rechaza los inicios de sesión que reconoce como ya conectados.

Si TickTick establece una fecha de caducidad para tu inicio de sesión, la conexión te pedirá que vuelvas a conectarte una semana antes de que caduque. Vuelve a conectarte con la misma cuenta de TickTick. Si The Machine no puede verificar que sea la misma cuenta, conserva el inicio de sesión anterior y te pide que añadas otra cuenta.

Si The Machine se hizo cargo de tu conexión personalizada con TickTick, seguirá leyendo únicamente las tareas. Activa **Añadir y cerrar tareas** o vuelve a conectarte para sincronizar los cambios.

Al desconectar TickTick, The Machine elimina el inicio de sesión guardado y pide a TickTick que lo revoque. El token de API que pegaste sigue siendo válido en TickTick hasta que lo sustituyas allí.

## Qué se importa

The Machine lee las tareas abiertas de tus proyectos y de la bandeja de entrada, incluidas las que no tienen fecha. No incluye los proyectos compartidos, las tareas asignadas a otras personas ni las notas. Las copias de The Machine no vuelven como tareas nuevas.

Las tareas que vencen hoy o vencieron en las últimas dos semanas se convierten en tareas pendientes. También lo hace cualquier tarea nueva que detecte después de la primera comprobación.

Al marcar una tarea como completada en TickTick, normalmente se cierra su tarea pendiente vinculada en uno o dos minutos, también si es una tarea recurrente. Si cambias u omites la fecha de una tarea recurrente sin marcarla como completada, solo cambia la fecha.

## Qué se sincroniza con TickTick

Con **Añadir y cerrar tareas** activado, las demás tareas pendientes se copian en **Work - The Machine** o **Personal - The Machine**. La copia incluye el título, la fecha y, si está disponible, un enlace de vuelta. The Machine nunca elimina nada en TickTick.

Los estados Hecho y No hace falta, y la reapertura, se sincronizan cuando TickTick lo permite. Los cambios de título o de fecha en TickTick se reflejan en la tarea pendiente. Si pospones una copia, cambia su fecha de vencimiento, pero no su fecha de inicio, zona horaria ni la opción de día completo. Cuando vuelve, también vuelve su fecha de vencimiento anterior, a menos que la hayas cambiado en TickTick.

Si eliminas tu propia tarea en TickTick, la tarea pendiente permanece aquí y se rompe el vínculo. Si eliminas una copia, la tarea pendiente puede pasar a No hace falta cuando The Machine confirma la eliminación. Si no puede saber si una tarea se eliminó o simplemente dejó de estar visible, no modifica la tarea pendiente.

Si una tarea se mueve a otro proyecto privado, conserva el vínculo cuando The Machine detecta el cambio. Al archivar un proyecto, se pausan sus vínculos hasta que lo desarchives. The Machine deja de seguir las tareas de los proyectos que pasan a ser compartidos.

## Lo que TickTick no permite hacer a The Machine

The Machine puede ordenar las copias dentro de un proyecto, pero TickTick no permite colocarlas en secciones. Las comprobaciones completas se ejecutan aproximadamente cada cinco minutos. Si una comprobación no puede confirmar qué ocurrió con una tarea, The Machine no modifica la tarea pendiente.

En el caso de una tarea recurrente, The Machine espera hasta que ya no puedas deshacer el estado Hecho para completar esa ocurrencia en TickTick. No pone fin a la serie. TickTick no permite que The Machine deshaga una ocurrencia completada. Si una ocurrencia completada podría corresponder a más de una serie, The Machine no modifica la tarea pendiente, a menos que la fecha de vencimiento anterior permita determinarlo.

La extensión de navegador The Machine: Tasks no añade botones a TickTick.
