---
title: Todoist
area: connections
summary: Las tareas de Todoist que importan ahora se convierten en tareas pendientes, y tus tareas pendientes también aparecen en Todoist. Si marcas una como hecha en un sitio, también queda hecha en el otro.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 8c4c8b693b463b2e
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en tarea pendiente cuando importa ahora:

- Vence hoy o venció en las dos últimas semanas.
- Se añadió durante la última semana.

El resto de tu lista queda en segundo plano: ayuda a responder preguntas y a completar tu [Graph](graph.md), pero no se convierte en tarea pendiente. Una tarea se convierte en tarea pendiente cuando vence.

El título sigue siendo tuyo, igual que la fecha de vencimiento. The Machine completa el resto, como con cualquier tarea pendiente que añadas.

Los proyectos compartidos quedan fuera, al igual que las tareas que haya añadido otra persona o que te haya asignado.

## Hecho en cualquiera de los dos lados

- Hecha en Todoist: la tarea pendiente se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea periódica, la tarea pendiente se cierra solo para esa ocasión; si la cambias a otro día, la tarea pendiente también se mueve.
- Vuelta a abrir en Todoist: la tarea pendiente vuelve a abrirse.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea pendiente se actualiza.
- Si la eliminas en Todoist, la tarea pendiente se queda aquí, pero deja de estar vinculada a esa tarea.

## Tus tareas pendientes en Todoist

Tus tareas pendientes de **Para ti** también aparecen en Todoist, con la etiqueta **Machine** y su fecha de vencimiento: las personales, en un proyecto llamado **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Si aún no se sabe a qué área pertenece una tarea pendiente, se añade a Trabajo y se mueve cuando se determina el área.

Con el plan gratuito de Todoist, si no hay espacio para otro proyecto, las tareas se añaden a la bandeja de entrada. También se añaden allí si compartes ese proyecto. Cada una incluye un enlace a su tarea pendiente y a su chat.

Cuando una tarea pendiente deja de estar en **Para ti** (porque está esperando a otras personas o la pospones), su copia se marca como hecha en Todoist y vuelve a abrirse cuando la tarea pendiente regresa. Los mensajes de la tarea pendiente se quedan aquí. Un proyecto llamado **The Machine** que ya existía pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si la marcas como hecha o como **No hace falta** aquí, también se marca como hecha en Todoist, incluso si es una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada de Todoist.
- Si eliminas la copia en Todoist, la tarea pendiente se cierra como **No hace falta**, con **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si la marcas como hecha en Todoist, la tarea pendiente se cierra aquí, igual que con tus propias tareas.

Para detener esto, desactiva **Puede hacer cosas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento. Si tienes conectada una sola aplicación de tareas, recibirá todas tus tareas pendientes. Si tienes varias (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibirá las de su propia área. Si hay dos en la misma área, las recibirá la primera.

## Conectarla

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Todoist. En tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba la sesión al momento y aparece tu cuenta de Todoist.

Elige **Trabajo** o **Personal**, como con cualquier conexión. Sus tareas se convertirán en tareas pendientes de esa área.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. En tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitarla

- En el panel: **Conexiones**, abre Todoist y selecciona **Detalles** y, después, **Desconectar**. Lo que ya haya importado se queda aquí y nada cambia en Todoist. Tu Machine olvida la sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist: **Ajustes**, **Integraciones**, **Conectado** y, después, elimina The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
