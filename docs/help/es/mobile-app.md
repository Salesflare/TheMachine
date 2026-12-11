---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, comparte contenido con The Machine desde cualquier app y graba notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: d864501ca369bd22
---
La app móvil abre tu panel personal con la sesión iniciada, igual que en la web. Descárgala desde el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o desde [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te recomienda descargarla. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador, aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. En **Ajustes**, **Apps** aparecen las dos tiendas al principio o solo la tienda de tu móvil si estás en un móvil. En un ordenador, también aparece la app de escritorio para Windows, Mac y Linux. Consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. Si la tienes alojada por tu cuenta, abre **Ajustes**, **Apps** en un ordenador. Debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pide confirmación antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

En Android, **Cerrar sesión**, en **Ajustes**, **Cuenta**, te lleva a la pantalla de inicio de sesión de la app.

Si eliges **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá en **Conexiones** automáticamente.

Si la app no puede conectarse a tu Machine, te lo indica y vuelve a intentarlo automáticamente. En Mac, la app también vuelve a abrir la página automáticamente si la ventana se queda en blanco al reactivarse tras estar en reposo. También recupera el mensaje que estabas escribiendo en un chat. En Mac o iPad con teclado, pulsa Cmd+R para volver a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los abres desde el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se siguen abriendo en el navegador. Los enlaces de una Machine alojada por tu cuenta siguen abriéndose en el navegador: una app solo puede reclamar las direcciones con las que se creó.

## Notificaciones

La primera vez que se abre, la app te pide permiso para enviarte notificaciones. Toca una para abrir lo que indica: una tarea aparece destacada en tu lista, la notificación de la mañana abre el día de hoy en **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. Apple, Google y el servicio de The Machine no reciben el texto de ninguna tarea. Solo transmiten un mensaje fijo, como «Hay una tarea pendiente».

Después, la app le pide a tu Machine el título de la tarea y el siguiente paso, por ejemplo, «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros puntos; y una actualización del Fleet, lo que ha pasado. Si no puede conectarse a tu Machine, se queda el mensaje fijo. En Android indica cuántas tareas tienes pendientes, como «Tienes 2 tareas pendientes».

Las notificaciones tienen las opciones **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para las tareas que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales siempre se abre la app. Solo hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que confirmaste, la notificación muestra **Hecho** y lo que ha pasado, hasta que toques **Entendido** en Tareas. En iPhone, puedes esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se muestra el mensaje fijo. También ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no hay nada que mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse a tu Machine cuando llega una notificación, muestra los detalles en cuanto vuelva a conectarse.

Se aplican las mismas reglas que a las notificaciones push en la web: tus preferencias para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones**, como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Para recibirlas, una Machine alojada por tu cuenta necesita The Machine Network. La app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin necesidad de configurarla. Di el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, empezando por la que vence antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide que confirmes. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a pedirte confirmación. En la actividad se indica que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app para Android también puede enviar a tu Machine las notificaciones del móvil, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y luego abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Graba notas de reuniones (Android)

Mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los Ajustes rápidos o el widget a la pantalla de inicio. La pantalla te recuerda que debes avisar a las personas de la reunión de que estás grabando. La grabación solo empieza cuando tocas **Empezar a grabar**.

La grabación continúa aunque apagues la pantalla o abras otra app. La notificación muestra la duración y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, la grabación se pausa y se reanuda cuando termina. Puedes grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de la reunión y tareas de seguimiento, igual que con una grabación desde el [reloj](wear-os.md#record-meeting-notes). Si hay exactamente una reunión en el calendario que coincide con la hora de la grabación, pone ese nombre a las notas. Cada fragmento de 30 segundos se borra del móvil cuando tu Machine lo recibe.

Al empezar una reunión presencial que aparece en tu calendario, si hay otra persona y no tiene enlace de videollamada, el móvil te pregunta **¿Grabar <meeting>?**. Tócalo para abrir **Grabar reunión** con el nombre de la reunión y luego **Empezar a grabar**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelvas a conectarte. En **Grabar reunión** aparece con las opciones **Enviar ahora** y **Descartar**. **Descartar** borra la grabación pendiente del móvil y de la lista. Si no se puede borrar, permanece en la lista para que puedas intentarlo de nuevo.

Si cierras la app mientras grabas, se guarda y se envía lo que hayas grabado hasta ese momento.

## Reloj Wear OS

La app para Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Desde la muñeca puedes usar [Hablar en directo](talk-live.md#on-your-watch), además de una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), y grabar notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

## Comparte contenido con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y añádela. No se añade nada hasta que lo hagas.

También basta con compartir un archivo, como una factura o una carta. Tu Machine lee el texto de los PDF y completa la tarea: qué es, el siguiente paso y la fecha. El archivo se envía directamente a tu Machine y se queda allí.

También puedes compartir contenido con el panel instalado como app en Android: elígelo en la hoja para compartir, igual que las demás apps.

Los planes y la facturación no aparecen en la app. En **Ajustes** sigue estando **Abrir cuenta**, para que puedas eliminar tu cuenta.
