---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, compartir contenido con The Machine desde cualquier app y grabar notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 92210b217f0e295b
---
La app móvil abre tu propio panel, con la sesión iniciada igual que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te la sugiere. En el navegador de un móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, verás los enlaces a ambas tiendas. En un ordenador, verás un código QR para escanear con el móvil y enlaces a ambas tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. **Ajustes**, **Apps** muestra las dos tiendas en la parte superior, o solo la tienda de tu móvil si estás en un móvil. En un ordenador, también muestra la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes** y **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

En Android, **Cerrar sesión**, en **Ajustes** y **Cuenta**, te lleva a la pantalla de inicio de sesión de la app.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Al terminar, vuelves a la app y la nueva conexión aparece en **Conexiones** automáticamente.

Si la app no puede conectarse a tu Machine, te lo dice y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al salir del reposo, y recupera el mensaje de chat que estabas escribiendo. En un Mac o un iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los abres desde el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

El enlace **Abrir en The Machine** en el cuerpo de una copia de TickTick también abre esa tarea en la app.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace si no tienes la app se abren en el navegador, como antes. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede abrir direcciones para las que se haya creado.

## Notificaciones

La app te pide permiso para enviar notificaciones la primera vez que la abres. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, el resumen de la mañana abre el día de hoy en el **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de las tareas nunca pasa por Apple, Google ni el servicio de The Machine: solo transmiten una frase fija, como «Hay una tarea pendiente».

Después, la app le pide a tu propia Machine el título y el siguiente paso de la tarea, por ejemplo, «Responde a Sam» con «Enviar a Sam: el martes a las 10:00 me va bien». El resumen de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha ocurrido. Si no puede conectarse a tu Machine, se queda la frase fija. En Android indica cuántas tareas tienes pendientes, como «Tienes 2 tareas pendientes».

Las notificaciones incluyen **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para una tarea que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los últimos pasos, siempre se abre la app. Hay una notificación por tarea: «Preparando» pasa a «Para revisar» y desaparece cuando completas o pospones la tarea, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que confirmaste, la notificación muestra **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puedes esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene la frase fija. También se muestra esa frase si la pantalla bloqueada oculta el contenido de las notificaciones. Cuando no hay nada que pueda mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse a tu Machine cuando llega una notificación, muestra los detalles al volver a conectarse.

Siguen las mismas reglas que las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Una Machine autohospedada necesita The Machine Network para enviarlas; la app funciona sin ellas.

En el móvil, toca **Enviar una prueba** en **Este dispositivo**. Si la prueba indica que las notificaciones están desactivadas y aparece **Activar**, tócalo para volver a configurar el móvil.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin tener que configurar nada. Di el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas pendientes y promesas con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, primero las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién se envía, el asunto, todo el borrador y sus archivos adjuntos, y luego te pide confirmación. Se envía en 10 segundos, así que todavía puedes tocar **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a pedirte confirmación. En Actividad se indica que lo aprobaste con Siri.

Siri solo funciona si el móvil está desbloqueado. Necesita una Machine con la última versión.

## Notificaciones del móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y luego abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

En la app de Android, toca **+** en la parte superior y elige **Grabar reunión**. La pantalla te recuerda que debes avisar a las personas de la reunión de que estás grabando. La grabación solo empieza cuando tocas **Empezar a grabar**.

Para abrir esta función sin entrar en la app, mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el botón **Grabar reunión** a los ajustes rápidos o al widget de la pantalla de inicio.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra la duración, **Pausar** o **Reanudar**, y **Detener**. Se pausa si recibes una llamada y continúa cuando termina. Puedes grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de la reunión y tareas de seguimiento, igual que con una grabación del [reloj](wear-os.md#record-meeting-notes). Si hay exactamente una reunión en el calendario que coincide con esa hora, pone ese nombre a las notas. Cada fragmento de 30 segundos se elimina del móvil cuando tu Machine lo recibe.

Al empezar una reunión presencial del calendario que incluye a otra persona y no tiene enlace de vídeo, el móvil te pregunta **¿Grabar <meeting>?**. Tócala para abrir **Grabar reunión** con el nombre de esa reunión y luego **Empezar a grabar**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no tienes conexión, la grabación espera en el móvil y se envía cuando vuelves a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. **Descartar** elimina del móvil y de la lista la grabación pendiente. Si no se puede eliminar, permanece en la lista para que puedas volver a intentarlo.

Si cierras la app durante la grabación, se conserva y se envía lo que se haya grabado hasta ese momento.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado: [Hablar en vivo](talk-live.md#on-your-watch) desde la muñeca, una complicación, un botón y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de la grabación de notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que has compartido. Revísalo, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

En un iPhone o iPad, comparte varias cosas seguidas y abre la app después: aparecerán todas, en el orden en que las compartiste. Lo que no quepa en una tarea (5 archivos) se abrirá la próxima vez que abras la app.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: qué es, el siguiente paso y la fecha. El archivo se envía directamente a tu Machine y se queda allí.

La versión de Android del panel instalada como app también permite compartir contenido: selecciónala en el menú de compartir, igual que cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta**, en **Ajustes**, sigue disponible para eliminar tu cuenta.
