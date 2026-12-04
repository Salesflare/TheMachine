---
title: Todoist
area: connections
summary: Tus tareas de Todoist que importan ahora se convierten en tareas, y tus tareas aparecen en Todoist. Si marcas una como hecha en cualquiera de los dos sitios, también queda hecha en el otro.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76846a55ac5e2b7
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en una tarea cuando toca ocuparse de ella:

- Vence hoy o venció en las dos últimas semanas.
- La añadiste en la última semana.

El resto de tu lista queda en segundo plano: ayuda a responder preguntas y completar tu [Graph](graph.md), pero no genera tareas. Una tarea se convierte en tarea cuando llega su fecha de vencimiento.

El título y la fecha de vencimiento siguen siendo los que elegiste. The Machine completa el resto, como con cualquier tarea que añadas.

No se incluyen los proyectos compartidos ni las tareas que otra persona haya añadido o te haya asignado.

## Hecho en cualquiera de los dos sitios

- Al marcar una tarea como hecha en Todoist, la tarea correspondiente se cierra automáticamente. **Deshacer** vuelve a abrirla. Si completas allí una tarea periódica, la tarea correspondiente se cierra para esa ocasión. Si la pasas a otro día, la tarea también se mueve.
- Si vuelves a abrir una tarea en Todoist, la tarea correspondiente vuelve a abrirse.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea correspondiente también se actualiza.
- Si eliminas una tarea en Todoist, la tarea correspondiente se queda aquí, pero deja de estar vinculada a ella.

## Tus tareas en Todoist

Las tareas nuevas del área de la conexión (**Trabajo** o **Personal**) también aparecen en Todoist, en un proyecto llamado **The Machine**, con la etiqueta **machine** y su fecha de vencimiento. En el plan gratuito de Todoist, si no hay sitio para otro proyecto, aparecen en tu Bandeja de entrada. También aparecen ahí si compartes ese proyecto. Cada una tiene un enlace a la tarea correspondiente y a su chat.

Los mensajes de la tarea se quedan aquí. Las tareas cuyo área no está clara no se incluyen.

- Si marcas una tarea como Hecho o No hace falta aquí, también se completa en Todoist, incluso si es una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada en Todoist.
- Si eliminas la copia en Todoist, la tarea se cierra aquí como No hace falta. Puedes **Deshacer** la acción.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de hacer cambios en ella.
- Si completas una tarea en Todoist, también se cierra aquí, igual que si fuera una de tus propias tareas.

Para evitarlo, desactiva **Puede hacer cosas** en **Detalles**. Tus tareas seguirán sincronizándose. Si vuelves a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento. Si tienes dos conexiones de Todoist en una misma área, las copias van a la primera.

## Conecta Todoist

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincula tu Machine a tu cuenta.
2. Pulsa **Inicia sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, comprueba de inmediato que has iniciado sesión y muestra tu cuenta de Todoist.

Elige **Trabajo** o **Personal**, como con cualquier conexión. Sus tareas se convierten en tareas de esa área.

## Pega un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quita la conexión

- En el panel: **Conexiones**, abre Todoist y ve a **Detalles**. Después, pulsa **Desconectar**. Lo que ya se haya importado se queda aquí y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a la conexión en la página de configuración.

## Revoca el acceso en Todoist

En Todoist, ve a **Ajustes**, **Integraciones**, **Conectado** y quita The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
