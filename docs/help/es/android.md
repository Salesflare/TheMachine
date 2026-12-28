---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app de The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app de The Machine. No aparecen los códigos de un solo uso ni las notificaciones continuas, como las de música. Tampoco aparecen las notificaciones de correo y chat nuevos de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí aparecen.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando el campo de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o tiene algún problema, las notificaciones aparecen. Las que ya han aparecido se quedan.

Los mensajes de tu chat con el bot de Telegram propio de tu Machine son avisos propios. Se conservan, pero nunca se leen para crear tareas ni se muestran como origen de una tarea.

Las notificaciones de otras apps siempre aparecen, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen una parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. Si usas la app OpenClaw, las notificaciones de WhatsApp, Telegram, Signal y Discord no aparecen.

Se reciben todos los mensajes seguidos de un mismo chat, hasta las últimas 30 líneas, incluso si la notificación solo muestra el más reciente.

Las personas que te escriben por Messenger, Instagram o SMS también cuentan en tu Graph, aunque solo aparezcan en el móvil. Si el nombre completo coincide con una sola persona que conoces, se vincula con ella. Si no, el chat queda independiente y puedes combinarlo. Si dos personas que conoces tienen ese nombre, no se vincula con ninguna. Un nombre de pila, un alias o un SMS de alguien nuevo no se vincula con nadie.

Tus propias respuestas en esas apps no aparecen en una notificación, así que tu Machine nunca dice que no hayas respondido allí.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden hacer que tu Machine revise antes la app conectada. Si puede relacionar una vista previa con un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app de The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si la persona que llama lo ha ocultado, el nombre del contacto que muestra el móvil, la hora, la duración y la app de llamadas si no es la propia del móvil.

Las llamadas tienen una conexión propia, separada de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, elige Llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app explica qué datos se envían y, después, Android pide permiso para acceder al registro de llamadas. En un móvil que solo envía llamadas, las notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan con las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Cada llamada aparece una sola vez, también si reinstalas la app, cambias de móvil o conectas un segundo móvil. Si una llamada aparecía más de una vez, se unifica automáticamente.

Las llamadas aparecen en la tarjeta del móvil, en **Conexiones**, y se cuentan por separado de sus notificaciones. Llamadas de Android aparece como Conectada, con el nombre del móvil, mientras este envía sus llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como Conectada cuando el móvil vuelva a conectarse.

Para dejar de recibir llamadas, desactiva el acceso al registro de llamadas para la app de The Machine en los ajustes de Android, o quita el móvil. Las llamadas que ya han llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conéctalo

1. Instala la app de The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige **Notificaciones de Android** y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página indicará que está Conectada.

Las notificaciones se reciben a medida que llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra **Esperando al teléfono** hasta que este envía algo por primera vez.

Si tienes un reloj Wear OS emparejado con el mismo móvil Android, instala The Machine también en el reloj para usar la captura de voz, tus tareas y las notas de reuniones. Consulta [App de reloj para Wear OS](wear-os.md).

### O con la app OpenClaw

Esto solo funciona en una Machine que todavía usa OpenClaw. En cualquier otro caso, usa la app de The Machine.

En una Machine alojada:

1. Instala OpenClaw desde Google Play en el móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige **Notificaciones de Android**, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Cuando la app lo pida, permite el acceso a las notificaciones. Después, activa **Reenviar eventos de notificación** en los ajustes de la app para que las notificaciones lleguen a medida que aparecen, no solo en la comprobación que se hace cada 10 minutos.

En tu propio ordenador, empareja el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato, y también se eliminará lo que haya enviado y aún no se haya leído. Lo que ya haya llegado se conserva. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app de The Machine del móvil. Mientras la página muestre **Esperando al teléfono**, pulsa **Reintentar** para configurarlo desde cero.

## El móvil no se conecta

Abre la app de The Machine en el móvil. La tarjeta mostrará **Esperando al teléfono** hasta que se conecte, normalmente en unos minutos. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si el móvil está emparejado mediante la app OpenClaw, ábrela en ese móvil. Para emparejar un móvil nuevo, primero sigue estos pasos:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en «Conéctalo».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, luego Android, pulsa **Detalles** y, después, **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitar el acceso en el móvil

Desactiva el acceso a las notificaciones de la app de The Machine en los ajustes de Android. Si la conectaste mediante la app OpenClaw, desactívalo para esa app o desempareja el móvil desde allí. Para las llamadas, desactiva el acceso al registro de llamadas de la app de The Machine.
