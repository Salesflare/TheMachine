---
title: The Machine: Tasks
area: connections
summary: Una extensión para el navegador que lleva The Machine a tus tareas de Todoist, Microsoft To Do y Google Tasks en la web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## Qué hace

En Todoist, Microsoft To Do y Google Tasks en la web, añade un pequeño botón a tus tareas:

- **The Machine** en una tarea que ya es una tarea pendiente de tu Machine. Abre esa tarea pendiente con su borrador, lo que encontró y **Hazlo**.
- **Pasar a The Machine** en una de tus tareas que todavía no es una tarea pendiente. Tu Machine la incorpora como tarea pendiente y la prepara, igual que una tarea con fecha de vencimiento.

No se envía ni se hace nada automáticamente. Sigues aprobando cada paso en tu Machine.

La tarea que tienes abierta también tiene un botón en la esquina inferior derecha. En Microsoft To Do, solo aparece ese botón.

Funciona con las aplicaciones de tareas que conectaste: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o Google Tasks. Las tareas que tu Machine aún no ha incorporado no tienen botón. Vuelve a intentarlo unos minutos después de añadir una tarea.

## Qué datos lee

Solo los identificadores de las tareas de esas páginas y la dirección de la tarea que tienes abierta. Nunca lee el título, las notas ni ningún otro contenido de la página. Solo envía los identificadores a tu Machine y guarda únicamente a qué Machine está conectada.

Es una extensión independiente de [Historial de navegación](browser.md) y no solicita acceso a tu historial.

## Conectar

1. Añade [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) desde Chrome Web Store. Edge, Brave y Arc también la instalan desde allí. Se abrirá la página de ajustes de la extensión.
2. Inicia sesión en tu Machine desde el mismo navegador.
3. Introduce la dirección de tu Machine y pulsa **Conectar**.

Una Machine en tu propio ordenador necesita una dirección `https`. La extensión te pide permiso para acceder a esa dirección al conectarse.

Para dejar de usarla, pulsa **Desconectar** en la página de ajustes de la extensión o elimínala.

¿La instalaste manualmente desde un archivo ZIP antes de que estuviera en la tienda? Elimina esa copia y añade la de la tienda. Solo la versión de la tienda se actualiza automáticamente.
