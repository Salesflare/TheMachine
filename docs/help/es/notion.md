---
title: Notion
area: connections
summary: Tus páginas, comentarios y menciones de Notion, y las tareas que tienes asignadas. Para responder, crear páginas, editarlas o marcar tareas como hechas, tendrás que dar el visto bueno.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 046715c134d0496a
---
## Qué lee

Las páginas a las que tiene acceso tu conexión de Notion. Incluye:

- Comentarios en tus páginas, respuestas en conversaciones en las que participas y comentarios que te mencionan. Si uno requiere tu atención, se convierte en una tarea.
- Elementos de bases de datos que tienes asignados, con su fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando el elemento se marca como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que escribiste o editaste en los últimos 2 días, con su texto. Una casilla sin marcar, una tarea pendiente o un seguimiento después de una reunión pueden convertirse en una tarea. El resto sirve de contexto.
- Páginas nuevas que añadan otras personas y que puedas ver, con su texto. En una base de datos, solo incluye las filas creadas por una app, como una app de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas con transcripciones creadas por una app de notas, por ejemplo, como filas en una base de datos de reuniones. Aparecen en la reunión en **Calendario**, marcadas como **Desde Notion**, igual que las notas de Zoom o Granola. Solo las tareas pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven de contexto.
- Un aviso discreto cuando alguien cambia una página que pediste que modificaran. Nunca hace sonar una notificación.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee las páginas relacionadas con ella, solo en el área de esa tarea. De los archivos de una página, solo ve el nombre. Busca páginas por el título, no por los archivos que contienen.

Si eliminas una página, la mueves a la papelera o dejas de compartirla con The Machine, tu Machine la olvida en una revisión posterior: su texto, las versiones anteriores y los comentarios.

Cuando una tarea se basa en algo que quizá hayas anotado, como una decisión, un precio o un plan, tu Machine busca una vez en tus páginas, incluidas las antiguas, por título.

La primera sincronización abarca los últimos 7 días. Después, tus páginas más antiguas se sincronizan poco a poco como [historial](history.md), por defecto hasta un año atrás, para que tu Machine pueda encontrarlas por su significado. Nunca se convierten en tareas. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no la comparte, solo se vinculan si su nombre completo coincide exactamente con el de una sola persona de tu Graph.

Para usarlo solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página, solo mientras trabaja en ella. De un archivo incluido en una página, solo ve el nombre. Busca páginas por su título, no por los archivos que contienen.

En estos casos, tu tarea espera a que des el visto bueno:

- Responder a un comentario en su conversación.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Solo escribe en la página tal como la viste. Si alguien la ha cambiado mientras tanto, no escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tienes asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve páginas.

## Conectarlo

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. Si usas tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas que puede ver, y permite el acceso.
3. Al volver a The Machine, se verifica el acceso de inmediato y aparece el nombre del espacio de trabajo.

Para conectar otro espacio de trabajo, añade Notion de nuevo.

## Pegar un token en su lugar

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abrirá su página de integraciones: crea una integración interna, permite leer e insertar contenido y comentarios, y leer información de usuarios con direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración en Notion, en **Conexiones** dentro de cada página. También se incluyen las páginas que estén dentro de una página compartida. Si apenas puede ver páginas, su ficha en **Conexiones** te lo indica. Si usas tu propio ordenador, también te lo pide `assistant connect notion`.

## Quitar la conexión

- En el panel: **Conexiones**, abre Notion, **Detalles** y luego **Desconectar**. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revocar el acceso en Notion

En Notion: **Ajustes**, **Conexiones** y desconecta The Machine. Si pegaste un token, elimina la integración en la página de integraciones.
