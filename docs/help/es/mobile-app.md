---
title: La app para móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, compartir contenido con The Machine desde cualquier app y grabar notas de reuniones en Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 1586c461a2262791
---
La app abre tu propio panel, con la sesión iniciada igual que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, al principio de Tareas, te la sugiere. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. En **Ajustes**, **Apps** aparecen las dos tiendas al principio, o solo la tienda del móvil si estás en uno. En un ordenador también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conectarla

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

En Android, **Cerrar sesión**, en **Ajustes**, **Cuenta**, vuelve a la pantalla de inicio de sesión de la app.

Al **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá por sí sola en **Conexiones**.

Si la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En Mac, la app también vuelve a abrir la página automáticamente si su ventana aparece en blanco después de estar en reposo, y recupera el mensaje de chat que estabas escribiendo. En Mac o iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los tocas en el móvil, por ejemplo, **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace si la app no está instalada siguen abriéndose en el navegador. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones para las que se ha creado.

## Notificaciones

La primera vez que se abre, la app te pregunta si permites las notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, el resumen de la mañana abre el día de hoy en el **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de las tareas no pasa por Apple, Google ni el servicio de The Machine: solo transmiten una frase fija, como «Hay una tarea que te necesita».

Después, la app pide a tu propia Machine el título de la tarea y el siguiente paso, por ejemplo, «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». El resumen de la mañana incluye lo que está pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha pasado. Si no puede conectarse con tu Machine, se queda la frase fija. En Android indica cuántas tareas tienes pendientes, por ejemplo, «Tienes 2 tareas pendientes».

Las notificaciones incluyen **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para las tareas que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales siempre se abre la app. Hay una notificación por tarea: «Preparando» pasa a «Lista» y desaparece cuando la tarea se completa o se pospone, aquí o en cualquier otro sitio.

Cuando se completa un paso que has confirmado, la notificación muestra **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone puede esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se muestra la frase fija. También se muestra si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no hay nada que mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelve a estar conectado.

Siguen las mismas reglas que las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones**, como **Teléfono con la app**. **Quitar** detiene las notificaciones en ese móvil. Una Machine autohospedada necesita The Machine Network para enviarlas; la app funciona sin ellas.

En el móvil, toca **Enviar una prueba** en **Este dispositivo**. Si la prueba indica que las notificaciones están desactivadas y aparece **Activar**, tócalo para volver a configurar este móvil.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin que tengas que configurar nada. Di el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas pendientes y promesas con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, ordenadas de la fecha de vencimiento más próxima a la más lejana.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y después te pide que confirmes. Se envía al cabo de 10 segundos, así que todavía puedes tocar **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a preguntarte. En la actividad se indica que lo has aprobado con Siri.

Siri solo funciona con el móvil desbloqueado. Necesita una Machine con la última versión.

## Notificaciones del móvil (Android)

La app de Android también puede enviar a tu Machine las notificaciones del móvil, para que los mensajes de cualquier app lleguen a tus tareas. Primero te explica cómo funciona y después abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Grabar notas de reuniones (Android)

En la app de Android, toca **+** arriba y elige **Grabar reunión**. La pantalla te recuerda que debes avisar a las personas de la reunión de que vas a grabar. La grabación solo empieza cuando tocas **Iniciar grabación**.

Para abrir esta función desde fuera de la app, mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los ajustes rápidos o el widget a la pantalla de inicio.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra la hora, **Pausar** o **Reanudar**, y **Detener**. Si recibes una llamada, se pausa y se reanuda cuando termina. Se pueden grabar hasta 2 horas de audio.

Tu Machine convierte la grabación en notas de la reunión y tareas de seguimiento, igual que con una grabación del [reloj](wear-os.md#record-meeting-notes). Pone a las notas el nombre de la reunión del calendario de esa hora si solo hay una que coincida. Cada fragmento de 30 segundos se elimina del móvil cuando tu Machine lo recibe.

Al empezar una reunión presencial del calendario que tenga otra persona y no incluya un enlace de vídeo, el móvil te pregunta **¿Grabar <meeting>?**. Tócalo para abrir **Grabar reunión** con el nombre de esa reunión y después **Iniciar grabación**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no hay conexión, la grabación se queda en el móvil y se envía cuando vuelves a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. **Descartar** elimina la grabación pendiente del móvil y de la lista. Si no se puede eliminar, se queda en la lista para que puedas volver a intentarlo.

Si cierras la app mientras grabas, se guarda y se envía lo que se haya grabado hasta entonces.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado: [Hablar en directo](talk-live.md#on-your-watch) desde la muñeca, una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de grabación de notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, enlace o archivo que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: qué es, cuál es el siguiente paso y su fecha. El archivo va directamente a tu Machine y se queda allí.

También puedes compartir contenido con el panel instalado como app en Android: elígelo en el menú para compartir, como harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue estando en **Ajustes**, para que puedas eliminar tu cuenta.
