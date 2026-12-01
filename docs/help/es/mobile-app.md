---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas y opción de compartir contenido con The Machine desde cualquier app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: aaa455a08eb6dd9d
---
La app móvil abre tu propio panel con la sesión iniciada, igual que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de **Tareas**, te la recomienda. En el navegador de un móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios web de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. En **Ajustes**, **Apps** aparecen las dos tiendas en la parte superior, o solo la tienda de tu móvil si estás en uno. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. Si es una Machine autogestionada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pide confirmación antes de conectarse y se mantiene el inicio de sesión propio de tu Machine.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y los demás), se abre la pantalla de inicio de sesión del móvil. Al terminar, vuelves a la app y la nueva conexión aparece automáticamente en **Conexiones**.

Cuando la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al salir del reposo, y recupera el mensaje de chat que estabas escribiendo. En un Mac o iPad con teclado, Cmd+R vuelve a cargar la página.

## Notificaciones

La app te pide permiso para enviar notificaciones al abrirla por primera vez. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, la notificación de la mañana abre el día de hoy en **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de una tarea nunca pasa por Apple, Google ni el servicio de The Machine: solo transmiten una frase fija, como «Hay una tarea que te necesita».

Después, la app pide a tu propia Machine el título de la tarea y el siguiente paso, por ejemplo, «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana indica qué tienes pendiente y la hora de tu primera reunión; el resumen del equipo incluye sus primeros elementos y una actualización del Fleet, lo que ha ocurrido. Si no puede conectarse con tu Machine, se mantiene la frase fija. En Android indica cuántas tareas tienes pendientes, por ejemplo, «Tienes 2 tareas pendientes».

Una notificación incluye **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** si aún no has empezado la tarea. Estas opciones funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que confirmaste, su notificación indica **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puede esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene la frase fija. Lo mismo ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no hay nada que pueda mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles en cuanto vuelve a estar conectado.

Se aplican las mismas reglas que a las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Una Machine autogestionada necesita The Machine Network para recibirlas; la app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin necesidad de configurarla. Incluye el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué he prometido?»: tus promesas pendientes, ordenadas por fecha de vencimiento, empezando por la más próxima.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee a quién se envía, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide confirmación. Se envía al cabo de 10 segundos, así que aún puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a pedirte confirmación. En Actividad se indica que se aprobó con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y, después, abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y añádela. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: de qué se trata, el siguiente paso y la fecha. El archivo va directamente a tu Machine y se queda allí.

El panel instalado como app en Android también puede recibir contenido compartido: selecciónalo en la hoja para compartir de la misma manera.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue disponible en **Ajustes** para que puedas eliminar tu cuenta.
