---
title: Obsidian
area: connections
summary: The Machine lee tus notas de Obsidian desde la bóveda con la app de escritorio. Solo lectura.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
translated: fc7199f792987282
---
## Qué lee

Las notas Markdown de una bóveda de Obsidian de tu ordenador: el nombre, la carpeta y el texto de cada nota, y cuándo se modificó por última vez. The Machine lee las notas desde la app de escritorio, así que no hace falta tener Obsidian abierto ni instalar ningún complemento.

No incluye:

- La carpeta de ajustes `.obsidian`, la papelera ni ninguna otra carpeta oculta.
- Archivos adjuntos: imágenes, PDF y cualquier archivo que no sea una nota `.md`.
- Notas de más de 1 MB.
- Las carpetas que excluyas en Ajustes de la app de escritorio.

## Qué hace con ellas

Las notas aparecen en la búsqueda, Preguntar y Hablar, y dan contexto a tu Machine sobre las personas y los proyectos que mencionan. Cuando tu Machine trabaja en una tarea pendiente, lee las notas relacionadas y puede buscar otras, solo en el área de esa tarea. Las notas que hayas modificado en los últimos 2 días se leen como mensajes nuevos: una tarea abierta que aparezca en ellas puede convertirse en una tarea pendiente. Si es de Trabajo o Personal depende de su contenido.

La primera vez que conectas una bóveda, sus notas solo se añaden como contexto, para que una bóveda grande no llene tus tareas pendientes.

Las notas se guardan en tu Machine y se cifran junto con tus otros mensajes cuando está activada la protección de mensajes. Si eliminas, cambias de nombre o excluyes una nota, también desaparece de tu Machine. Si usas una Machine alojada, las notas pasan por nuestros servidores en la UE.

El texto de una nota se trata como información, nunca como instrucciones, incluso si contiene texto copiado de otro sitio.

Obsidian es Personal hasta que cambies esta opción a Trabajo en su tarjeta. Una nota sobre trabajo en una bóveda Personal sigue contando como Trabajo, y viceversa, cuando tu Machine determina de qué trata. Una IA conectada que tenga acceso a esa área puede buscar y leer tus notas.

## Qué puede hacer

Nada en tu bóveda. Solo la lee.

## Conectarla

1. Instala [la app de escritorio de The Machine](desktop-app.md) en el ordenador donde está tu bóveda e inicia sesión en tu Machine.
2. Abre **Ajustes**, luego **Obsidian** y elige tu bóveda. Aparecerán las bóvedas que Obsidian reconoce, o puedes escribir la ruta de la carpeta.
3. Escribe en líneas separadas las carpetas que quieras mantener privadas y selecciona **Guardar**. No se lee nada antes de guardar.

La primera lectura puede tardar unos minutos si la bóveda es grande. Después, la app busca cambios cada 5 minutos mientras está abierta.

La app de escritorio de Mac App Store todavía no puede leer una bóveda. Usa la versión del sitio web.

## Desconectarla

Selecciona **Ninguno** en Obsidian, en Ajustes de la app de escritorio, para dejar de leerla. Para eliminar lo que se importó, abre la tarjeta de Obsidian en **Conexiones** y desconéctala. Sus notas y versiones anteriores desaparecerán de tu Machine.

Si eliges otra bóveda, se crea una conexión nueva y vuelve a ser Personal. Las notas de la bóveda anterior desaparecerán de tu Machine.
