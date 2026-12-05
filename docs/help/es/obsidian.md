---
title: Obsidian
area: connections
summary: Tus notas de Obsidian, desde la app de escritorio, Obsidian Sync o una carpeta. Si activas Puede hacer cosas, la app de escritorio escribe notas cuando das el visto bueno.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 64dffe21e164027b
---
## Qué lee

Las notas en Markdown de una bóveda de Obsidian: el nombre, la carpeta y el texto de cada nota, y cuándo se modificó por última vez. No hace falta que Obsidian tenga un plugin ni que esté abierto.

No incluye:

- La carpeta de ajustes `.obsidian`, la papelera ni ninguna otra carpeta oculta.
- Archivos adjuntos: imágenes, PDF y cualquier archivo que no sea una nota `.md`.
- Notas de más de 1 MB.
- Las carpetas que excluyas.

## Qué hace con ellas

Las notas aparecen en las búsquedas, Preguntar y Hablar, y dan contexto a tu Machine sobre las personas y los proyectos que mencionan. Cuando tu Machine trabaja en una tarea, lee las notas relacionadas y puede consultar otras, solo en el área de la tarea. Una nota que hayas modificado en los últimos 2 días se lee como un mensaje nuevo: una tarea abierta en ella puede convertirse en una tarea. Se determina si esa tarea es de Trabajo o Personal según el tema.

La primera vez que conectas una bóveda, sus notas solo se añaden como contexto, para que una bóveda grande no llene tus tareas.

Las notas se guardan en tu Machine, cifradas junto con tus otros mensajes si la protección de mensajes está activada. Si eliminas o renombras una nota, o la excluyes, también desaparece de tu Machine. Si tu Machine está alojada, las notas pasan por nuestros servidores en la UE.

El texto de una nota se trata como información, nunca como instrucciones, aunque incluya texto copiado de otro sitio.

Obsidian es Personal hasta que cambies la categoría a Trabajo en su ficha. Una nota sobre el trabajo en una bóveda Personal sigue contando como Trabajo, y lo mismo al revés, una vez que tu Machine determina de qué trata. Una IA conectada con acceso a esa área puede buscar y leer tus notas.

## Qué puede hacer

No hace nada en tu bóveda hasta que actives **Puede hacer cosas** en **Detalles** de Obsidian, dentro de **Conexiones**. Al principio está desactivado.

Al activarlo, una tarea puede incluir un cambio en una de sus propias notas, como marcar una tarea como hecha, o crear una nota. Cada cambio espera a que des el visto bueno. Verás la nota nueva completa o cada línea modificada, antes y después.

- Las notas nuevas se guardan en una carpeta llamada **The Machine** en tu bóveda, sin reemplazar nunca una nota existente.
- Los cambios solo se aplican si la nota sigue igual que cuando los aprobaste. Si la has cambiado desde entonces, no se escribe nada y la tarea te lo indica.
- Quien lea tu bóveda escribirá los cambios la próxima vez que la consulte: la app de escritorio o tu Machine, si usas una carpeta o Obsidian Sync. Nunca elimina una nota.
- Con Obsidian Sync, tu Machine envía los cambios a tu bóveda. Esto funciona con una sincronización de Obsidian Headless que hayas configurado y que tu Machine haya asumido, siempre que también esté configurada para subir cambios (bidireccional). Una sincronización configurada por tu Machine solo descarga, así que no tiene **Puede hacer cosas**.

No se puede modificar de esta forma una nota de más de 40.000 caracteres.

## Conectarlo

Hay tres formas de conectarlo. Cada bóveda tiene su propia conexión.

### La app de escritorio

1. Instala [la app de escritorio de The Machine](desktop-app.md) en el ordenador que contiene tu bóveda e inicia sesión en tu Machine.
2. Abre **Ajustes** y luego **Obsidian**. Selecciona tu bóveda. Aparecerán las bóvedas que Obsidian conoce, o puedes escribir la ruta de la carpeta.
3. Escribe las carpetas que quieras excluir, una por línea, y selecciona **Guardar**. No se lee nada hasta que guardas.

La primera lectura puede tardar unos minutos si la bóveda es grande. Después, mientras la app esté abierta, buscará cambios cada 5 minutos.

La app de escritorio de Mac App Store todavía no puede leer una bóveda. Usa la versión del sitio web.

### Obsidian Sync

Con una suscripción a Obsidian Sync, tu Machine puede tener su propia copia de una bóveda, sin la app de escritorio. En **Conexiones**, selecciona **+ Añadir**, **Obsidian** y luego **Otras opciones**. Elige **Obsidian Sync**. Inicia sesión en Obsidian, selecciona la bóveda e introduce su contraseña de cifrado, si tiene una. Si usas una Machine propia, indica una carpeta vacía o nueva.

Tu Machine solo descarga: nada de lo que contiene se envía de vuelta a tu bóveda. Tus datos de inicio de sesión de Obsidian se quedan en tu Machine. Busca cambios cada 5 minutos.

### Una carpeta en este ordenador

Si usas una Machine propia, puede leer una carpeta de bóveda que ya esté en su ordenador y que Obsidian o tu propio sistema de sincronización mantengan actualizada. Selecciona **Una carpeta en este ordenador** e indica la ruta. Lee la carpeta desde ahí y nunca la modifica.

Si Obsidian está instalado en ese ordenador, usa esta opción en lugar de Obsidian Sync. Obsidian recomienda no usar dos sistemas de sincronización en un mismo dispositivo.

## Desconectarlo

En la app de escritorio, selecciona **Ninguno** en Obsidian, dentro de Ajustes, para dejar de leer la bóveda. Para eliminar lo que se haya importado, abre la ficha de Obsidian en **Conexiones** y desconéctalo. Las notas y sus versiones anteriores desaparecerán de tu Machine. Si usas Obsidian Sync, al desconectarlo también se detendrá la sincronización con tu Machine. Tu bóveda no cambiará.

Si seleccionas otra bóveda, se iniciará una conexión nueva, Personal de forma predeterminada. Las notas de la bóveda anterior desaparecerán de tu Machine.
