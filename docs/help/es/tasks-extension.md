---
title: The Machine: Tasks
area: connections
summary: Una extensión del navegador que lleva The Machine a tus tareas de Todoist, Microsoft To Do y Google Tasks en la web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## Qué hace

En Todoist, Microsoft To Do y Google Tasks en la web, añade un botón pequeño a tus tareas:

- **The Machine** en las tareas que son tareas de tu Machine. Abre esa tarea, con su borrador, lo que ha encontrado y **Hazlo**.
- **Pasar a The Machine** en tus tareas que aún no son tareas. Tu Machine la añade como tarea y la prepara, como si fuera una tarea que vence.

No se envía ni se hace nada automáticamente. Sigues dando el visto bueno a cada paso en tu Machine.

En Microsoft To Do, el botón solo aparece en la tarea que tienes abierta.

Funciona con las aplicaciones de tareas que has conectado: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o Google Tasks. Si tu Machine aún no ha incorporado una tarea, no aparecerá ningún botón. Vuelve a probar unos minutos después de añadirla.

## Qué lee

Solo lee los identificadores de las tareas de esas páginas y la dirección de la tarea que tienes abierta. Nunca lee el título ni las notas de una tarea, ni ningún otro dato de la página. Solo envía los identificadores a tu Machine y guarda a qué Machine está conectada.

Es una extensión independiente de [Historial de navegación](browser.md) y no pide acceso a tu historial.

## Conéctala

1. Instala The Machine: Tasks en Chrome o Edge. Se abrirá la página de ajustes de la extensión.
2. Inicia sesión en tu Machine en el mismo navegador.
3. Introduce la dirección de tu Machine y pulsa **Conectar**.

Una Machine en tu propio ordenador necesita una dirección `https`. La extensión te pedirá acceso a esa dirección cuando la conectes.

Para dejar de usarla, pulsa **Desconectar** en la página de ajustes de la extensión o quítala.

## Antes de que esté en la tienda

Descarga `the-machine-tasks-extension-<version>.zip` de la versión más reciente en [GitHub](https://github.com/Salesflare/TheMachine/releases) y descomprímelo. Abre `chrome://extensions` (en Edge, `edge://extensions`), activa **Modo de desarrollador**, haz clic en **Cargar descomprimida** y selecciona la carpeta descomprimida.
