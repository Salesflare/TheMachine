---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app The Machine. Solo lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app The Machine. Los códigos de un solo uso quedan fuera, igual que las notificaciones continuas, como las de música. También quedan fuera las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí llegan.

Si una app tiene varias cuentas, como Gmail o Slack, solo quedan fuera las notificaciones de la cuenta conectada, siempre que el campo de cuenta de la notificación coincida exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o tiene algún problema, las notificaciones llegan. Las que ya hayan llegado se quedan.

Los mensajes de tu chat con el bot propio de Telegram de tu Machine son avisos suyos. Se conservan, pero nunca se leen para crear tareas ni se muestran como origen de una tarea.

Las notificaciones de otras apps siempre llegan, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden identificar a qué cuenta pertenece una notificación. Si usas la app OpenClaw, las notificaciones de WhatsApp, Telegram, Signal y Discord quedan fuera.

Las personas que te escriben por Messenger, Instagram o mensaje de texto también cuentan en tu Graph, aunque solo aparezcan en el móvil. Si un nombre completo corresponde a una sola persona que conoces, se vincula con ella. Si no, el chat queda independiente y puedes combinarlo. Si dos personas que conoces tienen ese nombre, no se vincula con ninguna. Un nombre, un alias o un mensaje de alguien nuevo no se vinculan con nadie.

Tus propias respuestas en esas apps no aparecen en una notificación, así que tu Machine nunca dice que no respondiste ahí.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que compruebe antes la app conectada. Si puede asociar una vista previa con un chat de LinkedIn, X o Teams, la muestra en la [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si quien llama lo ocultó, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas si no es la del móvil.

Las llamadas tienen una conexión propia, independiente de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te explica qué se comparte y, después, Android te pide permiso para acceder al registro de llamadas. Si un móvil solo envía llamadas, sus notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero llegan las llamadas de los últimos 30 días y, después, las nuevas en segundo plano. Las llamadas aparecen en la cronología y se vinculan con las personas por su número. Solo llegan a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta de tu móvil en **Conexiones**, contabilizadas por separado de sus notificaciones. Android Calls aparece como Conectada, con el nombre del móvil, mientras ese móvil envía sus llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como Conectada cuando el móvil vuelva a conectarse.

Para dejar de compartirlas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se conservan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando le das permiso, tus llamadas.

## Conectarlo

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a notificaciones de Android y vuelve a la app. La página indicará que está Conectada.

Las notificaciones llegarán en cuanto aparezcan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el modelo del móvil como nombre y muestra **Esperando al teléfono** hasta que el móvil envía datos por primera vez.

Si tienes un reloj Wear OS emparejado con el mismo móvil Android, instala The Machine también en el reloj para capturar voz, consultar tus tareas y tomar notas de reuniones. Consulta la [App de Wear OS para el reloj](wear-os.md).

### O mediante la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando la app te lo pida. Después, activa Forward Notification Events en los ajustes de la app para que las notificaciones lleguen en cuanto aparezcan, y no solo durante la comprobación que se hace cada 10 minutos.

En tu propio ordenador, empareja el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, selecciona Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos enseguida y también se eliminarán los datos que haya enviado y que aún no se hayan leído. Lo que ya haya llegado se conserva. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro** dentro de la app The Machine del móvil. Si la página muestra **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app The Machine en el móvil. La tarjeta muestra **Esperando al teléfono** hasta que se conecte, normalmente en unos minutos. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si emparejaste el móvil con la app OpenClaw, ábrela en el móvil. Primero hay que emparejar los móviles nuevos:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en Conectarlo.
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Desconectarlo

- En el panel: abre **Conexiones**, selecciona Android, pulsa **Detalles** y luego **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitar el acceso en el móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android, o el de la app OpenClaw, o desempareja el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
