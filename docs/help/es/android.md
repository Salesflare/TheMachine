---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine. Solo lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. Los códigos de un solo uso no llegan, ni tampoco las notificaciones continuas, como las de música. Lo mismo ocurre con las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí llegan.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando la línea de la cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o esta tiene algún problema, las notificaciones llegan. Las que ya hayan llegado se quedan.

Las notificaciones de otras apps siempre llegan, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde cada notificación. A través de la app OpenClaw, las notificaciones de WhatsApp, Telegram, Signal y Discord no llegan.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas, junto con el número y su país, si la persona que llama ha ocultado su número, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas si no es la del propio móvil. Después de permitir el acceso a las notificaciones, te lo pregunta una vez y Android te pide permiso para acceder al registro de llamadas.

Primero se importan las llamadas de los últimos 30 días y, después, las nuevas llamadas en segundo plano. Las llamadas aparecen en la cronología y se vinculan a las personas por su número. Solo llegan a tu Machine, nunca a la Network.

Para dejar de recibirlas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarla

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, toca **Otras**, selecciona las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app.

Las notificaciones llegarán a medida que se reciban. Si el móvil no tiene conexión, la app las guarda y las envía más tarde.

### O a través de la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel de control, abre **Conexiones**, toca **Otras**, selecciona las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel de control y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando la app te lo pida. Después, activa **Reenviar eventos de notificación** en los ajustes de la app para que las notificaciones lleguen a medida que se reciban y no solo en la comprobación cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel de control: abre **Conexiones**, ve a Android y pulsa **Quitar** junto al móvil. Dejará de enviar notificaciones de inmediato y también se eliminarán las que haya enviado y aún no se hayan leído. Las que ya haya recibido tu Machine se quedan.

## El móvil no está conectado

Abre la app The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has vinculado el móvil a través de la app OpenClaw, ábrela en el móvil. Primero tendrás que vincular los móviles nuevos:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en «Conectarla».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Desconectarla

- En el panel de control: abre **Conexiones**, ve a Android, toca **Detalles** y, después, **Desconectar**. Todos los móviles dejarán de enviar notificaciones.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android, o el de la app OpenClaw, o desvincula el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
