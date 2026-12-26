---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. Los códigos de un solo uso no se reciben, ni tampoco las notificaciones continuas, como las de música. Lo mismo ocurre con las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí se reciben.

Si una app tiene varias cuentas, como Gmail o Slack, solo se omiten las notificaciones de la cuenta conectada cuando la línea de la cuenta en la notificación coincide exactamente con su dirección o espacio de trabajo. Si no hay conexión o tiene algún problema, se reciben. Las notificaciones que ya se hayan recibido se conservan.

Los mensajes de tu chat con el bot propio de Telegram de tu Machine son avisos propios. Se conservan, pero nunca se leen como tareas ni se muestran como origen de una tarea.

Las notificaciones de otras apps siempre se reciben, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. Con la app OpenClaw, no se reciben las notificaciones de WhatsApp, Telegram, Signal ni Discord.

Las personas que te escriben por Messenger, Instagram o SMS también cuentan en tu Graph, aunque solo lo veas en el móvil. Si un nombre completo corresponde a una persona que conoces, se vincula a ella. Si no, el chat queda independiente y puedes fusionarlo. Si dos personas que conoces tienen ese nombre, no se vincula a ninguna. Un nombre, un alias o un SMS de alguien nuevo no se vincula a nadie.

Tus propias respuestas en esas apps no aparecen en una notificación, así que tu Machine nunca dice que no respondiste allí.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que compruebe antes la app conectada. Si puede asociar una vista previa a un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si quien llama lo ha ocultado, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas, si no es la del propio móvil.

Las llamadas tienen una conexión propia, independiente de las notificaciones: en la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app explica qué se envía a cada sitio y, después, Android pide permiso para acceder al registro de llamadas. Si un móvil solo envía llamadas, las notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan a las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta de tu móvil en **Conexiones**, separadas de sus notificaciones. Mientras ese móvil envíe llamadas, las llamadas de Android mostrarán el estado «Conectado» y el nombre del móvil. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como conectado cuando el móvil vuelva a conectarse.

Para dejar de recibir llamadas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya se hayan recibido se conservan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectarla

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página mostrará el estado «Conectado».

Las notificaciones se reciben en cuanto llegan. Si el móvil está sin conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra **Esperando al teléfono** hasta que el móvil envía algo por primera vez.

Si tienes un reloj Wear OS vinculado al mismo móvil Android, instala también The Machine en el reloj para capturar voz, consultar tus tareas y tomar notas de reuniones. Consulta [App de reloj para Wear OS](wear-os.md).

### O con la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y después **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando la app te lo pida. Después, activa Forward Notification Events en los ajustes de la app para que las notificaciones se reciban en cuanto lleguen, no solo durante la comprobación que se hace cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y luego ejecuta `assistant connect android`.

## Quitar un móvil

En el panel, abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminarán los que haya enviado y aún no se hayan leído. Los datos que ya haya recibido tu Machine se conservan. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app The Machine del móvil. Mientras la página muestre **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El teléfono no se conecta

Abre la app The Machine en el móvil. La tarjeta mostrará **Esperando al teléfono** hasta que se conecte, normalmente en unos minutos. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has vinculado el móvil mediante la app OpenClaw, ábrela en ese móvil. Para vincular un móvil nuevo, primero tienes que emparejarlo:

- En una Machine alojada, pulsa **Mostrar un código de configuración** y escanéalo con la app OpenClaw, como se explica en «Conectarla».
- En tu propio ordenador, ejecuta `openclaw qr` en un terminal y escanea el código con la app OpenClaw.

## Desconectarla

- En el panel, abre **Conexiones**, luego Android, pulsa **Detalles** y después **Desconectar**. Todos los móviles dejarán de enviar datos.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android. Si la has conectado mediante la app OpenClaw, desactiva el acceso para esa app o desvincula el móvil desde allí. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
