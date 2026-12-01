---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, desde la app de The Machine. Solo lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## Qué lee

Las notificaciones de tu móvil Android, desde la app de The Machine. Los códigos de un solo uso no se reciben, ni tampoco las notificaciones persistentes, como las de música. Tampoco se reciben las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí se reciben.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando el campo de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o hay algún problema con ella, se reciben. Las notificaciones que ya hayan llegado se quedan.

Las notificaciones de otras apps siempre se reciben, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden identificar a qué cuenta corresponde una notificación. Si usas la app OpenClaw, no se reciben las notificaciones de WhatsApp, Telegram, Signal ni Discord.

### Llamadas

La app de The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si la persona que llama lo ha ocultado, el nombre del contacto que muestra tu móvil, la hora, la duración y la app desde la que se ha llamado, si no es la del teléfono.

Las llamadas tienen su propia conexión, independiente de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, selecciona las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app explica qué datos se envían y adónde. Después, Android te pide permiso para acceder al registro de llamadas. Si el móvil solo envía llamadas, las notificaciones aparecerán como desactivadas y tu Machine no te pedirá que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas llamadas en segundo plano. Las llamadas aparecen en la cronología y se vinculan con las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Para dejar de enviarlas, desactiva el acceso al registro de llamadas de la app de The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarlo

1. Instala la app de The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, selecciona las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará que está conectada.

Las notificaciones se reciben en cuanto llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra «Esperando al móvil» hasta que este envíe algo por primera vez.

### O mediante la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, selecciona las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando te lo pida la app. Después, activa Reenviar eventos de notificación en los ajustes de la app para que las notificaciones se reciban en cuanto lleguen y no solo durante la comprobación que se hace cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, selecciona Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato, y también se eliminarán los que haya enviado y aún no se hayan leído. Lo que ya haya llegado se queda.

## El móvil no está conectado

Abre la app de The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has vinculado el móvil mediante la app OpenClaw, ábrela en el móvil. Para añadir un móvil nuevo, primero tienes que vincularlo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo con la app OpenClaw, como se explica en «Conectarlo».
- En tu propio ordenador: ejecuta `openclaw qr` en una terminal y escanea el código con la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, selecciona Android, pulsa **Detalles** y luego **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Desconectarlo en el móvil

Desactiva el acceso a las notificaciones de la app de The Machine en los ajustes de Android, o el de la app OpenClaw, o desvincula el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app de The Machine.
