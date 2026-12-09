---
title: Notion
area: connections
summary: Tus páginas, comentarios, menciones y tareas asignadas en Notion. Para responder, crear páginas, editar y marcar tareas como hechas necesitas dar tu visto bueno.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6a101153493bd0c6
---
## Qué lee

Las páginas a las que puede acceder tu conexión con Notion. Incluye:

- Comentarios en tus páginas, respuestas en conversaciones en las que participas y comentarios en los que te mencionan. Si uno requiere tu atención, se convierte en una tarea.
- Elementos de bases de datos que tienes asignados, con su fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando el elemento se marca como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que hayas escrito o editado en los últimos 2 días, con su texto. Una casilla sin marcar, una acción pendiente o un seguimiento después de una reunión pueden convertirse en una tarea. El resto sirve de contexto.
- Páginas nuevas que añadan otras personas y que puedas ver, con su texto. En una base de datos, solo filas creadas por una aplicación, como una aplicación de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas con transcripciones creadas por una aplicación de notas, por ejemplo, como filas en una base de datos de reuniones. Aparecen en la reunión de **Calendario**, con la etiqueta **Desde Notion**, igual que las notas de Zoom o Granola. Solo las acciones pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven de contexto.
- Un aviso discreto cuando alguien cambia una página que pediste que modificaran. Nunca te avisa con una vibración.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee las páginas pertinentes solo en el ámbito de esa tarea. De los archivos que hay en una página, solo ve el nombre. Busca páginas por el título, no por los archivos que contienen.

Cuando una tarea hace referencia a algo que quizá hayas anotado, como una decisión, un precio o un plan, tu Machine busca una vez en tus páginas, también en las más antiguas, por su título.

La primera sincronización incluye los últimos 7 días. Después, tus páginas más antiguas se incorporan poco a poco como [historial](history.md), por defecto hasta aproximadamente un año atrás, para que tu Machine pueda encontrarlas por su significado. Nunca se convierten en tareas. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no la comparte, solo se vinculan si su nombre completo coincide exactamente con el de una única persona de tu Graph.

Para usarlo solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página solo mientras trabaja en ella. De los archivos de una página solo ve el nombre. Encuentra las páginas por su título, no por los archivos que contienen.

Para cada una de estas acciones, tienes que dar tu visto bueno desde la tarea:

- Responder a un comentario en su conversación.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Solo escribe en la página tal como la viste. Si alguien la ha cambiado entretanto, no escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tienes asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve páginas.

## Conectarla

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. En tu propio ordenador, vincúlala primero con tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas a las que puede acceder, y autoriza el acceso.
3. Al volver a The Machine, comprueba la conexión de inmediato y muestra el nombre del espacio de trabajo.

Para añadir otro espacio de trabajo, vuelve a añadir Notion.

## Pegar un token

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abre la página de integraciones: crea una integración interna y permite leer e insertar contenido y comentarios, además de leer información de usuarios con sus direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración en Notion, desde **Conexiones** en cada página. En tu propio ordenador, `assistant connect notion` también te lo pide.

## Quitarla

- En el panel: **Conexiones**, abre Notion, pulsa **Detalles** y luego **Desconectar**. Lo que ya se haya incorporado se queda.
- En una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revocar el acceso en Notion

En Notion, ve a **Ajustes**, **Conexiones** y desconecta The Machine. Si usaste un token, elimina la integración en la página de integraciones.
