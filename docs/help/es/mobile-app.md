---
title: La app móvil
area: getting-started
summary: The Machine como app para iPhone y Android: notificaciones de tus tareas, cómo compartir contenido con The Machine desde cualquier app y cómo grabar notas de reuniones en Android.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: f7c8309c19f10b44
---
La app abre tu propio panel con la misma sesión que usas en la web. Descárgala en el [App Store](https://apps.apple.com/app/id6829875215) para iPhone y iPad, o en [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

La tarea **Saca más partido a The Machine**, que aparece al principio de Tareas, te sugiere descargarla. En el navegador del móvil, **Descargar** abre la tienda. Si el móvil está configurado para mostrar sitios de escritorio, aparecen los enlaces a las dos tiendas. En un ordenador aparece un código QR para escanear con el móvil y los enlaces a ambas tiendas.

En cualquier móvil, [themachine.computer/app](https://themachine.computer/app) abre la tienda correspondiente. En **Ajustes**, **Apps** aparecen las dos tiendas al principio, o solo la de tu móvil si estás en él. En un ordenador, también aparece la app de escritorio para Windows, Mac y Linux: consulta [La app de escritorio](desktop-app.md).

## Conéctala

En una Machine alojada, la app inicia sesión con tu cuenta. En una Machine autohospedada, abre **Ajustes** y **Apps** en un ordenador: debajo de las tiendas, **¿No estás en la Network?** muestra un código. Instala la app y escanéalo con la cámara del móvil, o escribe en la app la dirección que aparece debajo. La app te pide permiso antes de conectarse y sigues necesitando iniciar sesión en tu Machine.

En Android, **Cerrar sesión**, en **Ajustes**, **Cuenta**, te lleva a la pantalla de inicio de sesión de la app.

Al **Iniciar sesión con** un servicio de **Conexiones** (Shortcut, Notion, Slack, Zoom y otros), se abre la pantalla de inicio de sesión del móvil. Al terminar, vuelves a la app y la nueva conexión aparece automáticamente en **Conexiones**.

Si la app no puede conectarse con tu Machine, te avisa y vuelve a intentarlo automáticamente. En Mac, la app también vuelve a abrir la página automáticamente si la ventana aparece en blanco al reactivarse tras la suspensión. Además, recupera el mensaje de chat que estabas escribiendo. En Mac o iPad con teclado, Cmd+R vuelve a cargar la página.

## Los enlaces abren la app

En una Machine alojada, los enlaces a tu panel se abren en la app si los tocas desde el móvil, como **Open in The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks. Se abre esa tarea o su chat.

El enlace **Open in The Machine** del texto de una copia de una tarea de TickTick también abre esa tarea en la app.

Los demás enlaces a tu panel, los enlaces a la Machine de otra persona y cualquier enlace que no tenga la app se abren en el navegador como antes. Los enlaces de una Machine autohospedada siguen abriéndose en el navegador: una app solo puede hacerse cargo de las direcciones para las que se ha creado.

## Notificaciones

La primera vez que se abre, la app te pide permiso para enviar notificaciones. Toca una para abrir lo que indica: una tarea aparece resaltada en tu lista, el resumen de la mañana abre el **Calendario** de hoy, el resumen del equipo abre Tareas y una pregunta de Fleet abre su tarea. El texto de las tareas nunca pasa por Apple, Google ni el servicio de The Machine: solo transmiten una frase fija, como «Hay una tarea que te necesita».

Después, la app le pide a tu Machine el título y el siguiente paso de la tarea, por ejemplo, «Responder a Sam» y «Enviar a Sam: el martes a las 10:00 me va bien». El resumen de la mañana incluye lo que tienes pendiente y la hora de tu primera reunión; el del equipo, sus primeros elementos; y una actualización de Fleet, lo que ha pasado. Si no puede conectarse con tu Machine, se mantiene la frase fija. En Android, indica cuántas tareas te esperan, por ejemplo, «Tienes 2 tareas pendientes».

La notificación incluye **Posponer** (2 horas o hasta mañana si es un recordatorio) y **Marcar como hecha**, además de **Hazlo** para una tarea que aún no has empezado. Puedes usar estas opciones después de desbloquear el móvil, sin abrir la app. Para enviar algo y completar los pasos finales, siempre se abre la app. Hay una notificación por tarea: «Preparando» cambia a «Para revisar» y desaparece cuando la tarea se completa o se pospone, aquí o desde cualquier otro sitio.

Cuando se completa un paso que has confirmado, su notificación indica **Hecho** y lo que ha ocurrido, hasta que toques **Entendido** en Tareas. En iPhone, puede quedarse ahí hasta la próxima vez que abras la app.

Si desactivas **Texto en las notificaciones** en **Ajustes**, **Seguridad**, se muestra la frase fija. También se muestra si la pantalla bloqueada oculta el contenido de las notificaciones. Si no hay nada que mostrar, aparece «Toca para abrir». Si el móvil no puede conectarse con tu Machine cuando llega una notificación, muestra los detalles cuando vuelve a estar conectado.

Siguen las mismas reglas que las notificaciones push en la web: lo que hayas elegido para cada tipo en [Notificaciones](notifications.md), tu [horario laboral](work-hours.md) y ninguna notificación mientras estés usando un panel.

Cada móvil con la app aparece en **Ajustes**, **Notificaciones** como **Teléfono con la app**. **Quitar** desactiva sus notificaciones. Para recibirlas en una Machine autohospedada, necesitas The Machine Network. La app funciona sin ellas.

En el móvil, toca **Enviar una prueba** en **Este dispositivo**. Si la prueba indica que las notificaciones están desactivadas y aparece **Activar**, tócalo para configurar de nuevo este móvil.

## Siri

En iPhone y iPad, Siri funciona con The Machine sin que tengas que configurar nada. Di el nombre de la app en la petición, por ejemplo, «Añade una tarea en The Machine». Los mismos atajos están en la app Atajos.

- «Añadir una tarea», con tus propias palabras.
- «¿Qué tengo pendiente con alguien?»: tus tareas pendientes y promesas con una persona o empresa.
- «¿Qué he prometido?»: tus promesas pendientes, primero las que vencen antes.
- «Posponer una tarea» (hasta mañana) o «Marcar una tarea como hecha».
- «Enviar un borrador», por correo, chat o en un documento: Siri muestra y lee a quién va dirigido, el asunto, el borrador completo y sus archivos adjuntos. Después, te pide que confirmes. Se envía al cabo de 10 segundos, así que todavía puedes **Deshacer** en el chat de la tarea. Si el borrador ha cambiado mientras tanto, Siri lee la nueva versión y vuelve a pedirte confirmación. La actividad indica que se aprobó con Siri.

Siri solo funciona con el móvil desbloqueado. Necesitas una Machine con la última versión.

## Notificaciones del móvil (Android)

La app de Android también puede enviar a tu Machine las notificaciones del móvil, para que los mensajes de cualquier app lleguen a tus tareas. Primero te explica cómo funciona y, después, abre los ajustes de Android para que permitas el acceso a las notificaciones. Consulta [Notificaciones de Android](android.md).

## Habla desde cualquier app (Android)

En Android 10 y versiones posteriores, The Machine puede ser la app de asistente digital de tu móvil. El gesto de asistente abre [Hablar](talk-live.md) desde cualquier app.

1. En la app, ve a **Ajustes**, **General**, **Este dispositivo** y toca **Elegir**, junto a **Habla desde cualquier app**. Se abrirán los ajustes de Android.
2. Toca «App de asistente digital» o «App de asistente digital predeterminada» y elige The Machine. Android te avisa de que un asistente puede leer lo que aparece en la pantalla. Lo indica para todas las apps de asistente, pero The Machine no lo hace.

Después, desliza el dedo hacia dentro desde una esquina inferior de la pantalla o mantén pulsado el botón de encendido. Depende del móvil cuál de las dos opciones funciona. Es posible que tengas que elegir «Asistente digital» en los ajustes del botón de encendido. Si tienes tres botones en la parte inferior, mantén pulsado el del centro.

- Si el móvil está bloqueado, desbloquéalo primero y se iniciará Hablar.
- Pulsa Atrás para terminar Hablar y volver a la app que estabas usando.
- Si Hablar aún no está listo en tu Machine, se abre **Nueva tarea** y empieza a escuchar.
- Si has cerrado sesión, la app abre la pantalla de inicio de sesión.

Para ese gesto, sustituye al asistente que tenías, como Gemini. Para volver a usarlo, selecciónalo de nuevo en la misma lista.

Sin usar el gesto, mantén pulsado el icono de The Machine y toca **Hablar**.

## Graba notas de reuniones (Android)

En la app de Android, toca **+** en la parte superior y elige **Grabar reunión**. La pantalla te recuerda que debes avisar a las personas de la reunión de que vas a grabar. La grabación solo empieza cuando tocas **Iniciar grabación**.

Para abrir esta función sin entrar en la app, mantén pulsado el icono de The Machine y toca **Grabar reunión**, o añade el mosaico **Grabar reunión** a los ajustes rápidos o al widget de la pantalla de inicio.

La grabación continúa con la pantalla apagada o mientras usas otra app. La notificación muestra el tiempo y las opciones **Pausar**, **Reanudar** y **Detener**. Si recibes una llamada, se pausa y continúa cuando termina la llamada. Puedes grabar hasta 2 horas de audio.

Tu Machine lo convierte en notas de reunión y tareas de seguimiento, igual que una grabación del [reloj](wear-os.md#record-meeting-notes). Si coincide exactamente con una reunión del calendario, las notas llevan el nombre de esa reunión. Cuando tu Machine recibe cada fragmento de 30 segundos, lo elimina del móvil.

Al empezar una reunión presencial del calendario, si hay otra persona y no tiene enlace de vídeo, el móvil pregunta **¿Grabar <meeting>?**. Tócalo para abrir **Grabar reunión** con el nombre de esa reunión y, después, toca **Iniciar grabación**. Las notas se añaden a esa reunión. Desactiva **Ofrecer grabar reuniones presenciales** en la misma pantalla.

Si no tienes conexión, la grabación se queda en el móvil y se envía cuando vuelves a estar conectado. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**. **Descartar** elimina la grabación pendiente del móvil y de la lista. Si no se puede eliminar, se queda en la lista para que puedas volver a intentarlo.

Si cierras la app mientras grabas, se conserva y se envía lo que hayas grabado hasta ese momento.

## Reloj Wear OS

La app de Android incluye una app complementaria para Wear OS 4 y versiones posteriores, sin necesidad de iniciar sesión por separado. Incluye [Hablar en directo](talk-live.md#on-your-watch) desde la muñeca, una complicación, un mosaico y una lista de tus tareas (**Hablar**, **Marcar como hecho** y **Posponer**), además de grabación de notas de reuniones. Consulta [App de reloj para Wear OS](wear-os.md).

## Comparte con The Machine

En cualquier app, toca Compartir y elige The Machine. Se abre **Nueva tarea** con el texto, el enlace o los archivos que hayas compartido. Revísala, añade una fecha si quieres y guárdala. No se añade nada hasta que lo hagas.

En iPhone o iPad, puedes compartir varias cosas seguidas y abrir la app después. Aparecerán todas, en el orden en que las hayas compartido. Si algo no cabe en una tarea (5 archivos), se abrirá la próxima vez que abras la app.

También puedes compartir un archivo sin más, como una factura o una carta. Tu Machine lee el texto de un PDF y completa la tarea: qué es, cuál es el siguiente paso y cuándo vence. El archivo se envía directamente a tu Machine y se queda ahí.

El panel instalado como app en Android también permite compartir contenido: solo tienes que elegirlo en la hoja para compartir, igual que harías con cualquier otra app.

Los planes y la facturación no aparecen en la app. **Abrir cuenta** sigue disponible en **Ajustes** para que puedas eliminar tu cuenta.
