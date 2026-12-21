---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app de The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 760428889144c288
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app de The Machine. No recibe códigos de un solo uso ni notificaciones persistentes, como las de música. Tampoco recibe notificaciones de correo o chat de una app que tu Machine ya lea a través de su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Sí recibe las llamadas, los recordatorios y los eventos de esas apps.

Si una app tiene varias cuentas, como Gmail o Slack, solo deja fuera las notificaciones de la cuenta conectada cuando la línea de la cuenta en la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay una conexión o esta tiene algún problema, las recibe. Las notificaciones que ya hayan llegado se quedan.

Las notificaciones de otras apps siempre llegan, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. A través de la app OpenClaw, no llegan las notificaciones de WhatsApp, Telegram, Signal ni Discord.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que revise antes la app conectada. Si puede relacionar una vista previa con un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app de The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y el país, si quien llama lo ha ocultado, el nombre del contacto que muestra el móvil, la hora, la duración y la app de llamadas, si no es la del propio móvil.

Las llamadas tienen su propia conexión, independiente de las notificaciones: en la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te explica qué datos se envían y Android te pide permiso para acceder al registro de llamadas. Si un móvil solo envía sus llamadas, sus notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se envían las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan a las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta del móvil, en **Conexiones**, y se cuentan por separado de sus notificaciones. Las llamadas de Android aparecen como Conectado, junto con el nombre del móvil, mientras este envía sus llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como Conectado cuando el móvil vuelva a conectarse.

Para dejar de enviarlas, desactiva el acceso al registro de llamadas de la app de The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarlo

1. Instala la app de The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará que está conectada.

Las notificaciones llegarán en cuanto se reciban. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra **Esperando al teléfono** hasta que este envíe datos por primera vez.

Si tienes un reloj Wear OS emparejado con el mismo móvil Android, instala también The Machine en el reloj para capturar notas de voz, tus tareas y notas de reuniones. Consulta [App de The Machine para Wear OS](wear-os.md).

### O a través de la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando te lo pida la app. Después, activa Reenviar eventos de notificación en los ajustes de la app para recibir las notificaciones en cuanto lleguen, en lugar de solo cuando se revisen cada 10 minutos.

En tu propio ordenador, empareja el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos enseguida y también se eliminará lo que haya enviado y aún no se haya leído. Lo que ya haya llegado se queda. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app de The Machine en el móvil. Si la página muestra **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app de The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has emparejado el móvil a través de la app OpenClaw, ábrela en el móvil. Para emparejar un móvil nuevo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en Conectarlo.
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, luego Android y pulsa **Detalles** y **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitar el acceso en el móvil

Desactiva el acceso a las notificaciones de la app de The Machine en los ajustes de Android, o el de la app OpenClaw, o desempareja el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app de The Machine.
