---
title: Notion
area: connections
summary: Tus páginas de Notion, comentarios, menciones y tareas que tienes asignadas. Las respuestas, páginas nuevas, ediciones y tareas marcadas como hechas esperan tu visto bueno.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 9dad02ca9db240c6
---
## Qué lee

Las páginas que puede ver tu conexión de Notion. Incluye:

- Comentarios en tus páginas, respuestas en conversaciones en las que participas y comentarios que te mencionan. Si uno requiere que actúes, se convierte en una tarea.
- Elementos de bases de datos que tienes asignados, con su fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando el elemento se marca como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que has escrito o editado en los últimos 2 días, con su texto. Una casilla sin marcar, una acción pendiente o un seguimiento después de una reunión pueden convertirse en una tarea. El resto sirve de contexto.
- Páginas nuevas que añade otra persona y que puedes ver, con su texto. En una base de datos, solo incluye filas creadas por una app, como una app de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas con transcripciones que crea una app de notas, por ejemplo, como filas en una base de datos de reuniones. Aparecen en la reunión en **Calendario**, con la etiqueta **Desde Notion**, igual que las notas de Zoom o Granola. Solo las acciones pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven de contexto.
- Un aviso discreto cuando alguien cambia una página que pediste que modificara. Nunca emite un sonido.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee las páginas relacionadas con ella, solo en el área de esa tarea. Cuando te conectas por primera vez, tus páginas se añaden solo como contexto, así que no llenan tus tareas.

Cuando eliminas una página, la mueves a la papelera o dejas de compartirla con The Machine, tu Machine la olvida en una comprobación posterior: su texto, versiones anteriores y comentarios.

Cuando una tarea depende de algo que quizá hayas anotado, como una decisión, un precio o un plan, tu Machine busca una vez en tus páginas, también en las más antiguas, por su título.

La primera sincronización abarca los últimos 7 días. Después, tus páginas más antiguas se incorporan poco a poco como [historial](history.md), por defecto hasta un año atrás, para que tu Machine pueda encontrarlas por su significado. Nunca se convierten en tareas. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no proporciona una dirección, solo se vinculan si su nombre completo coincide exactamente con el de una única persona de tu Graph.

Para usarlo solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página, solo mientras trabaja en ella. De los archivos de una página, solo ve el nombre. Busca páginas por su título, no por los archivos que contienen.

Cada una de estas acciones espera tu visto bueno en su tarea:

- Responder a un comentario en su conversación.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después y, luego, **Guardar**. Solo escribe en la página tal como la viste. Si alguien la ha cambiado mientras tanto, no escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tienes asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve una página.

## Conectarla

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. En tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas que puede ver, y autoriza el acceso.
3. Al volver a The Machine, comprueba el inicio de sesión de inmediato y muestra el nombre del espacio de trabajo.

Para conectar otro espacio de trabajo, vuelve a añadir Notion.

## Pegar un token

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abre su página de integraciones: crea una integración interna, permite leer e insertar contenido y comentarios, y leer la información de usuario con direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración en Notion, en **Conexiones** dentro de cada página. En tu propio ordenador, `assistant connect notion` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Notion, **Detalles** y, después, **Desconectar**. Lo que ya se haya importado se queda.
- En una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revocar el acceso en Notion

En Notion: **Ajustes**, **Conexiones** y, después, desconecta The Machine. Si pegaste un token, elimina la integración en la página de integraciones.
