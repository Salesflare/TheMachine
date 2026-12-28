---
title: The Machine: Tasks
area: connections
summary: Una extensión para el navegador que lleva The Machine a tus tareas en Todoist, Microsoft To Do y Google Tasks en la web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## Qué hace

En Todoist, Microsoft To Do y Google Tasks en la web, la extensión muestra el estado de tu Machine en la fila de la tarea, junto a la fecha, y en los detalles de la tarea abierta:

- Un estado como **Borrador listo**, **Necesita tu respuesta** o **Esperando a que respondan**. Selecciónalo para ver el borrador, el resultado o la pregunta sin salir de la lista.
- **Entregar a The Machine** en una tarea tuya que todavía no sea una tarea pendiente. Tu Machine la incorpora como tarea pendiente y la prepara, igual que una tarea que vence.

Lee el borrador hasta el final, desplazándote si hace falta, para activar **Enviar**. Pulsa **Hazlo** para empezar a trabajar cuando aparezca. **Editar** abre la tarea en tu Machine, donde puedes responder preguntas, modificar borradores y revisar los pasos que requieren una vista más amplia.

Usa **Posponer** para elegir cuándo volverá a aparecer, o **No hace falta** para descartarla, con **Deshacer**. Pulsa Escape o haz clic fuera para cerrar la ventana emergente.

Mientras está conectada, el estado sustituye la línea **Abrir en The Machine** de las notas de la tarea. Sin la extensión, el enlace sigue abriendo la tarea pendiente. Las copias antiguas se limpian a medida que se sincronizan. Tus propias notas se conservan.

Funciona con las aplicaciones de tareas que hayas conectado: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o [Google Tasks](google-tasks.md). Las tareas que tu Machine todavía no haya incorporado no tendrán ningún botón. Vuelve a intentarlo unos minutos después de añadir una tarea.

## Qué datos lee

La extensión solo envía los ID de las tareas a tu Machine. Reconoce el enlace y la marca antigua en las notas que aparecen en la página para ocultarlos localmente. No envía las notas ni los títulos de las tareas de esos sitios y solo conserva la conexión con tu Machine.

Es una extensión independiente de [Historial de navegación](browser.md) y no solicita acceso a tu historial.

## Conéctala

1. Añade [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) desde Chrome Web Store. Edge, Brave y Arc también permiten instalarla desde allí. Se abrirá su página de ajustes.
2. Inicia sesión en tu Machine en el mismo navegador.
3. Introduce la dirección de tu Machine y pulsa **Conectar**.

Una Machine en tu propio ordenador necesita una dirección `https`. La extensión solicitará permiso para acceder a esa dirección cuando la conectes.

Para dejar de usarla, pulsa **Desconectar** en la página de ajustes de la extensión o elimínala.

¿La instalaste manualmente desde un archivo zip antes de que estuviera en la tienda? Elimina esa copia e instala la de la tienda: solo la versión de la tienda se actualiza automáticamente.
