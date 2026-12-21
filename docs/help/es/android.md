---
title: Notificaciones de Android
area: connections
summary: Notificaciones y llamadas de tu móvil Android a través de la app The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## Qué lee

Las notificaciones de tu móvil Android a través de la app The Machine. No recibe códigos de un solo uso ni notificaciones continuas, como las de música. Tampoco recibe notificaciones de correo nuevo y de chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí se reciben.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando la dirección o el espacio de trabajo que aparece en la notificación coincide exactamente con esa cuenta. Si no hay conexión o tiene algún problema, las notificaciones se reciben. Las que ya se hayan recibido se quedan.

Los mensajes del chat con el bot de Telegram de tu Machine son avisos propios. Se conservan, pero nunca se leen para crear tareas ni se muestran como origen de una tarea.

Las notificaciones de otras apps siempre se reciben, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, ya que sus conexiones solo leen parte de lo que notifican o no pueden identificar a qué cuenta corresponde una notificación. Si usas la app OpenClaw, no se reciben las notificaciones de WhatsApp, Telegram, Signal ni Discord.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden hacer que tu Machine compruebe antes la app conectada. Si puede asociar una vista previa a un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si la persona que llama lo ha ocultado, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas si no es la del móvil.

Las llamadas son una conexión aparte de las notificaciones. En la app, abre **Conexiones** y después **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te explica dónde va cada dato y, después, Android te pide permiso para acceder al registro de llamadas. En un móvil que solo envía llamadas, las notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se importan las llamadas de los últimos 30 días y, después, las nuevas se reciben en segundo plano. Las llamadas aparecen en la cronología y se vinculan a las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la ficha de tu móvil en **Conexiones**, separadas de sus notificaciones. La conexión de llamadas de Android aparece como Conectada e incluye el nombre del móvil mientras este envíe sus llamadas. **Abrir su tarjeta** abre esa ficha. Si desactivas el acceso al registro de llamadas, dejará de aparecer como Conectada cuando el móvil vuelva a conectarse.

Para dejar de enviarlas, desactiva el acceso al registro de llamadas para la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya se hayan recibido se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarla

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones** y después **Otras**. Elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará que está Conectada.

Las notificaciones se reciben a medida que llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil e indica **Esperando al teléfono** hasta que este envíe algo por primera vez.

Si tienes un reloj Wear OS emparejado con el mismo móvil Android, instala The Machine también en el reloj para capturar voz, consultar tus tareas y tomar notas de reuniones. Consulta [App de The Machine para Wear OS](wear-os.md).

### O a través de la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones** y después **Otras**. Elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Cuando la app te lo pida, permite el acceso a las notificaciones. Después, activa Forward Notification Events en los ajustes de la app para que las notificaciones se reciban a medida que llegan, y no solo en la comprobación que se hace cada 10 minutos.

En tu propio ordenador, empareja el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel, abre **Conexiones**, entra en Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminará lo que haya enviado y aún no se haya leído. Lo que ya haya recibido tu Machine se queda. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, en la app The Machine del móvil. Si la página indica **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si el móvil está emparejado mediante la app OpenClaw, ábrela en el móvil. Primero hay que emparejar los móviles nuevos:

- En una Machine alojada, pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se indica en «Conectarla».
- En tu propio ordenador, ejecuta `openclaw qr` en una terminal y escanea el código en la app OpenClaw.

## Desconectarla

- En el panel, abre **Conexiones**, entra en Android y pulsa **Detalles** y, después, **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android, o el de la app OpenClaw, o desempareja el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
