---
title: The Machine: Tasks
area: connections
summary: Una extensión del navegador que integra The Machine en tus tareas de Todoist, Microsoft To Do y Google Tasks en la web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## Qué hace

En Todoist, Microsoft To Do y Google Tasks en la web, añade un botón pequeño a tus tareas:

- **The Machine** en una tarea que ya figura como tarea en tu Machine. Abre esa tarea y muestra su borrador, lo que ha encontrado y **Hazlo**.
- **Pasar a The Machine** en una tarea tuya que aún no es una tarea de tu Machine. Tu Machine la incorpora como tarea y la prepara, como una tarea que vence.

No se envía ni se hace nada automáticamente. Tú sigues aprobando cada paso en tu Machine.

La tarea que tienes abierta también tiene un botón abajo a la derecha. En Microsoft To Do, solo aparece ese botón.

Funciona con las aplicaciones de tareas que hayas conectado: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o [Google Tasks](google-tasks.md). Las tareas que tu Machine aún no haya incorporado no tienen botón. Vuelve a intentarlo unos minutos después de añadir una tarea.

## Qué datos lee

Solo lee los identificadores de las tareas de esas páginas y la dirección de la tarea que tienes abierta. Nunca lee el título de una tarea, sus notas ni ningún otro dato de la página. Solo envía los identificadores a tu Machine y recuerda a qué Machine está conectada.

Es una extensión independiente de [Historial de navegación](browser.md) y no solicita acceso a tu historial.

## Conéctala

1. Instala [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) desde Chrome Web Store. Edge, Brave y Arc también la instalan desde allí. Se abrirá la página de ajustes.
2. Inicia sesión en tu Machine desde el mismo navegador.
3. Introduce la dirección de tu Machine y pulsa **Conectar**.

Si tienes tu Machine en tu propio ordenador, necesitas una dirección `https`. Al conectarla, la extensión te pedirá permiso para acceder a esa dirección.

Para dejar de usarla, pulsa **Desconectar** en la página de ajustes de la extensión o elimínala.

¿La instalaste manualmente desde un archivo zip antes de que estuviera en la tienda? Elimina esa copia e instala la de la tienda: solo la versión de la tienda se actualiza automáticamente.
