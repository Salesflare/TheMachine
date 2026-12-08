---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones para tus tareas, compartir contenido con The Machine desde cualquier app y grabar notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 0801c5514c029e53
---
La app móvil abre tu propio panel, con la misma sesión que en la web. Descárgala desde el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o desde [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te la recomienda. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador, aparece un código QR para escanear con el móvil y enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda correcta. En **Ajustes**, **Apps** aparecen las dos tiendas en la parte superior o solo la tienda de tu móvil si estás en un móvil. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autoalojada, abre **Ajustes**, **Apps** en un ordenador. Debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse, y sigues iniciando sesión en tu propia Machine.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá en **Conexiones** automáticamente.

Cuando la app no puede conectarse a tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al volver del reposo. El mensaje que estabas escribiendo en un chat también vuelve a aparecer. En un Mac o un iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, un enlace a tu panel abre la app si está instalada en el móvil. Por ejemplo, **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se abren en el navegador como antes. Los enlaces de una Machine autoalojada siguen abriéndose en el navegador: una app solo puede asociarse a las direcciones para las que se creó.

## Notificaciones

La app te pide permiso para enviar notificaciones al abrirla por primera vez. Toca una para abrir el contenido correspondiente: una tarea aparece resaltada en tu lista; por la mañana, se abre el **Calendario** de hoy; el resumen del equipo abre Tareas, y una pregunta del Fleet abre su tarea. Apple, Google y el servicio de The Machine no reciben el texto de ninguna tarea: solo transmiten un mensaje fijo, como «Hay una tarea que te necesita».

Después, la app le pide a tu propia Machine el título de la tarea y el siguiente paso, por ejemplo, «Responder a Sam» y «Envía a Sam: el martes a las 10:00 me va bien». El resumen de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el del equipo, sus primeros elementos; y la actualización del Fleet, lo que ha ocurrido. Si no puede conectarse a tu Machine, se queda el mensaje fijo. En Android, indica cuántas tareas tienes pendientes, por ejemplo: «Tienes 2 tareas pendientes».

Cada notificación tiene las opciones **Posponer** (hasta mañana) y **Marcar como hecho**, y **Hazlo** si todavía no has empezado la tarea. Funcionan cuando desbloqueas el móvil, sin abrir la app. Para enviar algo y completar los últimos pasos, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando completas o pospones la tarea, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que confirmaste, su notificación muestra **Hecho** y lo que ha ocurrido hasta que toques **Entendido** en Tareas. En iPhone, puede esperar hasta que vuelvas a abrir la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene el mensaje fijo. Lo mismo ocurre si la pantalla bloqueada oculta el contenido de las notificaciones. Si no hay nada que mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse a tu Machine cuando llega una notificación, mostrará los detalles cuando vuelva a conectarse.

Se aplican las mismas reglas que a las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones**, como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Una Machine autoalojada necesita The Machine Network para recibirlas; la app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin tener que configurar nada. Di el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, primero las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee a quién se envía, el asunto, el borrador completo y sus archivos adjuntos, y después te pide confirmación. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a preguntarte. En Actividad aparece que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app para Android también puede enviar las notificaciones del móvil a tu Machine, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y después abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

Mantén pulsado el icono de The Machine y toca **Grabar reunión**. La pantalla te recuerda que debes avisar a las personas de la reunión de que estás grabando. La grabación solo empieza cuando tocas **Empezar a grabar**.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra la hora y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, la grabación se pausa y se reanuda cuando termina. Puedes grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de reunión y tareas de seguimiento, igual que con una grabación del [reloj](wear-os.md#record-meeting-notes). Si solo hay una reunión que coincide con ese horario en el calendario, las notas llevan su nombre. Cada fragmento de 30 segundos se borra del móvil cuando tu Machine lo recibe.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelvas a conectarte. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. Si cierras la app mientras grabas, se guarda y se envía todo lo que se haya grabado hasta ese momento.

## Reloj Wear OS

La app para Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Desde la muñeca puedes usar [Hablar en vivo](talk-live.md#on-your-watch), una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de grabar notas de reuniones. Consulta [App para relojes Wear OS](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

También basta con compartir un archivo, como una factura o una carta. Tu Machine lee el texto de los PDF y completa la tarea con lo que es, el siguiente paso y su fecha. El archivo se envía directamente a tu Machine y se queda allí.

La versión del panel instalada como app en Android también permite compartir contenido: selecciónala en el menú para compartir, igual que harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue disponible en **Ajustes** para que puedas eliminar tu cuenta.
