---
title: Notion
area: connections
summary: Tus páginas, comentarios, menciones y tareas de Notion asignadas a ti. Las respuestas, páginas nuevas, ediciones y tareas marcadas como hechas esperan tu visto bueno.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6d9c5670e851266b
---
## Qué lee

Las páginas que puede ver tu conexión con Notion. Incluye:

- Comentarios en tus páginas, respuestas en conversaciones en las que participas y comentarios que te mencionan. Los que requieren que hagas algo se convierten en tareas.
- Elementos de bases de datos asignados a ti, con su fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando marcas el elemento como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que has escrito o editado en los últimos 2 días, con su texto. Una casilla sin marcar, una acción pendiente o una tarea de seguimiento después de una reunión pueden convertirse en tareas. El resto sirve como contexto.
- Páginas nuevas que añadan otras personas y que puedas ver, con su texto. En una base de datos, solo incluye las filas que haya creado una app, como una app de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas con transcripciones que escriba una app de notas, por ejemplo, como filas de una base de datos de reuniones. Aparecen en la reunión de **Calendario**, con la etiqueta **Desde Notion**, igual que las notas de Zoom o Granola. Solo las acciones pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven como contexto.
- Un aviso discreto cuando alguien cambia una página que pediste que modificaran. Nunca hace sonar una notificación.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee solo las páginas relacionadas con ella, dentro del área de la tarea. Al conectarte por primera vez, tus páginas se añaden solo como contexto, para que no llenen tus tareas.

La primera sincronización incluye los últimos 7 días. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no la comparte, solo se vinculan por su nombre completo cuando coincide exactamente con el de una sola persona de tu Graph.

Para usarla solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página, solo mientras trabaja en ella. De un archivo adjunto a una página, solo ve el nombre. Busca páginas por su título, no por los archivos que contienen.

Cada una de estas acciones espera tu visto bueno en su tarea:

- Responder a un comentario en su conversación.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después y, luego, **Guardar**. Solo escribe en la página tal como la has visto. Si alguien la ha cambiado mientras tanto, no se escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tengas asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve páginas.

## Conectarla

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. Si usas tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas que puede ver, y permite el acceso.
3. Al volver a The Machine, comprueba el inicio de sesión al momento y muestra el nombre del espacio de trabajo.

Para conectar otro espacio de trabajo, vuelve a añadir Notion.

## Pegar un token

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abre su página de integraciones: crea una integración interna, permite leer e insertar contenido y comentarios, y leer información de usuarios con direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración desde Notion, en **Conexiones** dentro de cada página. Si usas tu propio ordenador, `assistant connect notion` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Notion, **Detalles** y, después, **Desconectar**. El contenido que ya se haya añadido se conserva.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Notion en la página de configuración.

## Revocar el acceso en Notion

En Notion: **Ajustes**, **Conexiones** y, después, desconecta The Machine. Si has pegado un token, elimina la integración desde la página de integraciones.
