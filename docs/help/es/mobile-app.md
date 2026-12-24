---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, cómo compartir contenido con The Machine desde cualquier app y notas de reuniones grabadas en Android.
covers: mobile-app
code: machine/notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 2f2b8815afdd6b94
---
La app móvil abre tu propio panel con la misma sesión que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te la recomienda. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. **Ajustes**, **Apps** muestra las dos tiendas en la parte superior, o solo la tienda de tu móvil si estás en él. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conectarla

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pide confirmación antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

En Android, **Cerrar sesión**, en **Ajustes**, **Cuenta**, te lleva a la pantalla de inicio de sesión de la app.

Al **Iniciar sesión con** un servicio de **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá en **Conexiones** automáticamente.

Si la app no puede acceder a tu Machine, te lo indica y vuelve a intentarlo automáticamente. En Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al reactivarse después de la suspensión. El mensaje de chat que estabas escribiendo también vuelve a aparecer. En Mac o en un iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los abres desde el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

El enlace **Abrir en The Machine** en el cuerpo de una tarea copiada de TickTick también la abre en la app.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no sea compatible con la app se abren en el navegador como antes. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede gestionar las direcciones para las que se creó.

## Notificaciones

La primera vez que se abre, la app te pide permiso para enviar notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, la notificación de la mañana abre el día de hoy en el **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de las tareas nunca pasa por los servicios de Apple, Google o The Machine: solo transmiten una frase fija, como «Hay una tarea que necesita tu atención».

Después, la app pide a tu Machine el título de la tarea y el siguiente paso, por ejemplo «Responde a Sam» y «Envía a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que está pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha pasado. Si no puede acceder a tu Machine, se mantiene la frase fija. En Android indica cuántas tareas tienes pendientes, por ejemplo «Tienes 2 tareas pendientes».

Una notificación incluye **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para una tarea que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Lista» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, la notificación indica **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puedes hacerlo la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene la frase fija. Lo mismo ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no puede mostrar nada, indica «Toca para abrir». Si el móvil no puede acceder a tu Machine cuando llega una notificación, muestra los detalles en cuanto vuelve a estar conectado.

Se aplican las mismas reglas que a las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras usas un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones**, como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Una Machine autohospedada necesita The Machine Network para enviarlas; la app funciona sin ellas.

En el móvil, toca **Enviar una prueba** en **Este dispositivo**. Si la prueba indica que las notificaciones están desactivadas y aparece **Activar**, tócalo para volver a configurar este móvil.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin configurarla. Incluye el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas abiertas y promesas con una persona o empresa.
- «¿Qué prometí?»: tus promesas abiertas, primero las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee a quién se envía, el asunto, el borrador completo y sus archivos adjuntos, y luego te pide confirmación. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado entretanto, Siri lee la nueva versión y vuelve a pedirte confirmación. La actividad indica que diste el visto bueno con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar las notificaciones del móvil a tu Machine, para que los mensajes de cualquier app lleguen a tus tareas. Primero te explica cómo funciona y luego abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

En la app de Android, toca **+** en la parte superior y elige **Grabar reunión**. La pantalla te recuerda que debes avisar a las personas de la reunión de que vas a grabar. La grabación solo empieza cuando tocas **Empezar a grabar**.

Para abrir esta función desde fuera de la app, mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los ajustes rápidos o al widget de la pantalla de inicio.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra el tiempo y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, la grabación se pausa y continúa cuando termina. Se pueden grabar hasta 2 horas de audio.

Tu Machine lo convierte en notas de reunión y tareas de seguimiento, igual que una grabación desde el [reloj](wear-os.md#record-meeting-notes). Si solo hay una reunión coincidente, pone a las notas el nombre de la reunión del calendario que coincide con esa hora. Cada fragmento de 30 segundos se borra del móvil cuando tu Machine lo recibe.

Al empezar una reunión presencial del calendario con otra persona y sin enlace de vídeo, el móvil pregunta **¿Grabar <meeting>?**. Tócala para abrir **Grabar reunión** con el nombre de esa reunión y luego toca **Empezar a grabar**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelves a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. **Descartar** elimina la grabación pendiente del móvil y de la lista. Si no se puede eliminar, se queda en la lista para que puedas volver a intentarlo.

Si cierras la app mientras grabas, se conserva y se envía lo que se haya grabado hasta ese momento.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Desde la muñeca puedes usar [Hablar en vivo](talk-live.md#on-your-watch), además de una complicación, un mosaico y una lista de tareas (**Hablar**, **Marcar como hecho** y **Posponer**), y grabar notas de reuniones. Consulta [App para relojes Wear OS](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y agrégala. No se añade nada hasta que lo hagas.

En iPhone o iPad, si compartes varias cosas seguidas y luego abres la app, estarán todas ahí, en el mismo orden en que las compartiste. Lo que no quepa en una tarea (5 archivos) se abrirá la próxima vez que abras la app.

También puedes compartir un archivo sin nada más, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: qué es, el siguiente paso y su fecha. El archivo se envía directamente a tu Machine y se queda allí.

El panel instalado como app en Android también recibe contenido compartido: selecciónalo en el menú para compartir como harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue disponible en **Ajustes** para que puedas eliminar tu cuenta.
