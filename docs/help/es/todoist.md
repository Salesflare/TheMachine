---
title: Todoist
area: connections
summary: Las tareas de Todoist que importan ahora se convierten en tareas, y tus tareas también aparecen en Todoist. Si marcas una como hecha en cualquiera de los dos sitios, se marca como hecha en ambos.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: e96272ef8c814986
---
## Qué lee

Tus propias tareas de Todoist. Una tarea se convierte en tarea cuando importa ahora:

- Vence hoy o venció en las dos últimas semanas.
- Se añadió en la última semana.

El resto de la lista queda en segundo plano: sirve para responder preguntas y completar tu [Graph](graph.md), pero no se convierte en tarea. Una tarea se convierte en tarea cuando vence.

El título y la fecha de vencimiento siguen siendo los que has puesto. Tu Machine completa el resto, como con cualquier tarea que añadas.

Los proyectos compartidos quedan fuera, al igual que las tareas que haya añadido otra persona o que te haya asignado.

Todoist incluye tanto Trabajo como Personal, así que cada tarea se asigna a Trabajo o a Personal según el tema, igual que las tareas que añades. Una tarea que pongas en **Trabajo - The Machine** o **Personal - The Machine** se asigna a esa área. Si la mueves a la otra, su tarea también se mueve. Todoist nunca se comparte con un Fleet de trabajo.

## Si la marcas como hecha en cualquiera de los dos sitios

- Si la marcas como hecha en Todoist, su tarea se cierra automáticamente. **Deshacer** vuelve a abrirla. Si marcas como hecha una tarea recurrente allí, su tarea se cierra por esa vez. Si la mueves a otro día, su tarea también se mueve.
- Si la vuelves a abrir en Todoist, su tarea también se vuelve a abrir.
- Si cambias el título o la fecha de vencimiento en Todoist, se actualizan en su tarea.
- Si la mueves a un día posterior en Todoist, su tarea se pospone hasta entonces. Si la mueves a hoy o a un día anterior, la tarea pospuesta vuelve a aparecer. Una tarea con la opción Enviar más tarde conserva la hora.
- Si la eliminas en Todoist, su tarea sigue aquí, pero deja de estar vinculada a esa tarea.

## Tus tareas en Todoist

Tus tareas abiertas también aparecen en Todoist, incluidas las pospuestas y las que están en espera, con la etiqueta **machine** y su fecha de vencimiento: las de Personal, en un proyecto llamado **Personal - The Machine**; las de Trabajo, en **Trabajo - The Machine**. Puedes cambiar el nombre de estos proyectos. Una tarea cuya área aún no está clara se asigna a Trabajo y se mueve cuando se determina el área.

En el plan gratuito de Todoist, si no hay espacio para otro proyecto, las tareas van a la Bandeja de entrada. También van allí si compartes ese proyecto. Cada una incluye un enlace a su tarea y a su chat.

Si pospones una tarea, su copia sigue abierta y se mueve al día en que vuelve a aparecer. Si está en espera de otras personas, su copia lleva la etiqueta **en espera** y se mueve al momento en que toca hacer un seguimiento. La fecha de vencimiento de la tarea sigue siendo la fecha límite de la tarea (en Todoist Pro y Business, salvo que tenga una fecha límite propia) o aparece en una línea «Vence» de su descripción. En **Para ti**, solo aparece lo que haya añadido tu Machine.

Una tarea que parece hecha se marca como completada en Todoist y vuelve a abrirse si reaparece. Si cambias el título aquí, también se actualiza en su copia, salvo que hayas cambiado el título en Todoist desde entonces. En ese caso, prevalece el tuyo.

Los mensajes de la tarea se quedan aquí. Un proyecto anterior llamado **The Machine** pasa a llamarse **Trabajo - The Machine**, junto con sus tareas.

- Si mueves una copia a un día posterior en Todoist, su tarea se pospone hasta entonces y conserva su fecha de vencimiento.
- Si marcas una tarea como hecha o como No hace falta aquí, también se marca como hecha en Todoist, incluso si es una de tus propias tareas. **Deshacer** vuelve a abrirla allí. No se elimina nada de Todoist.
- Si eliminas la copia en Todoist, su tarea se cierra como No hace falta, con la opción **Deshacer**.
- Si mueves una tarea a un proyecto compartido o se la asignas a otra persona, tu Machine deja de modificarla.
- Si marcas una tarea como hecha en Todoist, su tarea también se cierra aquí, igual que las tuyas.

Si conectas varias apps de tareas (Todoist y Microsoft To Do, o dos cuentas de Todoist), cada una recibe todas las tareas. Si marcas una como hecha en una app, se cierra aquí y también se cierran sus copias en las demás apps.

Para detenerlo, desactiva **Añadir y cerrar tareas** en **Detalles**. Tus tareas seguirán llegando. Si vuelves a activarlo, solo se enviarán a Todoist las tareas que decidas a partir de ese momento.

## Conectarlo

1. En el panel: **Conexiones**, **+ Añadir**, Todoist. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Todoist. Si usas tu propio ordenador, primero vincúlalo con tu cuenta.
2. Pulsa **Iniciar sesión con Todoist** y permite el acceso.
3. Al volver a The Machine, se comprueba el inicio de sesión enseguida y se muestra tu cuenta de Todoist.

No te pregunta si es Trabajo o Personal: en su tarjeta aparece **Trabajo y personal**.

## Pegar un token de API

En **O pega un token de API**, pulsa **Consigue tu token**. Todoist abre **Ajustes**, **Integraciones**, **Desarrollador**. Copia tu token de API, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect todoist` también te lo pide.

## Quitarla

- En el panel: **Conexiones**, abre Todoist y ve a **Detalles**. Luego pulsa **Desconectar**. Lo que ya se haya importado se queda y nada cambia en Todoist. Tu Machine olvida el inicio de sesión.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Todoist en la página de configuración.

## Revocar el acceso en Todoist

En Todoist, ve a **Ajustes**, **Integraciones**, **Conectado** y quita The Machine. Si pegaste un token, restablécelo en **Desarrollador**.
