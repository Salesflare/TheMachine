---
title: Notion
area: connections
summary: Tus páginas, comentarios, menciones y tareas de Notion asignadas a ti. Las respuestas, páginas nuevas, ediciones y tareas marcadas como hechas esperan tu visto bueno.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: df62086ee292d86b
---
## Qué lee

Las páginas que puede ver tu conexión de Notion. Incluye:

- Comentarios en tus páginas, respuestas en debates en los que participas y comentarios que te mencionan. Los que requieren que hagas algo se convierten en tareas.
- Elementos de bases de datos asignados a ti, con su fecha de vencimiento y estado. Cada uno se convierte en una tarea y su fecha de vencimiento aparece en **Calendario**. Cuando el elemento se marca como hecho en Notion, la tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Páginas que has escrito o editado en los últimos 2 días, con su texto. Una casilla sin marcar, una acción pendiente o un seguimiento después de una reunión pueden convertirse en una tarea. El resto sirve de contexto.
- Páginas nuevas que añaden otras personas y que puedes ver, con su texto. En una base de datos, solo filas creadas por una app, como una app de notas.
- Notas de reuniones: notas de reuniones de Notion AI y páginas de transcripciones que crea una app de notas, por ejemplo, como filas en una base de datos de reuniones. Aparecen en la reunión de **Calendario**, con la etiqueta **Desde Notion**, como las notas de Zoom o Granola. Solo las acciones pendientes que te corresponden se convierten en tareas. Las casillas marcadas y las tareas de otras personas sirven de contexto.
- Un aviso discreto cuando alguien cambia una página que has pedido que se modifique. Nunca emite un sonido.

Las páginas funcionan como las notas de [Obsidian](obsidian.md). Cuando editas una página, se actualiza esa misma página. Cuando tu Machine trabaja en una tarea, lee las páginas relacionadas con ella, solo en el área de la tarea. Cuando conectas Notion por primera vez, tus páginas se añaden solo como contexto, así que no llenan tus tareas.

Si eliminas una página, la mueves a la papelera o dejas de compartirla con The Machine, tu Machine la olvida en una comprobación posterior: su texto, versiones anteriores y comentarios.

Cuando una tarea depende de algo que quizá hayas anotado, como una decisión, un precio o un plan, tu Machine busca una vez en tus páginas, incluidas las más antiguas, por su título.

La primera sincronización abarca los últimos 7 días. Después, tus páginas más antiguas se añaden poco a poco como [historial](history.md), por defecto hasta aproximadamente un año atrás, para que tu Machine pueda encontrarlas por su significado. Nunca se convierten en tareas. Las personas se vinculan a tu [Graph](graph.md) por su dirección de correo. Si Notion no la comparte, solo se vinculan si su nombre completo coincide exactamente con el de una sola persona de tu Graph.

Para usarlo solo para hacer cosas, desactiva **Leer páginas y comentarios** en **Detalles**.

## Qué puede hacer

Cuando una tarea o una reunión necesita otra página, tu Machine lee esa página, solo mientras trabaja en ella. De un archivo en una página, solo ve el nombre. Busca páginas por su título, no los archivos que contienen.

Cada una de estas acciones espera tu visto bueno en su tarea:

- Responder a un comentario en su debate.
- Crear una página nueva. Es privada hasta que la compartas.
- Editar una página. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Solo escribe en la página tal como la has visto. Si alguien la modifica mientras tanto, no se escribe nada y la tarea te lo indica.
- Marcar como hecha una tarea que tienes asignada. Solo cambia su estado.

Nunca elimina, comparte ni mueve una página.

## Conectarlo

1. En el panel: **Conexiones**, **Documentos y archivos**, Notion. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Notion. En tu ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Notion**, elige tu espacio de trabajo y las páginas que puede ver, y permite el acceso.
3. Al volver a The Machine, comprueba la sesión de inmediato y muestra el nombre del espacio de trabajo.

Para añadir otro espacio de trabajo, vuelve a añadir Notion.

## Pegar un token

En **O pega un token de integración**, pulsa **Consigue tu token**. Notion abre su página de integraciones: crea una integración interna, permite leer e insertar contenido y comentarios, y leer información de usuarios con sus direcciones de correo. Copia el token, pégalo y pulsa **Conectar**.

Después, comparte tus páginas con la integración desde Notion, en **Conexiones** de cada página. En tu ordenador, `assistant connect notion` también te lo pide.

## Quitar la conexión

- En el panel: **Conexiones**, abre Notion, **Detalles** y, luego, **Desconectar**. Lo que ya se haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revocar el acceso en Notion

En Notion: **Ajustes**, **Conexiones** y, luego, desconecta The Machine. Si has pegado un token, elimina la integración desde la página de integraciones.
