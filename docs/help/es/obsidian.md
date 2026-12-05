---
title: Obsidian
area: connections
summary: Tus notas de Obsidian, desde la aplicación de escritorio, Obsidian Sync o una carpeta. Si activas **Editar notas que apruebes**, la aplicación de escritorio escribe las notas cuando das el visto bueno.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: c14d45d853df0b2e
---
## Qué lee

Las notas Markdown de una bóveda de Obsidian: el nombre, la carpeta y el texto de cada nota, y cuándo se modificó por última vez. Obsidian no necesita ningún complemento ni estar abierto.

No incluye:

- La carpeta de ajustes `.obsidian`, la papelera ni ninguna otra carpeta oculta.
- Archivos adjuntos: imágenes, PDF y cualquier archivo que no sea una nota `.md`.
- Notas de más de 1 MB.
- Las carpetas que excluyas.

## Qué hace con ellas

Las notas aparecen en la búsqueda, Ask y Talk, y dan contexto a tu Machine sobre las personas y los proyectos que mencionan. Cuando tu Machine trabaja en una tarea, lee las notas relacionadas y puede consultar otras, pero solo en el área de esa tarea. Una nota que hayas modificado en los últimos 2 días se lee como un mensaje nuevo: una tarea abierta en ella puede generar una tarea. Si esa tarea es de Trabajo o Personal depende de su contenido.

Cuando conectas una bóveda por primera vez, sus notas se añaden solo como contexto, para que una bóveda grande no llene tu lista de tareas.

Las notas se guardan en tu Machine, cifradas junto con tus otros mensajes cuando la protección de mensajes está activada. Si borras, cambias de nombre o excluyes una nota, también desaparece de tu Machine. Si usas una Machine alojada, las notas pasan por nuestros servidores en la UE.

El texto de una nota se trata como información, nunca como instrucciones, incluso si contiene texto copiado de otro sitio.

Obsidian es Personal hasta que cambies la opción a Trabajo en su ficha. Una nota sobre trabajo en una bóveda Personal sigue contando como Trabajo, y viceversa, cuando tu Machine haya determinado de qué trata. Una IA conectada con acceso a esa área puede buscar y leer tus notas.

## Qué puede hacer

No modifica nada en tu bóveda hasta que actives **Editar notas que apruebes** en **Detalles** de Obsidian, en **Conexiones**. Está desactivado de forma predeterminada.

Si lo activas, una tarea puede incluir un cambio en una de sus propias notas, como marcar una tarea como hecha, o una nota nueva. Cada cambio espera a que des el visto bueno. Puedes ver la nota nueva completa o cada línea modificada, antes y después.

- Las notas nuevas se guardan en una carpeta llamada **The Machine** en tu bóveda. Nunca sustituyen una nota existente.
- Los cambios solo se guardan si la nota sigue igual que cuando los aprobaste. Si la modificaste desde entonces, no se escribe nada y la tarea te lo indica.
- El componente que lea tu bóveda la modifica la próxima vez que la consulte: la aplicación de escritorio o tu Machine, si usas una carpeta u Obsidian Sync. Nunca borra notas.
- Con Obsidian Sync, tu Machine envía el cambio a tu bóveda. Esto funciona con una sincronización de Obsidian Headless que hayas configurado tú y que tu Machine haya asumido, también si está configurada para subir cambios (bidireccional). Una sincronización configurada por tu Machine solo descarga cambios, así que no tiene **Editar notas que apruebes**.

No se puede modificar así una nota de más de 40.000 caracteres.

## Conéctalo

En **Conexiones**, selecciona **+ Añadir** y luego **Obsidian**. La página muestra todas las opciones: **Obsidian Sync**, la **Aplicación de escritorio** y, en una Machine que ejecutes tú, **Una carpeta en este ordenador**. Cada bóveda tiene su propia conexión.

### La aplicación de escritorio

1. Instala [la aplicación de escritorio de The Machine](desktop-app.md) en el ordenador donde está tu bóveda e inicia sesión en tu Machine.
2. Abre **Ajustes**, selecciona **Obsidian** y elige tu bóveda. Aparecerán las bóvedas que Obsidian reconoce, o puedes escribir la ruta de la carpeta.
3. Escribe en líneas separadas las carpetas que quieras mantener en privado y selecciona **Guardar**. No se lee nada antes de que guardes.

La primera lectura puede tardar unos minutos si la bóveda es grande. Después, la aplicación busca cambios cada 5 minutos mientras está en funcionamiento.

La aplicación de escritorio de Mac App Store todavía no puede leer una bóveda. Usa la versión del sitio web.

### Obsidian Sync

Con una suscripción a Obsidian Sync, tu Machine puede guardar su propia copia de una bóveda, sin la aplicación de escritorio. Selecciona **Configurar** en **Obsidian Sync**. Inicia sesión en Obsidian, elige la bóveda e introduce la contraseña de cifrado, si tiene una. Si usas una Machine que ejecutas tú, indica una carpeta vacía o nueva.

Tu Machine solo descarga cambios: nada de lo que tenga vuelve a tu bóveda. Una nota borrada de la bóveda puede seguir apareciendo en tu Machine hasta la próxima lectura. Tu sesión de Obsidian se guarda en tu Machine. Una conexión nueva se sincroniza cada minuto desde que se inicia tu Machine y vuelve a intentarlo automáticamente si falla. En la ficha de Obsidian aparece lo que ha fallado.

¿Ya sincronizas una bóveda con Obsidian Headless en ese ordenador? Tu Machine completa esa carpeta y asume la sincronización tal como está, también si sube cambios. Durante la configuración se muestra qué parece ser tu propia sincronización. Debes detenerla y desactivarla tú, para que solo haya una sincronización activa en la carpeta.

Tu Machine comprueba que la sincronización anterior se haya detenido, pero también debes desactivar cualquier cosa que pudiera volver a iniciarla.

Nunca asume una carpeta sin notas, ni una carpeta dentro de otra carpeta de sincronización o que contenga una. Si esa sincronización sube cambios, tu Machine no la iniciará mientras falten archivos que estaban en la carpeta con la sincronización anterior, por ejemplo, después de una restauración parcial. Más adelante, la detiene si desaparecen muchos archivos a la vez. La ficha te lo indica. Nunca vuelve a configurar esa bóveda en otra carpeta.

### Una carpeta en este ordenador

En una Machine que ejecutes tú, puede leer una carpeta de bóveda que ya esté en su ordenador y que Obsidian o tu propia sincronización mantengan actualizada. Selecciona **Configurar** en **Una carpeta en este ordenador** e indica la ruta. Lee la carpeta desde donde está y solo la modifica si está activado **Editar notas que apruebes**.

Si Obsidian se ejecuta en ese ordenador, usa esta opción en lugar de Obsidian Sync. Obsidian desaconseja usar dos sincronizaciones en un mismo dispositivo.

## Desconéctalo

Selecciona **Ninguno** en Obsidian, en los Ajustes de la aplicación de escritorio, para dejar de leer. Para quitar lo que se haya importado, abre la ficha de Obsidian en **Conexiones** y desconéctala: sus notas y versiones anteriores desaparecen de tu Machine. Si usas Obsidian Sync, al desconectarlo también se detiene la sincronización en tu Machine. Tu bóveda no cambia.

Si eliges otra bóveda, se inicia una conexión nueva, de tipo Personal. Las notas de la bóveda anterior desaparecen de tu Machine.
