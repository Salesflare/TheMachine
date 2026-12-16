---
title: TickTick
area: connections
summary: Añade tus tareas de TickTick y mantenlas sincronizadas con tus tareas.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## Conecta TickTick

En **Conexiones**, elige **+ Añadir** y luego **TickTick**. Elige **Iniciar sesión con TickTick** si aparece la opción. También puedes abrir **Ajustes** de TickTick, elegir **Cuenta** y luego **Token de API**. Copia el token y pégalo en The Machine. Elige **Añadir otro** para conectar otra cuenta. The Machine rechaza los inicios de sesión que reconoce como ya conectados.

Si TickTick asigna una fecha de caducidad a tu inicio de sesión, la conexión te pedirá que vuelvas a conectarte una semana antes de que caduque. Vuelve a conectarte con la misma cuenta de TickTick. Si The Machine no puede verificar que sea la misma cuenta, conserva el inicio de sesión anterior y te pide que añadas otra cuenta.

Si The Machine se hizo cargo de tu conexión de TickTick creada por tu cuenta, seguirá leyendo solo tareas. Activa **Añadir y cerrar tareas** o vuelve a conectar la cuenta para sincronizar los cambios.

Al desconectar TickTick, The Machine elimina el inicio de sesión guardado y pide a TickTick que lo revoque. El token de API que pegaste seguirá siendo válido en TickTick hasta que lo sustituyas allí.

## Qué se importa

The Machine lee las tareas abiertas de tus proyectos y de la Bandeja de entrada, incluidas las tareas sin fecha. No se importan los proyectos compartidos, las tareas asignadas a otra persona ni las notas. Las copias de The Machine no vuelven a importarse como tareas nuevas.

Las tareas que vencen hoy o que vencieron en las últimas dos semanas se convierten en tareas. También se convierten las tareas que aparecen por primera vez después de la comprobación inicial. TickTick no le indica a The Machine cuándo se creó una tarea, así que no puede saber qué tareas sin fecha eran nuevas antes de que conectaras la cuenta.

## Qué se sincroniza de vuelta

Si **Añadir y cerrar tareas** está activado, se crean copias de tus demás tareas en **Trabajo - The Machine** o **Personal - The Machine**. Cada copia incluye el título, la fecha y, si está disponible, un enlace a la tarea original. The Machine nunca elimina nada de TickTick.

Los estados Hecho y No hace falta, así como la reapertura de una tarea, se sincronizan cuando TickTick lo permite. Si cambias el título o la fecha en TickTick, el cambio se refleja en la tarea de aquí. Si pospones una copia, se cambia su fecha de vencimiento, pero no la fecha de inicio, la zona horaria ni la opción de día completo. Cuando vuelve a aparecer, recupera su fecha de vencimiento anterior, a menos que la hayas cambiado en TickTick.

Si eliminas tu propia tarea en TickTick, la tarea de aquí se conserva y se desvincula. Si eliminas una copia, la tarea puede pasar a No hace falta cuando The Machine pueda confirmar que se eliminó. Si no puede determinar si la tarea se eliminó o dejó de estar visible, no cambia la tarea de aquí.

Si una tarea se mueve a otro proyecto privado, conserva su vínculo cuando The Machine detecta el cambio. Al archivar un proyecto, sus vínculos se pausan hasta que lo desarchives. The Machine deja de seguir las tareas de los proyectos que pasan a ser compartidos.

## Lo que TickTick no permite hacer a The Machine

The Machine puede ordenar las copias dentro de un proyecto, pero TickTick no permite colocarlas en secciones. Las comprobaciones se realizan aproximadamente cada cinco minutos. Si una comprobación solo devuelve parte del historial, The Machine no intenta adivinar qué tareas se completaron o eliminaron.

Si una tarea se repite, The Machine espera hasta que ya no puedas deshacer la acción Hecho antes de completar esa repetición en TickTick. No finaliza la serie. TickTick no permite a The Machine deshacer una repetición completada ni asociarla siempre con la siguiente.

La extensión de navegador The Machine: Tasks no añade botones a TickTick.
