---
title: Obsidian
area: connections
summary: Tus notas de Obsidian, leídas desde tu bóveda por la app de escritorio de The Machine, mediante Obsidian Sync o desde una carpeta del ordenador de tu Machine. Solo lectura.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## Qué lee

Las notas en Markdown de una bóveda de Obsidian: el nombre, la carpeta y el texto de cada nota, y cuándo se modificó por última vez. No hace falta instalar ningún complemento en Obsidian ni tenerlo abierto.

No incluye:

- La carpeta de ajustes `.obsidian`, la papelera ni ninguna otra carpeta oculta.
- Archivos adjuntos: imágenes, PDF y cualquier archivo que no sea una nota `.md`.
- Notas de más de 1 MB.
- Las carpetas que excluyas.

## Qué hace con ellas

Las notas aparecen en las búsquedas, en Preguntar y en Hablar, y dan contexto a tu Machine sobre las personas y los proyectos que mencionan. Cuando tu Machine trabaja en una tarea, lee las notas relacionadas y puede buscar otras, solo en el área de esa tarea. Una nota que hayas modificado en los últimos 2 días se lee como si fuera un mensaje nuevo: una tarea abierta que aparezca en ella puede convertirse en una tarea. Que esa tarea sea de Trabajo o Personal depende de su contenido.

Al conectar una bóveda por primera vez, sus notas se incorporan solo como contexto, para que una bóveda grande no llene tu lista de tareas.

Las notas se guardan en tu Machine, cifradas junto con tus otros mensajes cuando la protección de mensajes está activada. Si borras, cambias de nombre o excluyes una nota, también desaparece de tu Machine. En una Machine alojada, las notas pasan por nuestros servidores de la UE.

El texto de una nota se trata como información, nunca como instrucciones, incluso si contiene texto copiado de otro sitio.

Obsidian es Personal hasta que la cambies a Trabajo en su ficha. Una nota sobre trabajo en una bóveda Personal sigue contando como Trabajo, y viceversa, cuando tu Machine determina de qué trata. Una IA conectada con acceso a esa área puede buscar y leer tus notas.

## Qué puede hacer

Nada en tu bóveda. Solo la lee.

## Conectarla

Hay tres formas de conectarla. Cada bóveda tiene su propia conexión.

### La app de escritorio

1. Instala [la app de escritorio de The Machine](desktop-app.md) en el ordenador donde está tu bóveda e inicia sesión en tu Machine.
2. Abre **Ajustes**, luego **Obsidian** y selecciona tu bóveda. Aparecerán las bóvedas que conoce Obsidian; también puedes escribir la ruta de la carpeta.
3. Escribe, una por línea, las carpetas que quieras mantener privadas y selecciona **Guardar**. No se lee nada hasta que guardes.

La primera lectura puede tardar unos minutos si la bóveda es grande. Después, la app busca cambios cada 5 minutos mientras está en ejecución.

La app de escritorio de Mac App Store todavía no puede leer una bóveda. Usa la versión del sitio web.

### Obsidian Sync

Con una suscripción a Obsidian Sync, tu Machine puede guardar su propia copia de una bóveda sin usar la app de escritorio. En **Conexiones**, selecciona **+ Añadir**, **Obsidian** y luego **Otras opciones**. Selecciona **Obsidian Sync**. Inicia sesión en Obsidian, selecciona la bóveda e introduce la contraseña de cifrado, si tiene una. Si usas una Machine propia, indica una carpeta vacía o nueva para guardar la bóveda.

Tu Machine solo descarga contenido: nada de lo que tiene vuelve a la bóveda. Los datos de inicio de sesión de Obsidian se quedan en tu Machine. Busca cambios cada 5 minutos.

### Una carpeta de este ordenador

En una Machine que gestionas tú, puede leer una carpeta de bóveda que ya esté en su ordenador y que Obsidian o tu propio sistema de sincronización mantenga actualizada. Selecciona **Una carpeta de este ordenador** e indica su ruta. Lee la carpeta sin moverla ni modificarla.

Si Obsidian está instalado en ese ordenador, usa esta opción en lugar de Obsidian Sync. Obsidian recomienda no usar dos sistemas de sincronización en un mismo dispositivo.

## Desconectarla

Selecciona **Ninguno** en Obsidian, dentro de **Ajustes** de la app de escritorio, para dejar de leer la bóveda. Para eliminar lo que se haya importado, abre la ficha de Obsidian en **Conexiones** y desconéctala: sus notas y versiones anteriores desaparecerán de tu Machine. Si usas Obsidian Sync, al desconectarlo también se detendrá la sincronización con tu Machine. La bóveda no cambiará.

Si seleccionas otra bóveda, se iniciará una conexión nueva, de tipo Personal. Las notas de la bóveda anterior desaparecerán de tu Machine.
