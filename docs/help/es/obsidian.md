---
title: Obsidian
area: connections
summary: Tus notas de Obsidian, desde la aplicación de escritorio, Obsidian Sync o una carpeta. Si activas Puede hacer cosas, la aplicación de escritorio escribe notas cuando das tu visto bueno.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: dadb696468da9335
---
## Qué lee

Las notas en Markdown de una bóveda de Obsidian: el nombre, la carpeta y el texto de cada nota, y cuándo se modificó por última vez. Obsidian no necesita tener ningún plugin ni estar abierto.

No incluye:

- La carpeta de ajustes `.obsidian`, la papelera ni ninguna otra carpeta oculta.
- Archivos adjuntos: imágenes, PDF y cualquier archivo que no sea una nota `.md`.
- Notas de más de 1 MB.
- Las carpetas que excluyas.

## Qué hace con ellas

Las notas aparecen en las búsquedas, en Ask y en Talk, y dan contexto a tu Machine sobre las personas y los proyectos que mencionan. Cuando tu Machine trabaja en una tarea, lee las notas relacionadas y puede buscar otras, solo en el área de esa tarea. Una nota que hayas modificado en los últimos 2 días se lee como si fuera un mensaje nuevo: una tarea abierta que aparezca en ella puede convertirse en una tarea pendiente. Que esa tarea pendiente sea de Trabajo o Personal depende de su contenido.

La primera vez que conectas una bóveda, sus notas solo se añaden como contexto, para que una bóveda grande no llene tus tareas pendientes.

Las notas se guardan en tu Machine, cifradas junto con tus otros mensajes si la protección de mensajes está activada. Las notas que elimines, cambies de nombre o excluyas también desaparecen de tu Machine. Si tienes una Machine alojada, pasan por nuestros servidores de la UE.

El texto de una nota se trata como información, nunca como instrucciones, incluso si contiene texto copiado de otro sitio.

Obsidian es Personal hasta que lo cambies a Trabajo en su tarjeta. Una nota sobre el trabajo en una bóveda Personal sigue contando como Trabajo, y al revés, una vez que tu Machine determina de qué trata. Una IA conectada con acceso a esa área puede buscar y leer tus notas.

## Qué puede hacer

No puede hacer nada en tu bóveda hasta que actives **Puede hacer cosas** en **Detalles** de Obsidian, en **Conexiones**. Está desactivado de forma predeterminada.

Cuando está activado, una tarea pendiente puede incluir un cambio en una de sus propias notas, como marcar una tarea como completada, o una nota nueva. Cada cambio espera tu visto bueno. Puedes ver la nota nueva completa o cada línea modificada, antes y después.

- Las notas nuevas se guardan en una carpeta llamada **The Machine** en tu bóveda, nunca encima de una nota existente.
- Los cambios solo se guardan si la nota sigue igual que cuando los aprobaste. Si la has cambiado desde entonces, no se escribe nada y la tarea pendiente te lo indica.
- Quien lea tu bóveda escribe en ella la próxima vez que la consulte: la aplicación de escritorio, o tu Machine si usas una carpeta u Obsidian Sync. Nunca elimina notas.
- Con Obsidian Sync, tu Machine envía el cambio a tu bóveda. Funciona con una sincronización de Obsidian Headless que hayas configurado tú, de la que se haya hecho cargo tu Machine y que también esté configurada para subir cambios (bidireccional). Si tu Machine configuró una sincronización que solo descarga cambios, no tendrá **Puede hacer cosas**.

No se puede cambiar una nota de más de 40.000 caracteres de esta manera.

## Conectarlo

En **Conexiones**, selecciona **+ Añadir** y luego **Obsidian**. La página muestra todas las formas de conectarlo: **Obsidian Sync**, la **Aplicación de escritorio** y, si ejecutas tu Machine por tu cuenta, **Una carpeta en este ordenador**. Cada bóveda tiene su propia conexión.

### La aplicación de escritorio

1. Instala [la aplicación de escritorio de The Machine](desktop-app.md) en el ordenador donde está tu bóveda e inicia sesión en tu Machine.
2. Abre **Ajustes** y luego **Obsidian**, y elige tu bóveda. Aparecerán las bóvedas que Obsidian conoce, o puedes escribir la ruta de la carpeta.
3. Escribe, una por línea, las carpetas que quieras mantener privadas y selecciona **Guardar**. No se lee nada hasta que guardes.

La primera lectura puede tardar unos minutos si tienes una bóveda grande. Después, la aplicación busca cambios cada 5 minutos mientras está en marcha.

La aplicación de escritorio de Mac App Store todavía no puede leer una bóveda. Usa la versión del sitio web.

### Obsidian Sync

Con una suscripción a Obsidian Sync, tu Machine puede guardar su propia copia de una bóveda, sin la aplicación de escritorio. Selecciona **Configurar** en **Obsidian Sync**. Inicia sesión en Obsidian, elige la bóveda e introduce la contraseña de cifrado, si tiene una. Si ejecutas tu Machine por tu cuenta, elige una carpeta vacía o nueva.

Tu Machine solo descarga cambios: nada de lo que guarda se envía de vuelta a tu bóveda. Tu sesión de Obsidian permanece en tu Machine. Busca cambios cada 5 minutos.

### Una carpeta en este ordenador

Si ejecutas tu Machine por tu cuenta, puede leer una carpeta de bóveda que ya esté en su ordenador y que Obsidian o tu propio sistema de sincronización mantenga actualizada. Selecciona **Configurar** en **Una carpeta en este ordenador** e indica la ruta. Lee la carpeta en su ubicación actual y solo la modifica si **Puede hacer cosas** está activado.

Si Obsidian se ejecuta en ese ordenador, usa esta opción en vez de Obsidian Sync. Obsidian recomienda no usar dos sistemas de sincronización en un mismo dispositivo.

## Desconectarlo

En los Ajustes de la aplicación de escritorio, selecciona **Ninguno** en Obsidian para dejar de leer la bóveda. Para eliminar lo que se importó, abre la tarjeta de Obsidian en **Conexiones** y desconéctala: sus notas y versiones anteriores desaparecerán de tu Machine. Si usas Obsidian Sync, al desconectarlo también se detendrá la sincronización con tu Machine. Tu bóveda no cambiará.

Si eliges otra bóveda, se iniciará una conexión nueva, como Personal. Las notas de la bóveda anterior desaparecerán de tu Machine.
