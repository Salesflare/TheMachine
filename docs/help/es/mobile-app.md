---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: recibe notificaciones de tus tareas y comparte contenido con The Machine desde cualquier app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: e02b9483d5dca2b5
---
La app móvil abre tu propio panel, con la misma sesión que en la web. Descárgala en [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te la recomienda. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios para ordenador, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. En **Ajustes**, **Apps** aparecen las dos tiendas al principio o solo la tienda de tu móvil si estás en él. En un ordenador, también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. Si la tienes autohospedada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pide permiso antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

Al elegir **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando terminas, vuelves a la app y la nueva conexión aparece automáticamente en **Conexiones**.

Si la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al salir del reposo, y recupera el mensaje que estabas escribiendo en un chat. En un Mac o iPad con teclado, pulsa Cmd+R para volver a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel abren la app si está instalada en el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. El enlace abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se abren en el navegador como antes. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede reclamar las direcciones con las que se creó.

## Notificaciones

La app te pide permiso para enviar notificaciones cuando la abres por primera vez. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, la notificación de la mañana abre el día de hoy en el **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. Apple, Google y el servicio de The Machine no reciben el texto de ninguna tarea: solo transmiten un mensaje fijo, como «Te necesita una tarea».

Después, la app le pide a tu propia Machine el título de la tarea y el siguiente paso, como «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha pasado. Si no puede conectarse con tu Machine, se mantiene el mensaje fijo. En Android indica cuántas tareas tienes pendientes, como «Tienes 2 tareas pendientes».

Una notificación incluye **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** si aún no has empezado la tarea. Puedes usar estas opciones después de desbloquear el móvil, sin abrir la app. Para enviar algo o completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando completas o pospones la tarea, desde la app o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación muestra **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puedes hacerlo la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene el mensaje fijo. También se mantiene si la pantalla de bloqueo oculta el contenido de las notificaciones. Cuando no puede mostrar nada, dice «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelve a estar conectado.

Siguen las mismas reglas que las notificaciones push en la web: las opciones que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras usas un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Para recibirlas en una Machine autohospedada necesitas The Machine Network; la app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin configurar nada. Di el nombre de la app en la petición, como «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué he prometido?»: tus promesas pendientes, ordenadas por fecha de vencimiento.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide confirmación. Se envía al cabo de 10 segundos, así que aún puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado entretanto, Siri lee la nueva versión y vuelve a pedirte confirmación. En Actividad se indica que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y luego abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Comparte contenido con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: de qué se trata, cuál es el siguiente paso y su fecha. El archivo va directamente a tu Machine y se queda allí.

También puedes compartir contenido con el panel instalado como app en Android: selecciónalo en la hoja para compartir, como harías con cualquier otra app.

En la app no aparecen los planes ni la facturación. **Abrir cuenta**, en **Ajustes**, sigue disponible para eliminar tu cuenta.
