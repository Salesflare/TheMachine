---
title: Todoist
area: connections
summary: Tus tareas de Todoist que importan ahora se convierten en tareas pendientes, y tus tareas pendientes también aparecen en Todoist. Si completas una en cualquiera de las dos apps, se completa en ambas.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 81f036bf9ce3e83f
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en una tarea pendiente cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- La añadiste en la última semana.

El resto de tu lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), pero no se convierte en tarea pendiente. Una tarea se convierte en tarea pendiente cuando vence.

El título sigue siendo el que le diste, igual que la fecha de vencimiento. The Machine completa el resto, como hace con cualquier tarea pendiente que añadas.

Los proyectos compartidos quedan fuera, al igual que las tareas que haya añadido otra persona o que te haya asignado.

## Completar en cualquiera de las dos apps

- Si la completas en Todoist, la tarea pendiente se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea recurrente, su tarea pendiente se cierra esa vez; si la cambias a otro día, su tarea pendiente también se mueve.
- Si la vuelves a abrir en Todoist, también se vuelve a abrir la tarea pendiente.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea pendiente se actualiza.
- Si la eliminas en Todoist, la tarea pendiente se queda aquí, desvinculada de la tarea.

## Tus tareas pendientes en Todoist

Tus tareas pendientes de **Para ti** también aparecen en Todoist con la etiqueta **machine** y su fecha de vencimiento: las de **Personal** en un proyecto llamado **Personal - The Machine** y las de **Trabajo** en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Si todavía no se sabe a qué área pertenece una tarea pendiente, se añade a Trabajo y se mueve cuando se determina el área.

Con el plan gratuito de Todoist, si no queda espacio para otro proyecto, las tareas se añaden a tu Bandeja de entrada. También se añaden allí si compartes ese proyecto. Cada una incluye un enlace a la tarea pendiente y a su chat.

Cuando una tarea pendiente deja de estar en **Para ti** (porque está esperando a otras personas o porque la pospones), su copia se marca como completada en Todoist. Se vuelve a abrir cuando la tarea pendiente vuelve a **Para ti**. Los mensajes de la tarea pendiente se quedan aquí. Si ya tenías un proyecto llamado **The Machine**, pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si aquí marcas una tarea como Hecho o No hace falta, su tarea también se completa en Todoist, incluso si es una de tus propias tareas. **Deshacer** la vuelve a abrir allí. No se elimina nada de Todoist.
- Si eliminas la copia en Todoist, la tarea pendiente se cierra como No hace falta, con **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si la completas en Todoist, su tarea pendiente se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias apps de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas pendientes. Si completas una en una app, la tarea pendiente se cierra aquí y también sus copias en las demás apps.

Para detener esto, desactiva **Puede hacer cosas** en **Detalles**. Tus tareas seguirán llegando. Cuando vuelvas a activarlo, solo se enviará a Todoist lo que decidas a partir de ese momento.

## Conectarla

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, vincúlala primero con tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, comprobará de inmediato que has iniciado sesión y mostrará tu cuenta de Todoist.

Elige **Trabajo** o **Personal**, como con cualquier conexión. Sus tareas se convertirán en tareas pendientes de esa área.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. En Todoist, ve a **Ajustes**, **Integraciones**, **Desarrollador**: copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pedirá.

## Quitar la conexión

- En el panel: **Conexiones**, abre Todoist y ve a **Detalles**. Después, pulsa **Desconectar**. Lo que ya se haya importado se queda, y nada cambia en Todoist. Tu Machine olvidará el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist, ve a **Ajustes**, **Integraciones**, **Conectado** y elimina The Machine. Si usaste un token, restablécelo en **Desarrollador**.
