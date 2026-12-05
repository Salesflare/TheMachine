---
title: Linear
area: connections
summary: Tus incidencias, menciones, comentarios, revisiones y fechas de vencimiento de Linear. Los comentarios, los cambios de estado y de persona asignada, y las incidencias nuevas esperan tu visto bueno.
covers: connector:linear
code: connectors/linear.py, linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: 6176859bb522b662
---
## Qué lee

Tu bandeja de entrada de Linear y las incidencias que tienes asignadas. Incluye:

- Las incidencias que tienes asignadas: las nuevas y las que han cambiado de estado, fecha de vencimiento o título. Cuando una incidencia se marca como hecha o se cancela en Linear, su tarea se cierra automáticamente. **Deshacer** la vuelve a abrir.
- Las menciones, los comentarios y las respuestas en las incidencias que sigues.
- Las solicitudes de revisión y las incidencias añadidas a la clasificación.
- Los recordatorios de fechas de vencimiento.

Cada elemento se convierte en una tarea solo cuando requiere tu atención, según lo que dice. Tus propios cambios no se importan. La primera sincronización incluye los últimos 7 días. Las personas se vinculan a tu [Graph](graph.md) mediante la dirección de correo que Linear muestra para ellas.

Para usarla solo para hacer cosas, desactiva **Leer incidencias** en **Detalles**.

## Qué puede hacer

Cada una de estas acciones espera tu visto bueno en la tarea correspondiente:

- Comentar la incidencia relacionada con la tarea o responder en el hilo de un comentario. Se publica en tu nombre.
- Cambiar el estado de esa incidencia a uno de los estados de su equipo.
- Asignársela a alguien de su equipo o a ti.
- Crear una incidencia en uno de tus equipos.

Nunca elimina, archiva ni mueve una incidencia a otro equipo.

## Conectarla

1. En el panel: **Conexiones**, **+ Añadir**, Linear. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Linear. Si usas tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Linear**, elige tu espacio de trabajo y permite el acceso.
3. Al volver a The Machine, comprobará el inicio de sesión enseguida y mostrará el nombre del espacio de trabajo.

Para añadir otro espacio de trabajo, vuelve a añadir Linear. Elige **Trabajo** o **Personal**, como con cualquier conexión.

## Pegar una clave de API

En **O pega una clave de API**, pulsa **Consigue tu token**. Linear abrirá **Ajustes**, **Seguridad y acceso**: crea una clave de API personal, cópiala, pégala y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect linear` también te la pedirá.

## Quitarla

- En el panel: **Conexiones**, abre Linear y selecciona **Detalles** y, después, **Desconectar**. Lo que ya se haya importado se conserva.
- Si usas una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revocarla en Linear

En Linear, ve a **Ajustes**, **Seguridad y acceso** y revoca The Machine en las aplicaciones autorizadas. Si pegaste una clave, revócala en la misma página.
