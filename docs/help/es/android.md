---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. No recibe códigos de un solo uso ni notificaciones persistentes, como las de música. Tampoco recibe notificaciones de correo y chat de apps que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras funcione esa conexión. Sí recibe llamadas, recordatorios y eventos de esas apps.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando la línea de la cuenta en la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o tiene algún problema, sí se reciben. Las notificaciones que ya hayan llegado se quedan.

Los mensajes de tu chat con el bot de Telegram propio de tu Machine son avisos propios. Se conservan, pero nunca se leen para crear tareas ni se muestran como el origen de una tarea.

Las notificaciones de otras apps siempre llegan, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, ya que sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta pertenece una notificación. Si usas la app OpenClaw, no llegan las de WhatsApp, Telegram, Signal ni Discord.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que revise antes la app conectada. Si puede relacionar una vista previa con un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si la persona que llama lo ocultó, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas si no es la del teléfono.

Las llamadas tienen su propia conexión, independiente de las notificaciones: en la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app explica qué se comparte y, después, Android te pide permiso para acceder al registro de llamadas. Si un móvil solo envía sus llamadas, sus notificaciones aparecen desactivadas y tu Machine no te pide que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan con las personas por su número. Solo llegan a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta del móvil en **Conexiones**, separadas de sus notificaciones. Mientras ese móvil envíe llamadas, las llamadas de Android muestran el estado «Conectado» y el nombre del móvil. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de mostrar «Conectado» la próxima vez que el móvil se conecte.

Para dejar de enviarlas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando des permiso, tus llamadas.

## Conectarlo

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige Notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará «Conectado».

Las notificaciones llegarán a medida que se reciban. Si el móvil está sin conexión, la app las guarda y las envía más tarde. La tarjeta lleva el modelo del móvil como nombre y muestra «Esperando al teléfono» hasta que el móvil envíe algo por primera vez.

Si tienes un reloj Wear OS emparejado con el mismo móvil Android, instala también The Machine en el reloj para capturar voz, consultar tus tareas y tomar notas de reuniones. Consulta [App de Wear OS para relojes](wear-os.md).

### O mediante la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en el móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige Notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando te lo pida la app. Después, activa «Forward Notification Events» en sus ajustes para que las notificaciones lleguen a medida que se reciben, no solo durante la comprobación cada 10 minutos.

En tu propio ordenador, empareja el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato, incluidos los que ya haya enviado y aún no se hayan leído. Los que ya hayan llegado se quedan. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro** dentro de la app The Machine del móvil. Mientras la página muestre **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app The Machine en el móvil. La tarjeta mostrará **Esperando al teléfono** hasta que se conecte, normalmente en unos minutos. Si indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si emparejaste el móvil mediante la app OpenClaw, ábrela en ese móvil. Para emparejar un móvil nuevo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo con la app OpenClaw, como se explica en «Conectarlo».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código con la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, luego Android y **Detalles**. Después, pulsa **Desconectar**. Todos los móviles dejarán de enviar datos.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android, desactívalo para la app OpenClaw o desempareja el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
