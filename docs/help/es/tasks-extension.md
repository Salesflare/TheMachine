---
title: The Machine: Tasks
area: connections
summary: Una extensión para el navegador que lleva The Machine a tus tareas de Todoist, Microsoft To Do y Google Tasks en la web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## Qué hace

En Todoist, Microsoft To Do y Google Tasks en la web, la extensión muestra el estado de tu Machine en la fila de la tarea, junto a la fecha, y en los detalles de la tarea abierta:

- Un estado como **Borrador listo**, **Necesita tu respuesta** o **Esperando a que respondan**. Selecciónalo para ver el borrador, el resultado o la pregunta sin salir de la lista.
- **Entregar a The Machine** en una tarea tuya que aún no sea una tarea pendiente. Tu Machine la incorpora como tarea pendiente y la prepara, igual que una tarea que vence.

Lee el borrador, desplazándote hasta el final si hace falta, para habilitar **Enviar**. Usa **Hazlo** para empezar cuando aparezca. **Editar** abre la tarea pendiente en tu Machine, donde puedes responder preguntas, cambiar borradores y revisar los pasos que necesitan más espacio.

Usa **Posponer** para elegir cuándo vuelve a aparecer, o **No hace falta** para descartarla, con **Deshacer**. Pulsa Escape o haz clic fuera para cerrar el panel emergente.

Mientras esté conectada, el estado sustituye la línea **Abrir en The Machine** en las notas de la tarea. Sin la extensión, el enlace sigue abriendo la tarea pendiente. Las copias anteriores se eliminan al sincronizarse. Tus notas se conservan.

Funciona con las aplicaciones de tareas que hayas conectado: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o [Google Tasks](google-tasks.md). Las tareas que tu Machine aún no haya incorporado no tienen botón. Vuelve a intentarlo unos minutos después de añadirlas.

## Qué datos lee

La extensión solo envía los ID de las tareas a tu Machine. Reconoce el enlace y el marcador antiguo en las notas que se muestran en la página para ocultarlos localmente. No envía las notas ni los títulos de las tareas de esos sitios, y solo conserva la conexión con tu Machine.

Es una extensión independiente de [Historial de navegación](browser.md) y no solicita acceso a tu historial.

## Conectarla

1. Añade [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) desde Chrome Web Store. Edge, Brave y Arc también la instalan desde allí. Se abrirá su página de ajustes.
2. Inicia sesión en tu Machine desde el mismo navegador.
3. Introduce la dirección de tu Machine y pulsa **Conectar**.

Una Machine instalada en tu propio ordenador necesita una dirección `https`. La extensión te pide permiso para acceder a esa dirección al conectarla.

Para dejar de usarla, pulsa **Desconectar** en la página de ajustes de la extensión o elimínala.

¿La instalaste manualmente desde un archivo ZIP antes de que estuviera en la tienda? Elimina esa copia e instala la de la tienda. Solo la versión de la tienda se actualiza automáticamente.
