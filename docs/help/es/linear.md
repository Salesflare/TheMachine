---
title: Linear
area: connections
summary: Tus incidencias, menciones, comentarios, revisiones y fechas de vencimiento de Linear. Los comentarios, los cambios de estado y de persona asignada, y las incidencias nuevas esperan tu visto bueno.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## Qué lee

Tu bandeja de entrada de Linear y las incidencias que tienes asignadas. Incluye:

- Las incidencias que tienes asignadas: las nuevas y las que hayan cambiado de estado, fecha de vencimiento o título. Cuando una incidencia se marca como hecha o cancelada en Linear, su tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Las menciones que te hacen, y los comentarios y respuestas en las incidencias que sigues.
- Las solicitudes de revisión y las incidencias que se añaden a la clasificación.
- Recordatorios de fechas de vencimiento.

Cada elemento se convierte en una tarea solo cuando requiere que intervengas, según lo que dice. No se incluyen los cambios que haces tú. La primera sincronización abarca los 7 días anteriores. Las personas se vinculan a tu [Graph](graph.md) mediante la dirección de correo que Linear muestra para ellas.

Para usarlo solo para hacer cosas, desactiva **Leer incidencias** en **Detalles**.

## Qué puede hacer

Cada una de estas acciones espera tu visto bueno en la tarea correspondiente:

- Comentar en una incidencia relacionada con la tarea o responder en el hilo de un comentario. El comentario se publica en tu nombre.
- Cambiar el estado de esa incidencia a uno de los estados de su equipo.
- Asignársela a alguien de su equipo o a ti.
- Crear una incidencia en uno de tus equipos.

Nunca elimina ni archiva una incidencia, ni la mueve a otro equipo.

## Conectarla

1. En el panel: **Conexiones**, **+ Añadir**, Linear. O, en una Machine alojada, ve a la página de configuración app.themachine.computer/setup: **Más fuentes**, Linear. En tu ordenador, primero vincula tu Machine a tu cuenta.
2. Pulsa **Iniciar sesión con Linear**, elige tu espacio de trabajo y permite el acceso.
3. Al volver a The Machine, comprueba la sesión de inmediato y muestra el nombre del espacio de trabajo.

Para añadir otro espacio de trabajo, vuelve a añadir Linear. Elige **Trabajo** o **Personal**, como con cualquier conexión.

## Pega una clave de API en su lugar

En **O pega una clave de API**, pulsa **Consigue tu token**. Linear abre **Ajustes**, **Seguridad y acceso**: crea una clave de API personal, cópiala, pégala y pulsa **Conectar**. En tu ordenador, también te la pide `assistant connect linear`.

## Quitarla

- En el panel: **Conexiones**, abre Linear y ve a **Detalles**. Después, pulsa **Desconectar**. Lo que ya se haya importado se queda.
- En una Machine alojada, también puedes pulsar **Quitar** al lado de Linear en la página de configuración.

## Revocar el acceso en Linear

En Linear, ve a **Ajustes**, **Seguridad y acceso** y revoca el acceso de The Machine en las aplicaciones autorizadas. Si has pegado una clave, revócala en la misma página.
