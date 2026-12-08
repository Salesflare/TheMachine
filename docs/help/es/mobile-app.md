---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: recibe notificaciones de tus tareas y comparte contenido con The Machine desde cualquier app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: c372d7b1e218a420
---
La app móvil abre tu propio panel con la misma sesión que en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, te recomienda descargarla. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios web de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador, aparece un código QR para escanear con el móvil y enlaces a las dos tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda adecuada. En **Ajustes**, **Apps** aparecen las dos tiendas en la parte superior, o solo la tienda de tu móvil si estás usando uno. En un ordenador, también aparece la app de escritorio para Windows, Mac y Linux. Consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. Si la tienes alojada por tu cuenta, abre **Ajustes**, **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pregunta antes de conectarse y sigue siendo necesario iniciar sesión en tu Machine.

Si tocas **Iniciar sesión con** un servicio en **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión de tu móvil. Al terminar, vuelves a la app y la nueva conexión aparece por sí sola en **Conexiones**.

Si la app no puede conectarse a tu Machine, te lo indica y vuelve a intentarlo automáticamente. En un Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al reactivarse tras la suspensión. Además, recupera el mensaje de chat que estabas escribiendo. En un Mac o un iPad con teclado, pulsa Cmd+R para volver a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los tocas desde el móvil. Por ejemplo, **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace sin una app se abren en el navegador, como antes. Los enlaces de una Machine alojada por tu cuenta siguen abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones para las que se ha creado.

## Notificaciones

La primera vez que se abre, la app te pregunta si quieres permitir las notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista; la notificación de la mañana abre el día de hoy en el **Calendario**; el resumen del equipo abre Tareas; y una pregunta del Fleet abre su tarea. El texto de las tareas no pasa por Apple, Google ni el servicio de The Machine: solo transmiten un mensaje fijo, como «Hay una tarea pendiente para ti».

Después, la app le pide a tu propia Machine el título de la tarea y el siguiente paso, como «Responder a Sam» con «Enviar a Sam: el martes a las 10:00 me va bien». La notificación de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el resumen del equipo, sus primeros elementos; y las actualizaciones del Fleet, lo que ha pasado. Si no puede conectarse a tu Machine, se mantiene el mensaje fijo. En Android, indica cuántas tareas tienes pendientes, como «Tienes 2 tareas pendientes».

Una notificación incluye **Posponer** (hasta mañana) y **Marcar como hecho**, además de **Hazlo** para una tarea que aún no has empezado. Puedes usarlos después de desbloquear el móvil, sin abrir la app. Para enviar algo o completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Para revisar» y desaparece cuando la tarea se completa o se pospone, desde aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación indica **Hecho** y lo que ha pasado, hasta que toques **Entendido** en Tareas. En iPhone, puedes esperar hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se mantiene el mensaje fijo. Lo mismo ocurre si la pantalla bloqueada oculta el contenido de las notificaciones. Si no puede mostrar nada, aparece «Toca para abrir». Si el móvil no puede conectarse a tu Machine cuando llega una notificación, muestra los detalles cuando vuelva a conectarse.

Se aplican las mismas reglas que a las notificaciones push en la web: las opciones que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Para recibirlas en una Machine alojada por tu cuenta, necesitas The Machine Network. La app funciona sin ellas.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin necesidad de configurarla. Di el nombre de la app en la petición, por ejemplo: «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añade una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas pendientes y promesas con una persona o empresa.
- «¿Qué prometí?»: tus promesas pendientes, empezando por la que vence antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos, y después te pide confirmación. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** desde el chat de la tarea. Si el borrador ha cambiado entretanto, Siri lee la nueva versión y vuelve a preguntarte. En Actividad se indica que diste el visto bueno con Siri.

Siri solo funciona con el móvil desbloqueado. Necesitas una Machine con la última versión.

## Notificaciones del móvil (Android)

La app de Android también puede enviar a tu Machine las notificaciones del móvil, para que los mensajes de cualquier app lleguen a tus tareas. Primero te lo explica y, después, abre los ajustes de Android para permitir el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Desde la muñeca puedes usar [Hablar en vivo](talk-live.md#on-your-watch) por completo, acceder a una complicación y un mosaico con tus tareas principales (**Hablar**, **Marcar como hecho** y **Posponer**) y grabar notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

## Compartir con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre una **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y créala. No se añade nada hasta que lo hagas.

También puedes compartir solo un archivo, como una factura o una carta. Tu Machine lee el texto de los PDF y completa la tarea: de qué se trata, el siguiente paso y la fecha. El archivo va directamente a tu Machine y se queda allí.

El panel instalado como app en Android también permite compartir contenido: selecciónalo en el menú para compartir, igual que harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue estando disponible en **Ajustes** para que puedas eliminar tu cuenta.
