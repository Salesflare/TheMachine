---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: recibe notificaciones de tus tareas y compártelas con The Machine desde cualquier app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: 3c7e0bfcc2f0c290
---
La app móvil abre tu propio panel con la misma sesión que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te recomienda instalarla. En el navegador de un móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios web de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanearlo con el móvil y los enlaces a ambas tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. En **Ajustes**, **Apps** aparecen las dos tiendas en la parte superior, o solo la tienda de tu móvil si estás en uno. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autoalojada, abre **Ajustes** y **Apps** en un ordenador. Debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión de tu móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá en **Conexiones** automáticamente.

Si la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si aparece en blanco al volver de la suspensión. Además, recupera el mensaje de chat que estabas escribiendo. En un Mac o iPad con teclado, Cmd+R vuelve a cargar la página.

## Notificaciones

La app te pide permiso para enviar notificaciones la primera vez que la abres. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, el resumen de la mañana abre el **Calendario** de hoy, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de las tareas no pasa por Apple, Google ni el servicio de The Machine. Solo transmiten un mensaje fijo, como «Hay una tarea pendiente».

Después, la app pide a tu Machine el título de la tarea y el siguiente paso, como «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me viene bien». El resumen de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha ocurrido. Si no puede conectarse con tu Machine, se queda el mensaje fijo. En Android indica cuántas tareas tienes pendientes, por ejemplo: «Tienes 2 tareas pendientes».

Las notificaciones incluyen **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para las tareas que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo o completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación muestra **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puede esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene el mensaje fijo. Lo mismo ocurre si la pantalla bloqueada oculta el contenido de las notificaciones. Si no puede mostrar nada, aparece «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelva a estar conectado.

Se aplican las mismas reglas que a las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones**, como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Una Machine autoalojada necesita The Machine Network para enviarlas. La app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin tener que configurar nada. Di el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué he prometido?»: tus promesas pendientes, empezando por la que vence antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee el destinatario, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide confirmación. Se envía al cabo de 10 segundos, así que todavía puedes tocar **Deshacer** en el chat de la tarea. Si el borrador cambia mientras tanto, Siri lee la nueva versión y vuelve a pedirte confirmación. En Actividad se indica que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

También basta con compartir un archivo, como una factura o una carta. Tu Machine lee el texto de los PDF y completa la tarea: de qué se trata, el siguiente paso y su fecha. El archivo va directamente a tu Machine y se queda allí.

El panel instalado como app en Android también admite contenido compartido. Solo tienes que elegirlo en el menú para compartir.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue estando en **Ajustes** para que puedas eliminar tu cuenta.
