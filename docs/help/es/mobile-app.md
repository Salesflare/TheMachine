---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas y la opción de compartir contenido con The Machine desde cualquier app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: 889ad986b1f8da56
---
La app móvil abre tu propio panel, con la misma sesión que en la web. Descárgala desde [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o desde [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te lo sugiere. En el navegador de un móvil, **Descargar** abre la tienda. En un móvil configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador, aparece un código QR para escanear con el móvil y los enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda correcta. **Ajustes**, **Apps** muestra las dos tiendas en la parte superior, o solo la tienda de tu móvil si estás en uno. En un ordenador, también aparece la app de escritorio para Windows, Mac y Linux. Consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autoalojada, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

Al tocar **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Cuando termines, volverás a la app y la nueva conexión aparecerá automáticamente en **Conexiones**.

Si la app no puede conectarse con tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco después de salir del reposo. También recupera los mensajes que estabas escribiendo en un chat. En un Mac o un iPad con teclado, pulsa Cmd+R para volver a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si la tienes en el móvil, como **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. El enlace abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace si no tienes la app se abren en el navegador, como antes. Los enlaces de una Machine autoalojada siguen abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones para las que se creó.

## Notificaciones

La app te pregunta si quieres permitir las notificaciones la primera vez que la abres. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, el resumen de la mañana abre el día de hoy en **Calendario**, el resumen del equipo abre Tareas y una pregunta del Fleet abre su tarea. El texto de una tarea nunca pasa por los servicios de Apple, Google ni The Machine: solo transmiten una frase fija, como «Hay una tarea pendiente».

Después, la app le pide a tu propia Machine el título y el siguiente paso de la tarea, por ejemplo, «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». El resumen de la mañana muestra lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y una actualización del Fleet, lo que ha ocurrido. Si no puede conectarse con tu Machine, se queda la frase fija. En Android, indica cuántas tareas tienes pendientes, por ejemplo, «Tienes 2 tareas pendientes».

Las notificaciones incluyen **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para una tarea que aún no has empezado. Funcionan después de desbloquear el móvil, sin abrir la app. Para enviar algo o completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» pasa a «Lista» y desaparece cuando terminas o pospones la tarea, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación indica **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puede esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene la frase fija. Lo mismo ocurre si la pantalla de bloqueo oculta el contenido de las notificaciones. Si no puede mostrar nada, indica «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelve a conectarse.

Siguen las mismas reglas que las notificaciones push en la web: las opciones que has elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras usas un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Para recibirlas en una Machine autoalojada, hace falta The Machine Network. La app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin configurar nada. Di el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «Qué tengo pendiente con alguien»: tus tareas y promesas pendientes con una persona o empresa.
- «Qué prometí»: tus promesas pendientes, primero las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador» por correo, chat o en un documento: Siri muestra y lee a quién se envía, el asunto, el borrador completo y sus archivos adjuntos; después te pide que lo confirmes. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y te lo vuelve a preguntar. La actividad indica que se dio el visto bueno con Siri.

Siri solo funciona con el móvil desbloqueado. Hace falta una Machine con la versión más reciente.

## Notificaciones del móvil (Android)

La app de Android también puede enviar a tu Machine las notificaciones del móvil, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y después abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado: [Hablar en vivo](talk-live.md#on-your-watch) desde la muñeca, una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de grabación de notas de reuniones. Consulta [App para relojes Wear OS](wear-os.md).

## Comparte con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que has compartido. Revísala, añade una fecha si quieres y agrégala. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: qué es, el siguiente paso y la fecha. El archivo va directamente a tu Machine y se queda allí.

También puedes compartir contenido con el panel instalado como app en Android: elígelo en el menú para compartir, igual que harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue disponible en **Ajustes** para que puedas eliminar tu cuenta.
