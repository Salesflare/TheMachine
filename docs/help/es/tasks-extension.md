---
title: The Machine: Tasks
area: connections
summary: Una extensión del navegador que lleva The Machine a tus tareas de Todoist, Microsoft To Do y Google Tasks en la web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## Qué hace

En Todoist, Microsoft To Do y Google Tasks en la web, añade un botón pequeño a tus tareas:

- **The Machine** en una tarea que ya sea una tarea de tu Machine. Abre esa tarea, con su borrador, lo que encontró y **Hazlo**.
- **Pasar a The Machine** en una tarea tuya que aún no sea una tarea. Tu Machine la añade como tarea y la prepara, como una tarea que está a punto de vencer.

No se envía ni se hace nada automáticamente. Sigues aprobando cada paso en tu Machine.

La tarea que tienes abierta también tiene un botón abajo a la derecha. En Microsoft To Do, solo aparece ese botón.

Funciona con las apps de tareas que conectaste: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o Google Tasks. Las tareas que tu Machine aún no haya importado no tienen botón. Vuelve a intentarlo unos minutos después de añadirlas.

## Qué datos lee

Solo los identificadores de las tareas de esas páginas y la dirección de la tarea que tienes abierta. Nunca lee el título de una tarea, sus notas ni ningún otro dato de la página. Solo envía los identificadores a tu Machine y solo guarda a qué Machine está conectada.

Es una extensión independiente de [Historial de navegación](browser.md) y no pide acceso a tu historial.

## Conectarla

1. Instala The Machine: Tasks en Chrome o Edge. Se abrirá su página de ajustes.
2. Inicia sesión en tu Machine en el mismo navegador.
3. Introduce la dirección de tu Machine y pulsa **Conectar**.

Una Machine en tu propio ordenador necesita una dirección `https`. Al conectarla, la extensión pide acceso a esa dirección.

Para dejar de usarla, pulsa **Desconectar** en la página de ajustes de la extensión o elimínala.

## Antes de que esté en la tienda

Descarga `the-machine-tasks-extension-<version>.zip` de la versión más reciente en [GitHub](https://github.com/Salesflare/TheMachine/releases) y descomprímelo. Abre `chrome://extensions` (en Edge, `edge://extensions`), activa el modo de desarrollador, haz clic en «Cargar descomprimida» y selecciona la carpeta descomprimida.
