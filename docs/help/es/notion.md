---
title: Notion
area: connections
summary: Tus páginas, comentarios, menciones y tareas de Notion asignadas a ti. Las respuestas, páginas nuevas, ediciones y tareas marcadas como hechas esperan tu visto bueno.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 2ef457acf5f2edc0
---
## Qué lee

Las páginas que puede ver tu conexión de Notion. Incluye:

- Comentarios en tus páginas, respuestas en conversaciones en las que participas y comentarios que te mencionan. Si uno requiere tu atención, se convierte en una tarea.
- Elementos de bases de datos asignados a ti, con su fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando el elemento se marca como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que escribiste o editaste en los últimos 2 días, con su texto. Una casilla sin marcar, una tarea pendiente o un seguimiento posterior a una reunión pueden convertirse en una tarea. El resto sirve de contexto.
- Páginas nuevas que añade otra persona y que puedes ver, con su texto. En una base de datos, solo las filas creadas por una app, como una app de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas de transcripciones que crea una app de notas, por ejemplo, como filas en una base de datos de reuniones. Aparecen en la reunión de **Calendario**, marcadas como **Desde Notion**, igual que las notas de Zoom o Granola. Solo las tareas pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven de contexto.
- Un aviso discreto cuando alguien cambia una página que pediste que modificaran. Nunca hace sonar una notificación.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee solo las páginas relacionadas con ella y solo dentro del espacio de esa tarea. La primera vez que conectas Notion, tus páginas se añaden únicamente como contexto, así que no llenan tu lista de tareas.

Si eliminas una página, la mueves a la papelera o dejas de compartirla con The Machine, tu Machine la olvida en una comprobación posterior: su texto, las versiones anteriores y los comentarios.

Cuando una tarea menciona algo que quizá anotaste, como una decisión, un precio o un plan, tu Machine busca una vez en tus páginas, también en las antiguas, por título.

La primera sincronización abarca los últimos 7 días. Después, tus páginas antiguas se añaden poco a poco como [historial](history.md), hasta aproximadamente un año atrás de forma predeterminada, para que tu Machine pueda encontrarlas por su significado. Nunca se convierten en tareas. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no la comparte, solo se vinculan por su nombre completo cuando coincide exactamente con el de una sola persona de tu Graph.

Para usarlo solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página solo mientras trabaja en ella. De un archivo adjunto a una página, solo ve el nombre. Encuentra páginas por su título, no los archivos que contienen.

Cada una de estas acciones espera tu visto bueno en su tarea:

- Responder a un comentario en su conversación.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después; luego, pulsa **Guardar**. Solo escribe en la página tal como la viste. Si alguien la cambió entretanto, no se escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tienes asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve páginas.

## Conectar Notion

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. Si usas tu propio ordenador, primero vincúlalo con tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas que puede ver, y permite el acceso.
3. Al volver a The Machine, comprueba el inicio de sesión de inmediato y muestra el nombre del espacio de trabajo.

Para conectar otro espacio de trabajo, vuelve a añadir Notion.

## Pegar un token

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abre la página de integraciones: crea una integración interna, permite leer e insertar contenido y comentarios, y leer información de usuario con direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración en Notion, en **Conexiones** de cada página. Si usas tu propio ordenador, `assistant connect notion` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Notion, **Detalles** y luego **Desconectar**. Lo que ya se haya añadido se conserva.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Notion en la página de configuración.

## Revocar el acceso en Notion

En Notion: **Ajustes**, **Conexiones** y desconecta The Machine. Si usas un token pegado, elimina la integración en la página de integraciones.
