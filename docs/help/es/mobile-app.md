---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, cómo compartir contenido con The Machine desde cualquier app y grabación de notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: fc1cf68e0edde42b
---
La app móvil abre tu propio panel, con la misma sesión que en la web. Descárgala desde [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o desde [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, que aparece al principio de Tareas, te recomienda descargarla. En el navegador de un móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanearlo con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda correspondiente. En **Ajustes**, **Apps** aparecen las dos tiendas al principio, o solo la tienda del móvil si estás en uno. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes**, **Apps** desde un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

**Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros) abre la ventana de inicio de sesión del móvil. Al terminar, vuelves a la app y la nueva conexión aparece en **Conexiones** automáticamente.

Si la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al volver del reposo, y recupera el mensaje de chat que estabas escribiendo. En un Mac o un iPad con teclado, pulsa Cmd+R para volver a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si estás en el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre la tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se abren en el navegador, como antes. Los enlaces a una Machine autohospedada siguen abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones con las que se creó.

## Notificaciones

La primera vez que se abre, la app te pregunta si quieres permitir las notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista; la notificación de la mañana abre el día de hoy en **Calendario**; el resumen del equipo abre Tareas, y una pregunta del Fleet abre su tarea. El texto de las tareas no pasa por Apple, Google ni el servicio de The Machine: solo transmiten una frase fija, como «Hay una tarea que necesita tu atención».

Después, la app le pide a tu propia Machine el título de la tarea y el siguiente paso, como «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y las actualizaciones del Fleet, lo que ha ocurrido. Si no puede conectarse con tu Machine, se queda la frase fija. En Android indica cuántas tareas tienes pendientes, como «Tienes 2 tareas pendientes».

Una notificación incluye **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** si aún no has empezado la tarea. Estas opciones funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los últimos pasos, siempre se abre la app. Hay una notificación por tarea: «Preparando» pasa a «Lista» y desaparece cuando completas o pospones la tarea, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que confirmaste, su notificación indica **Hecho** y qué ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puedes hacerlo la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene la frase fija. Lo mismo ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no hay nada que pueda mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelva a estar conectado.

Siguen las mismas reglas que las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Para recibirlas en una Machine autohospedada, necesitas The Machine Network; la app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin configurar nada. Di el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, ordenadas por fecha de vencimiento.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide confirmación. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y te vuelve a pedir confirmación. En Actividad se indica que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Las notificaciones de tu móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y luego abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

Mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los Ajustes rápidos o al widget de la pantalla de inicio. La pantalla te recuerda que debes avisar a las personas de la reunión de que estás grabando. La grabación solo empieza cuando tocas **Empezar a grabar**.

La grabación continúa aunque apagues la pantalla o abras otra app. La notificación muestra el tiempo y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, la grabación se pausa y continúa cuando termina la llamada. Puedes grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de la reunión y tareas de seguimiento, igual que con una grabación desde el [reloj](wear-os.md#record-meeting-notes). Si coincide exactamente con una reunión del calendario, usa su nombre para las notas. Cada clip de 30 segundos se elimina del móvil cuando tu Machine lo recibe.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelvas a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. Si cierras la app mientras grabas, se conserva y se envía lo que hayas grabado hasta ese momento.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado: [Hablar en vivo](talk-live.md#on-your-watch) desde la muñeca, una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de la grabación de notas de reuniones. Consulta [App para relojes Wear OS](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y agrégala. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de los PDF y rellena la tarea con lo que es, el siguiente paso y su fecha. El archivo va directamente a tu Machine y se queda allí.

También puedes compartir contenido con el panel instalado como app en Android: solo tienes que elegirlo en el menú para compartir.

Los planes y la facturación no aparecen en la app. En **Ajustes** sigue estando **Abrir cuenta**, para eliminar tu cuenta.
