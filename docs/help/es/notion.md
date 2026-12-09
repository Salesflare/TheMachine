---
title: Notion
area: connections
summary: Tus páginas, comentarios, menciones y tareas de Notion asignadas a ti. Las respuestas, páginas nuevas, ediciones y tareas marcadas como hechas esperan tu visto bueno.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 676fcb14df724776
---
## Qué lee

Las páginas que puede ver tu conexión con Notion. Incluye:

- Comentarios en tus páginas, respuestas en conversaciones en las que participas y comentarios en los que te mencionan. Los que requieren tu atención se convierten en tareas.
- Elementos de bases de datos asignados a ti, con fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando el elemento se marca como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que hayas escrito o editado en los últimos 2 días, con su texto. Una casilla sin marcar, una acción pendiente o un seguimiento después de una reunión pueden convertirse en tareas. El resto sirve de contexto.
- Páginas nuevas que otras personas añadan y que puedas ver, con su texto. En una base de datos, solo las filas que haya creado una app, como una app de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas de transcripciones que genere una app de notas, por ejemplo, como filas en una base de datos de reuniones. Aparecen en la reunión de **Calendario**, marcadas como **Desde Notion**, igual que las notas de Zoom o Granola. Solo las acciones pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven de contexto.
- Un aviso discreto cuando alguien cambia una página que pediste que modificaran. Nunca hace vibrar el móvil.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee las páginas relacionadas con ella, solo en el área de la tarea. Si hay un archivo en una página, solo ve su nombre. Busca páginas por el título, no por los archivos que contienen.

Cuando una tarea menciona algo que quizá hayas anotado, como una decisión, un precio o un plan, tu Machine busca una vez en tus páginas, también en las más antiguas, por su título.

La primera sincronización incluye los últimos 7 días. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no la comparte, solo se vinculan si su nombre completo coincide exactamente con el de una persona de tu Graph.

Para usarlo solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página, solo mientras trabaja en ella. De un archivo que haya en una página, solo ve el nombre. Busca páginas por el título, no por los archivos que contienen.

Estas acciones esperan tu visto bueno en la tarea correspondiente:

- Responder a un comentario en su conversación.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después; luego, pulsa **Guardar**. Solo escribe en la página tal como la viste. Si alguien la ha cambiado entretanto, no escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tengas asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve páginas.

## Conectarlo

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. En tu propio ordenador, primero tienes que vincularla a tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas que puede ver, y permite el acceso.
3. Al volver a The Machine, comprobará el inicio de sesión enseguida y mostrará el nombre del espacio de trabajo.

Para añadir otro espacio de trabajo, vuelve a añadir Notion.

## Pegar un token en su lugar

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abrirá su página de integraciones: crea una integración interna, permite leer e insertar contenido y comentarios, y leer la información de usuario, incluidas las direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración en Notion, en **Conexiones** de cada página. En tu propio ordenador, `assistant connect notion` también te lo pide.

## Quitarla

- En el panel: **Conexiones**, abre Notion, pulsa **Detalles** y luego **Desconectar**. Lo que ya haya importado se queda.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Notion en la página de configuración.

## Revocar el acceso en Notion

En Notion: **Ajustes**, **Conexiones** y, después, desconecta The Machine. Si usas un token, elimina la integración en la página de integraciones.
