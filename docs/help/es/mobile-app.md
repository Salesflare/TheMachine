---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, cómo compartir contenido con The Machine desde cualquier app y grabación de notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 14334420eeb12fd6
---
La app móvil abre tu propio panel con la misma sesión que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te recomienda instalarla. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces de ambas tiendas. En un ordenador aparece un código QR para escanear con el móvil y enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda correspondiente. En **Ajustes**, **Apps** aparecen las dos tiendas al principio, o solo la tienda del móvil si estás en uno. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conectarla

En una Machine alojada, la app inicia sesión con tu cuenta. Si la alojas tú, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

En Android, **Cerrar sesión**, en **Ajustes**, **Cuenta**, te lleva a la pantalla de inicio de sesión de la app.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, vuelves a la app y la nueva conexión aparece automáticamente en **Conexiones**.

Si la app no puede conectarse a tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al volver de la suspensión. También reaparece el mensaje de chat que estabas escribiendo. En un Mac o un iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los tocas desde el móvil. Por ejemplo, **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. El enlace abre esa tarea o su chat.

El enlace **Abrir en The Machine** del cuerpo de una copia de TickTick también abre esa tarea en la app.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se abren en el navegador como antes. Los enlaces de una Machine alojada por ti seguirán abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones con las que se creó.

## Notificaciones

La primera vez que se abre, la app te pide permiso para enviar notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, el resumen de la mañana abre el día de hoy en **Calendario**, el informe del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de las tareas no pasa por Apple, Google ni el servicio de The Machine. Solo se transmite una frase fija, como «Hay una tarea que necesita tu atención».

Después, la app le pide a tu Machine el título y el siguiente paso de la tarea, como «Responder a Sam» con «Enviar a Sam: el martes a las 10:00 me va bien». El resumen de la mañana incluye lo que te espera y la hora de tu primera reunión; el informe del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha ocurrido. Si no puede conectarse a tu Machine, se mantiene la frase fija. En Android indica cuántas tareas tienes pendientes, por ejemplo, «Hay 2 tareas que necesitan tu atención».

Las notificaciones tienen las opciones **Posponer** (hasta mañana) y **Marcar como hecho**, y **Hazlo** para las tareas que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación muestra **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puedes dejarlo hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene la frase fija. También se mantiene si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no puede mostrar nada, indica «Toca para abrir». Si el móvil no puede conectarse a tu Machine cuando llega una notificación, muestra los detalles cuando vuelva a estar conectado.

Se aplican las mismas reglas que a las notificaciones push en la web: tus preferencias para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Para recibirlas en una Machine alojada por ti, necesitas The Machine Network. La app funciona sin ellas.

En el móvil, toca **Enviar una prueba** debajo de **Este dispositivo**. Si la prueba indica que las notificaciones están desactivadas y aparece **Activar**, tócalo para volver a configurar este móvil.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin necesidad de configurarla. Di el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas y promesas pendientes con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, primero las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee a quién se envía, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide confirmación. Se envía en 10 segundos, así que aún puedes tocar **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a pedirte confirmación. La actividad indica que diste el visto bueno con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine para que los mensajes de cualquier app lleguen a tus tareas. Primero te explica cómo funciona y después abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

En la app de Android, toca **+** arriba y elige **Grabar reunión**. La pantalla te recuerda que debes avisar a las personas de la reunión de que la estás grabando. La grabación solo empieza cuando tocas **Empezar a grabar**.

Para abrir esta función desde fuera de la app, mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el botón **Grabar reunión** a los ajustes rápidos o el widget a la pantalla de inicio.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra el tiempo y las opciones **Pausar** o **Reanudar**, y **Detener**. Si recibes una llamada, se pausa y se reanuda cuando termina. Puedes grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de la reunión y tareas de seguimiento, igual que con una grabación del [reloj](wear-os.md#record-meeting-notes). Si solo hay una reunión del calendario que coincida con esa hora, usa su nombre para las notas. Cuando tu Machine recibe cada fragmento de 30 segundos, este se elimina del móvil.

Al empezar una reunión presencial de tu calendario, si hay otra persona y no tiene enlace de vídeo, el móvil te pregunta **¿Grabar <meeting>?**. Toca el aviso para abrir **Grabar reunión** con el nombre de esa reunión y luego toca **Empezar a grabar**. Las notas se guardan en esa reunión. Puedes desactivar **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelvas a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. **Descartar** elimina la grabación pendiente del móvil y de la lista. Si no se puede eliminar, se queda en la lista para que puedas volver a intentarlo.

Si cierras la app mientras se está grabando, se guarda y se envía lo que se haya grabado hasta ese momento.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Permite usar [Hablar en directo](talk-live.md#on-your-watch) desde la muñeca y ofrece una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de grabar notas de reuniones. Consulta [App de The Machine para Wear OS](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísalos, añade una fecha si quieres y crea la tarea. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: de qué se trata, cuál es el siguiente paso y su fecha. El archivo se envía directamente a tu Machine y se queda allí.

También puedes compartir contenido con el panel instalado como app en Android: selecciónalo en la hoja para compartir, igual que harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue estando disponible en **Ajustes** para que puedas eliminar tu cuenta.
