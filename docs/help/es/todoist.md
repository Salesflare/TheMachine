---
title: Todoist
area: connections
summary: Tus tareas de Todoist que importan ahora aparecen aquí, y las tareas que añades aquí también aparecen en Todoist. Si completas una en cualquiera de los dos sitios, queda completada en ambos.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 996ce0845bc84f5a
---
## Qué lee

Tus propias tareas de Todoist. Una tarea pasa a ser una tarea aquí cuando importa ahora:

- Vence hoy o venció en las últimas dos semanas.
- La añadiste en la última semana.

El resto de tu lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), pero no aparece como tarea. Una tarea pasa a aparecer aquí cuando vence.

El título sigue siendo tuyo, igual que la fecha de vencimiento. The Machine completa el resto, como con cualquier tarea que añadas.

Los proyectos compartidos quedan fuera, igual que las tareas que haya añadido otra persona o que te hayan asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea va a Trabajo o a Personal según el tema, igual que una tarea que añadas. Si pones una tarea en **Trabajo - The Machine** o **Personal - The Machine**, irá a esa categoría. Si la mueves a la otra, la tarea correspondiente también se mueve. Todoist nunca se comparte con un Fleet de trabajo.

## Completadas en cualquiera de los dos sitios

- Si la marcas como completada en Todoist, la tarea correspondiente se cierra automáticamente. **Deshacer** la vuelve a abrir. Si completas allí una tarea periódica, la tarea correspondiente se cierra solo para esa ocasión. Si la cambias a otro día, la tarea correspondiente también se mueve.
- Si la vuelves a abrir en Todoist, la tarea correspondiente también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, la tarea correspondiente se actualiza.
- Si la eliminas en Todoist, la tarea correspondiente se queda aquí, pero deja de estar vinculada a esa tarea.

## Tus tareas en Todoist

Tus tareas de **Para ti** también aparecen en Todoist, con la etiqueta **machine** y su fecha de vencimiento: las personales, en un proyecto llamado **Personal - The Machine**; las de trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Si todavía no se sabe a qué área pertenece una tarea, va a Trabajo y se mueve cuando se determina el área.

En el plan gratuito de Todoist, si no hay sitio para otro proyecto, las tareas van a tu bandeja de entrada. También van allí si compartes ese proyecto. Cada una incluye un enlace a la tarea correspondiente y a su chat.

Cuando una tarea deja de estar en **Para ti** (porque está pendiente de otras personas o porque la pospones), su copia se marca como completada en Todoist. Se vuelve a abrir cuando la tarea vuelve a aparecer aquí. Los mensajes de la tarea se quedan aquí. Si ya había un proyecto llamado **The Machine**, pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si marcas una tarea como **Hecho** o **No hace falta** aquí, también se completa en Todoist, incluso si es una tarea tuya. **Deshacer** la vuelve a abrir allí. No se elimina nada de Todoist.
- Si eliminas la copia en Todoist, la tarea correspondiente se cierra como **No hace falta**, con **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de cambiarla.
- Si la marcas como completada en Todoist, la tarea correspondiente también se cierra aquí, igual que ocurre con tus propias tareas.

Si tienes conectadas varias aplicaciones de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas. Si completas una en una aplicación, la tarea se cierra aquí y también se cierran sus copias en las otras aplicaciones.

Para evitarlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviarán a Todoist las tareas que decidas a partir de ese momento.

## Conéctala

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. También puedes ir a **Más fuentes** y seleccionar Todoist en la página de configuración de una Machine alojada: app.themachine.computer/setup. Si usas tu propio ordenador, primero vincula tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión al momento y aparece tu cuenta de Todoist.

No te pregunta si es Trabajo o Personal: su tarjeta muestra **Trabajo y personal**.

## Pega un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quita la conexión

- En el panel: **Conexiones**, abre Todoist y selecciona **Detalles** y **Desconectar**. Lo que ya se haya importado se queda, y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revoca el acceso en Todoist

En Todoist, ve a **Ajustes**, **Integraciones**, **Conectado** y quita The Machine. Si usaste un token, cámbialo en **Desarrollador**.
