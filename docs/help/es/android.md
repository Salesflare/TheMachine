---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 0f4453c2579c9e1d
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. Los códigos de un solo uso quedan fuera, igual que las notificaciones persistentes, como las de música. También quedan fuera las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí llegan.

Si una app tiene varias cuentas, como Gmail o Slack, solo quedan fuera las notificaciones de la cuenta conectada cuando la línea de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o tiene algún problema, las notificaciones sí llegan. Las que ya hayan llegado se quedan.

Las notificaciones de otras apps siempre llegan, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. A través de la app OpenClaw, las notificaciones de WhatsApp, Telegram, Signal y Discord quedan fuera.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que revise antes la app conectada. Si puede relacionar una vista previa con un chat de LinkedIn, X o Teams, la muestra en [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si la persona que llama lo ha ocultado, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas, si no es la del propio móvil.

Las llamadas tienen su propia conexión, independiente de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te explica qué se comparte y, después, Android te pide acceso al registro de llamadas. Si un móvil solo envía sus llamadas, sus notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero llegan las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan a las personas por su número. Solo llegan a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta de tu móvil en **Conexiones**, por separado de sus notificaciones. Las llamadas de Android indican Conectado, junto con el nombre del móvil, mientras este envíe llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de indicar Conectado la próxima vez que el móvil se conecte.

Para dejar de compartirlas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarlo

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará entonces Conectado.

Las notificaciones empezarán a llegar en cuanto aparezcan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil e indica **Esperando al teléfono** hasta que el móvil envíe algo por primera vez.

Si tienes un reloj Wear OS vinculado al mismo móvil Android, instala también The Machine en el reloj para grabar voz, consultar tus tareas y tomar notas de reuniones. Consulta [App de The Machine para Wear OS](wear-os.md).

### O a través de la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Cuando la app te lo pida, permite el acceso a las notificaciones. Después, activa **Reenviar eventos de notificación** en los ajustes de la app para que las notificaciones lleguen en cuanto aparezcan y no solo cuando se comprueben cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, selecciona Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminarán los que haya enviado y aún no se hayan leído. Lo que ya haya llegado se queda. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app The Machine del móvil. Mientras la página indique **Esperando al teléfono**, **Reintentar** lo configura de nuevo desde cero.

## El móvil no está conectado

Abre la app The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si el móvil está vinculado a través de la app OpenClaw, ábrela en el móvil. Para vincular un móvil nuevo, primero tienes que emparejarlo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en «Conectarlo».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, selecciona Android, pulsa **Detalles** y luego **Desconectar**. Todos los móviles dejarán de enviar datos.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitar el acceso en el móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android, desactívalo para la app OpenClaw o desempareja el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
