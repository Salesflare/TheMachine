---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. Los códigos de un solo uso no se incluyen, ni tampoco las notificaciones persistentes, como las de música. Tampoco se incluyen las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí se reciben.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando el campo de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o esta tiene algún problema, se reciben. Las notificaciones que ya llegaron se mantienen.

Los mensajes de tu chat con el bot propio de Telegram de tu Machine son avisos suyos. Se conservan, pero nunca se leen para crear tareas ni se muestran como origen de una tarea.

Las notificaciones de otras apps siempre se reciben, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. Si usas la app OpenClaw, no se reciben las notificaciones de WhatsApp, Telegram, Signal y Discord.

Las personas que te escriben por Messenger, Instagram o mensaje de texto también aparecen en tu Graph, aunque solo las muestre el móvil. Si el nombre completo coincide con el de una persona que conoces, se vincula a esa persona. Si no, el chat queda independiente y puedes combinarlo. Si conoces a dos personas con ese nombre, no se vincula a ninguna. Un nombre, un alias o un mensaje de alguien nuevo no se vinculan a nadie.

Tus propias respuestas en esas apps no aparecen en una notificación, así que tu Machine nunca dice que no respondiste allí.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que consulte antes la app conectada. Si puede asociar una vista previa con un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y el país, si la persona que llama ocultó su número, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas, si no es la del móvil.

Las llamadas tienen una conexión propia, independiente de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te explica qué información se envía y, después, Android te pide permiso para acceder al registro de llamadas. Si un móvil solo envía sus llamadas, sus notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan con las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta del móvil en **Conexiones**, por separado de sus notificaciones. Las llamadas de Android muestran el estado «Conectado» y el nombre del móvil mientras este envía sus llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como conectado cuando el móvil vuelva a conectarse.

Para dejar de enviar llamadas, desactiva el acceso al registro de llamadas para la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya llegaron se mantienen.

## Qué puede hacer

Lee las notificaciones y, cuando des permiso, también tus llamadas. Nunca abre ni descarta una notificación.

### Chats de Messenger e Instagram

Estamos probando esta función y todavía no está disponible para todo el mundo. Si ya la tienes, abre **Conexiones** y luego Android en la app del móvil. Pulsa **Activar** junto a los chats de Messenger e Instagram. Antes, la app te explica qué información se envía.

- Qué se recibe: los mensajes que aparecen en una notificación de Messenger o Instagram, quién los escribió y cuándo, incluidas tus propias respuestas. Los mensajes anteriores, las fotos y los archivos no se incluyen.
- Respuestas: una respuesta que apruebes se envía desde tu propia cuenta a través de la notificación del chat en tu móvil. Solo se envía texto.
- Si no puede enviarla: si la notificación ya no está porque leíste el chat o la quitaste, no se puede enviar la respuesta desde aquí. Tu Machine te dirá que no se envió nada y te ofrecerá abrir Messenger o Instagram. Lo mismo ocurre si el móvil está apagado o fuera de cobertura. Una Machine alojada por ti, sin nuestro servicio de retransmisión, no puede activar tu móvil. Mantén la app abierta en el móvil cuando envíes el mensaje; de lo contrario, no se enviará y la tarea te lo indicará.

Pulsa **Desactivar** en el mismo lugar para dejar de usar esta función. Los mensajes que ya llegaron se mantienen. Solo se desactiva en este móvil; en la tarjeta se indica si otro móvil sigue enviando sus chats.

## Conectarla

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará que está conectada.

Las notificaciones se reciben a medida que llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra **Esperando al teléfono** hasta que el móvil envía algo por primera vez.

Si tienes un reloj Wear OS emparejado con el mismo móvil Android, instala también The Machine en el reloj para grabar notas de voz y consultar tus tareas y notas de reuniones. Consulta la [App de reloj para Wear OS](wear-os.md).

### O con la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y luego **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Cuando la app te lo pida, permite el acceso a las notificaciones. Después, activa «Forward Notification Events» en los ajustes de la app para recibir las notificaciones a medida que llegan, en lugar de solo durante la comprobación que se hace cada 10 minutos.

En tu propio ordenador, empareja el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminará lo que haya enviado y aún no se haya leído. Lo que ya se recibió se mantiene. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app The Machine del móvil. Mientras la página muestre **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app The Machine en el móvil. La tarjeta mostrará **Esperando al teléfono** hasta que se conecte, normalmente en unos minutos. Si indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si emparejaste el móvil mediante la app OpenClaw, ábrela en ese móvil. Para emparejar un móvil nuevo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo con la app OpenClaw, como se explica en «Conectarla».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código con la app OpenClaw.

## Desconectarla

- En el panel: abre **Conexiones**, luego Android, **Detalles** y **Desconectar**. Todos los móviles dejarán de enviar datos.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android. Si la conectaste mediante la app OpenClaw, desactiva el acceso para esa app o desempareja el móvil desde allí. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
