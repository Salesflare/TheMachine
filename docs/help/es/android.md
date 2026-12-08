---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine. Solo lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. No recibe los códigos de un solo uso ni las notificaciones permanentes, como las de música. Tampoco recibe las notificaciones de correo y chat de las apps que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Sí recibe las llamadas, los recordatorios y los eventos de esas apps.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando la línea de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o esta tiene algún problema, se reciben. Las notificaciones que ya hayan llegado se quedan.

Las notificaciones de otras apps siempre se reciben, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar. Esto se debe a que sus conexiones solo leen una parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. Si usas la app OpenClaw, no se reciben las notificaciones de WhatsApp, Telegram, Signal ni Discord.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Recibe el número y el país, si la persona que llama lo ha ocultado, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas, si no es la del propio móvil.

Las llamadas tienen su propia conexión, independiente de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, selecciona las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te indica qué datos se envían y a dónde. Después, Android te pide permiso para acceder al registro de llamadas. Si un móvil solo envía llamadas, las notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan a las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta de tu móvil, en **Conexiones**, separadas de las notificaciones. Las llamadas de Android muestran el estado Conectada y el nombre del móvil mientras este envía sus llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como Conectada cuando el móvil vuelva a conectarse.

Para dejar de enviar llamadas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarlo

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, selecciona las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página mostrará Conectada.

Las notificaciones se reciben en cuanto llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra Esperando al teléfono hasta que este envía algo por primera vez.

Si tienes un reloj Wear OS vinculado al mismo móvil Android, instala también The Machine en el reloj para capturar voz, consultar tus tareas principales y tomar notas de reuniones. Consulta [App de Wear OS para el reloj](wear-os.md).

### O con la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, selecciona las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y luego **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Da permiso para acceder a las notificaciones cuando te lo pida la app. Luego, activa Forward Notification Events en los ajustes de la app para que las notificaciones se reciban en cuanto lleguen, y no solo durante la comprobación que se hace cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y luego ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminará lo que haya enviado y aún no se haya leído. Lo que ya haya llegado se queda. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app The Machine en el móvil. Si la página muestra **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has vinculado el móvil mediante la app OpenClaw, ábrela en ese móvil. Para vincular un móvil nuevo, primero tienes que configurarlo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en «Conectarlo».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y luego escanea el código en la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, luego Android, pulsa **Detalles** y, después, **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitar el acceso en el móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android, o el de la app OpenClaw, o desvincula el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
