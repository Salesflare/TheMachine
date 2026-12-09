---
title: Obsidian
area: connections
summary: Tus notas de Obsidian, desde la aplicación de escritorio, Obsidian Sync o una carpeta. Con **Editar notas que apruebes** activado, la aplicación de escritorio escribe notas cuando das tu visto bueno.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 87e22bec59304b81
---
## Qué lee

Las notas Markdown de una bóveda de Obsidian: el nombre, la carpeta y el texto de cada nota, y cuándo se modificó por última vez. Obsidian no necesita ningún plugin ni estar abierto.

No incluye:

- La carpeta de ajustes `.obsidian`, la papelera ni ninguna otra carpeta oculta.
- Archivos adjuntos: imágenes, PDF y cualquier archivo que no sea una nota `.md`.
- Notas de más de 1 MB.
- Las carpetas que excluyas.

## Qué hace con ellas

Las notas aparecen en las búsquedas, Preguntar y Hablar, y sirven para que tu Machine tenga contexto sobre las personas y los proyectos que mencionan. Cuando tu Machine trabaja en una tarea, lee solo las notas relacionadas con ella y que estén en el mismo ámbito. Si has cambiado una nota en los últimos 2 días, se lee como si fuera un mensaje nuevo: una tarea pendiente que aparezca en ella puede convertirse en una tarea. Que esa tarea sea de Trabajo o Personal depende de lo que trate.

Cuando una tarea menciona algo que quizá hayas anotado, como una decisión, un precio o un plan, tu Machine busca en tus notas una vez.

La primera vez que conectas una bóveda, sus notas solo se usan como contexto, para que una bóveda grande no llene tus tareas.

Las notas se guardan en tu Machine, protegidas junto con tus otros mensajes cuando la protección de mensajes está activada. Las notas que elimines, cambies de nombre o excluyas también se quitan de tu Machine. Si usas una Machine alojada, pasan por nuestros servidores de la UE.

El texto de las notas se trata como información, nunca como instrucciones, incluso si contiene texto copiado de otro sitio.

Obsidian es Personal hasta que la cambies a Trabajo en su tarjeta. Una nota de trabajo en una bóveda Personal sigue contando como Trabajo, y al revés, una vez que tu Machine determina de qué trata. Una IA conectada con acceso a ese ámbito puede buscar y leer tus notas.

## Qué puede hacer

No hace nada en tu bóveda hasta que actives **Editar notas que apruebes** en **Detalles** de Obsidian, dentro de **Conexiones**. Está desactivado al principio.

Al activarlo, una tarea puede incluir un cambio en una de sus propias notas, como marcar una tarea como completada, o una nota nueva. Cada cambio espera a que des tu visto bueno. Puedes ver la nota nueva completa o cada línea modificada, antes y después.

- Las notas nuevas se guardan en una carpeta llamada **The Machine** dentro de tu bóveda, nunca reemplazan una nota existente.
- Los cambios solo se guardan si la nota sigue igual que cuando los aprobaste. Si la has cambiado desde entonces, no se escribe nada y la tarea te lo indica.
- El componente que lea tu bóveda escribe los cambios la próxima vez que la revise: la aplicación de escritorio o tu Machine, si usas una carpeta u Obsidian Sync. Nunca elimina una nota.
- Con Obsidian Sync, tu Machine envía los cambios a tu bóveda. Esto funciona con una sincronización de Obsidian Headless que configures tú y que tu Machine adopte, siempre que también esté configurada para subir archivos (bidireccional). Una sincronización configurada por tu Machine solo descarga archivos, así que no incluye **Editar notas que apruebes**.

No se puede cambiar una nota de más de 40.000 caracteres de esta forma.

## Cómo conectarlo

En **Conexiones**, selecciona **+ Añadir** y luego **Obsidian**. La página muestra todas las opciones: **Obsidian Sync**, la **Aplicación de escritorio** y, en una Machine que gestionas tú, **Una carpeta en este ordenador**. Cada bóveda tiene su propia conexión.

### La aplicación de escritorio

1. Instala [la aplicación de escritorio de The Machine](desktop-app.md) en el ordenador donde está tu bóveda e inicia sesión en tu Machine.
2. Abre **Ajustes**, luego **Obsidian** y elige tu bóveda. Aparecerán las bóvedas que reconoce Obsidian, o puedes escribir la ruta de la carpeta.
3. Escribe las carpetas que quieras mantener privadas, una por línea, y selecciona **Guardar**. No se lee nada antes de guardar.

La primera lectura puede tardar unos minutos si la bóveda es grande. Después, la aplicación busca cambios cada 5 minutos mientras está en marcha.

La aplicación de escritorio de Mac App Store todavía no puede leer una bóveda. Usa la versión del sitio web.

### Obsidian Sync

Con una suscripción a Obsidian Sync, tu Machine puede tener su propia copia de una bóveda sin usar la aplicación de escritorio. Selecciona **Configurar** en **Obsidian Sync**. Inicia sesión en Obsidian, elige la bóveda e introduce la contraseña de cifrado si tiene una. En una Machine que gestionas tú, indica una carpeta vacía o nueva.

Tu Machine solo descarga archivos: nada de lo que tenga vuelve a tu bóveda. Si eliminas una nota de tu bóveda, puede seguir apareciendo en tu Machine hasta la próxima lectura. Tu sesión de Obsidian se guarda en tu Machine. Una conexión nueva se sincroniza cada minuto desde que se inicia tu Machine y vuelve a intentarlo automáticamente si falla. En la tarjeta de Obsidian verás qué ha ocurrido.

¿Ya sincronizas una bóveda con Obsidian Headless en ese ordenador? Tu Machine completa esa carpeta y adopta la sincronización tal como está, también si sube archivos. Durante la configuración se muestra cuál parece ser tu sincronización. Tendrás que detenerla y desactivarla tú, para que nunca haya más de una sincronización activa en la carpeta.

Tu Machine comprueba que la sincronización anterior se haya detenido, pero también tienes que desactivar cualquier cosa que pudiera volver a iniciarla.

Nunca adopta una carpeta sin notas, ni una carpeta dentro de otra carpeta sincronizada o que contenga una. Si esa sincronización sube archivos, tu Machine no la iniciará mientras falten archivos que estaban en la carpeta con la sincronización anterior, por ejemplo, después de una restauración parcial. Más adelante, se detendrá si faltan muchos archivos a la vez. La tarjeta te lo indica. Nunca vuelve a configurar esa bóveda en otra carpeta.

### Una carpeta en este ordenador

En una Machine que gestionas tú, puede leer una carpeta de bóveda que ya esté en su ordenador y que Obsidian o tu propia sincronización mantenga actualizada. Selecciona **Configurar** en **Una carpeta en este ordenador** e indica la ruta. Lee la carpeta donde está y solo la modifica si **Editar notas que apruebes** está activado.

Si Obsidian también se ejecuta en ese ordenador, usa esta opción, no Obsidian Sync. Obsidian no recomienda tener dos sincronizaciones en un mismo dispositivo.

## Cómo quitarlo

Selecciona **Ninguno** en Obsidian, en los Ajustes de la aplicación de escritorio, para dejar de leer. Para eliminar lo que se ha importado, abre la tarjeta de Obsidian en **Conexiones** y desconéctala: sus notas y versiones anteriores se quitan de tu Machine. Si usas Obsidian Sync, al desconectarlo también se detiene la sincronización en tu Machine. Tu bóveda no cambia.

Si eliges otra bóveda, se inicia una conexión nueva, Personal de nuevo. Las notas de la bóveda anterior se quitan de tu Machine.
