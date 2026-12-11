---
title: La app para móvil
area: getting-started
summary: The Machine como app en iPhone y Android: notificaciones de tus tareas, compartir contenido con The Machine desde cualquier app y grabar notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 69c90d27198cba58
---
La app para móvil abre tu propio panel, con la misma sesión que en la web. Descárgala en [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, que aparece en la parte superior de Tareas, te la recomienda. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios web de escritorio, aparecen los enlaces a ambas tiendas. En un ordenador, aparece un código QR para escanear con el móvil y enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda correcta. En **Ajustes**, **Apps** aparecen las dos tiendas arriba, o solo la tienda de tu móvil si estás en un móvil. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conectarla

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

En Android, **Cerrar sesión** en **Ajustes**, **Cuenta** te lleva a la pantalla de inicio de sesión de la app.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá por sí sola en **Conexiones**.

Si la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En Mac, si al volver del modo de reposo la ventana aparece en blanco, la app vuelve a abrir la página automáticamente. También recupera el mensaje de chat que estabas escribiendo. En Mac o iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los tocas en el móvil, por ejemplo, **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre la tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se siguen abriendo en el navegador. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede abrir automáticamente direcciones para las que se haya creado.

## Notificaciones

La primera vez que se abre, la app te pregunta si quieres permitir las notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista; la notificación de la mañana abre el día de hoy en **Calendario**; la del resumen del equipo abre Tareas, y una pregunta del Fleet abre su tarea. Ningún texto de una tarea pasa por Apple, Google ni el servicio de The Machine: solo transmiten un mensaje fijo, como «Una tarea te necesita».

Después, la app le pide a tu Machine el título y el siguiente paso de la tarea, por ejemplo, «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; la del resumen del equipo, sus primeros elementos; y la actualización del Fleet, lo que ha pasado. Si no puede conectarse con tu Machine, se queda el mensaje fijo. En Android indica cuántas tareas están pendientes, por ejemplo, «Tienes 2 tareas pendientes».

Las notificaciones tienen las opciones **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para una tarea que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo o completar los últimos pasos, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando la tarea se completa o se pospone, aquí o en cualquier otro sitio.

Cuando se completa un paso que confirmaste, su notificación indica **Hecho** y qué ha pasado, hasta que toques **Entendido** en Tareas. En iPhone, puede esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene el mensaje fijo. Lo mismo ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no puede mostrar nada, indica «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelva a estar conectado.

Siguen las mismas reglas que las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** detiene sus notificaciones. Para recibirlas en una Machine autohospedada, hace falta The Machine Network; la app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin configurar nada. Di el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas pendientes y promesas con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, empezando por las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide que confirmes. Se envía al cabo de 10 segundos, así que todavía puedes tocar **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a pedirte que confirmes. En Actividad se indica que lo aprobaste con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y después abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

En la app de Android, toca **+** en la parte superior y elige **Grabar reunión**. La pantalla te recuerda que avises a las personas de la reunión de que vas a grabarla. La grabación solo empieza cuando tocas **Iniciar grabación**.

Para abrir esta opción desde fuera de la app, mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los Ajustes rápidos o el widget a la pantalla de inicio.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra la duración y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, la grabación se pausa y continúa cuando termine. Se pueden grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de reunión y tareas de seguimiento, igual que con una grabación del [reloj](wear-os.md#record-meeting-notes). Si coincide exactamente con una reunión del calendario, pone ese nombre a las notas. Cuando tu Machine recibe cada fragmento de 30 segundos, lo elimina del móvil.

Al empezar una reunión presencial de tu calendario, si hay otra persona y no tiene enlace de vídeo, el móvil pregunta **¿Grabar <meeting>?**. Tócala para abrir **Grabar reunión** con el nombre de esa reunión y, después, **Iniciar grabación**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelvas a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. **Descartar** elimina la grabación pendiente del móvil y de la lista. Si no se puede eliminar, sigue en la lista para que puedas volver a intentarlo.

Si cierras la app mientras grabas, se conserva y se envía lo que se haya grabado hasta ese momento.

## Reloj con Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado: [Hablar en directo](talk-live.md#on-your-watch) desde la muñeca, una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), y la grabación de notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

También puedes compartir un archivo sin más, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: qué es, el siguiente paso y su fecha. El archivo se envía directamente a tu Machine y se queda allí.

El panel instalado como app en Android también recibe lo que compartas: selecciónalo en la hoja para compartir, igual que cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** en **Ajustes** sigue disponible para eliminar tu cuenta.
