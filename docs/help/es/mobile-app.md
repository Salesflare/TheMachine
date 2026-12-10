---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, cómo compartir contenido con The Machine desde cualquier app y grabación de notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: cf4e84522c95ec91
---
La app móvil abre tu propio panel, con la misma sesión que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te la recomienda. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios web de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador, aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda que corresponde. En **Ajustes**, **Apps** aparecen las dos tiendas arriba, o solo la tienda de tu móvil si estás en él. En un ordenador, también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pide permiso antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la hoja de inicio de sesión del móvil. Al terminar, vuelves a la app y la nueva conexión aparece en **Conexiones** automáticamente.

Si la app no puede conectarse a tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al reactivarse después de estar en reposo. El mensaje que estabas escribiendo en un chat también vuelve a aparecer. En un Mac o un iPad con teclado, pulsa Cmd+R para volver a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los abres desde el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. El enlace abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se abren en el navegador, como antes. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones con las que se creó.

## Notificaciones

La primera vez que se abre, la app te pide permiso para enviar notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, la notificación de la mañana abre el día de hoy en el **Calendario**, el resumen del equipo abre Tareas y una pregunta de Fleet abre su tarea. El texto de una tarea no pasa por Apple, Google ni el servicio de The Machine: solo transmiten un mensaje fijo, como «Hay una tarea que necesita tu atención».

Después, la app le pide a tu Machine el título de la tarea y el siguiente paso, como «Responder a Sam» con «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y una actualización de Fleet, lo que ha pasado. Si no puede conectarse a tu Machine, se mantiene el mensaje fijo. En Android indica cuántas tareas tienes pendientes, como «Tienes 2 tareas pendientes».

Las notificaciones incluyen **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para las tareas que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» pasa a «Lista» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación indica **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puedes dejarlo así hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene el mensaje fijo. Lo mismo ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no puede mostrar nada, indica «Toca para abrir». Si el móvil no puede conectarse a tu Machine cuando llega una notificación, muestra los detalles en cuanto vuelve a estar conectado.

Siguen las mismas reglas que las notificaciones push en la web: las opciones que elegiste para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras usas un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Para recibirlas en una Machine autohospedada, necesitas The Machine Network; la app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin tener que configurar nada. Di el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». También encontrarás los mismos atajos en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o una empresa.
- «¿Qué prometí?»: tus promesas pendientes, ordenadas por fecha de vencimiento, empezando por la más próxima.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y después te pide que lo confirmes. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado entretanto, Siri lee la nueva versión y vuelve a pedirte que la confirmes. En la actividad se indica que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar a tu Machine las notificaciones del móvil, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y luego abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

Mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los ajustes rápidos o al widget de la pantalla de inicio. La pantalla te recuerda que debes avisar a las personas de la reunión de que estás grabando. La grabación solo empieza cuando tocas **Empezar a grabar**.

La grabación continúa aunque apagues la pantalla o abras otra app. La notificación muestra el tiempo y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, la grabación se pausa y continúa cuando termina la llamada. Puedes grabar hasta 2 horas de audio.

Tu Machine lo convierte en notas de la reunión y tareas de seguimiento, igual que una grabación del [reloj](wear-os.md#record-meeting-notes). Si en ese momento hay exactamente una reunión en el calendario, pone su nombre a las notas. Tu Machine elimina del móvil cada clip de 30 segundos en cuanto lo recibe.

Al empezar una reunión presencial que aparece en tu calendario, tiene a otra persona y no incluye un enlace de vídeo, el móvil pregunta **¿Grabar <meeting>?**. Tócala para abrir **Grabar reunión** con el nombre de esa reunión y, después, toca **Empezar a grabar**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelves a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. Si cierras la app mientras grabas, se conserva y se envía lo que se haya grabado hasta ese momento.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Desde la muñeca puedes usar [Hablar en directo](talk-live.md#on-your-watch), además de una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), y grabar notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

También basta con compartir un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: de qué se trata, cuál es el siguiente paso y su fecha. El archivo va directamente a tu Machine y se queda allí.

La versión de tu panel instalada como app en Android también permite compartir contenido: selecciónala en la hoja para compartir, como harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue estando en **Ajustes**, por si quieres eliminar tu cuenta.
