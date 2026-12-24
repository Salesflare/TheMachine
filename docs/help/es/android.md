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

Las notificaciones de tu móvil Android, a través de la app The Machine. No incluye los códigos de un solo uso ni las notificaciones persistentes, como las de música. Tampoco incluye las notificaciones de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Sí recibe las llamadas, los recordatorios y los eventos de esas apps.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen las notificaciones de la cuenta conectada cuando la línea de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o tiene algún problema, sí se reciben. Las notificaciones que ya hayan llegado se quedan.

Los mensajes de tu chat con el bot de Telegram de tu Machine son avisos propios. Se conservan, pero nunca se leen como tareas ni se muestran como origen de una tarea.

Las notificaciones de otras apps siempre se reciben, incluidas las de WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde una notificación. Si usas la app OpenClaw, no se reciben las notificaciones de WhatsApp, Telegram, Signal ni Discord.

Las personas que te escriben por Messenger, Instagram o SMS también cuentan en tu Graph, aunque solo aparezcan en el móvil. Si un nombre completo corresponde a una persona que conoces, se vincula a esa persona. Si no, el chat queda independiente y puedes combinarlo. Si dos personas que conoces tienen ese nombre, no se vincula a ninguna. Un nombre, un alias o un SMS de alguien nuevo no se vincula a nadie.

Tus propias respuestas en esas apps no aparecen en una notificación, así que tu Machine nunca dice que no hayas contestado allí.

Las notificaciones de mensajes nuevos de LinkedIn, X, Teams e Intercom pueden pedirle a tu Machine que compruebe antes la app conectada. Si puede asociar una vista previa con un chat de LinkedIn, X o Teams, la muestra en [Bandeja de entrada](inbox.md) hasta que llegue el mensaje completo.

### Llamadas

La app The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas. Incluye el número y su país, si la persona que llama lo ocultó, el nombre del contacto que muestra tu móvil, la hora, la duración y la app de llamadas, si no es la propia del móvil.

Las llamadas tienen una conexión independiente de las notificaciones. En la app, abre **Conexiones**, luego **Otras**, elige las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app explica qué se envía y, después, Android pide permiso para acceder al registro de llamadas. Si un móvil solo envía sus llamadas, las notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se importan las llamadas de los últimos 30 días y, después, las nuevas llamadas en segundo plano. Aparecen en la cronología y se vinculan a las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la ficha del móvil en **Conexiones**, separadas de sus notificaciones. Las llamadas de Android muestran el estado «Conectado» y el nombre del móvil mientras este envíe sus llamadas. **Abrir su tarjeta** abre esa ficha. Si desactivas el acceso al registro de llamadas, dejará de aparecer como conectado cuando el móvil vuelva a conectarse.

Para dejar de compartirlas, desactiva el acceso al registro de llamadas de la app The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya hayan llegado se quedan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando le das permiso, tus llamadas.

## Conectarla

1. Instala la app The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a notificaciones de Android y vuelve a la app. La página mostrará «Conectado».

Las notificaciones se reciben a medida que llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La ficha lleva el nombre del modelo del móvil y muestra «Esperando al teléfono» hasta que el móvil envíe algo por primera vez.

Si tienes un reloj Wear OS vinculado al mismo móvil Android, instala The Machine también en el reloj para capturar voz, consultar tus tareas y tomar notas de reuniones. Consulta [App de reloj para Wear OS](wear-os.md).

### O a través de la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones**, luego **Otras**, elige las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y, después, **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando te lo pida la app. Después, activa «Forward Notification Events» en los ajustes de la app para recibir las notificaciones a medida que llegan, y no solo durante la comprobación cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel: abre **Conexiones**, luego Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminarán los datos que haya enviado y aún no se hayan leído. Lo que ya haya llegado se queda. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro** desde la app The Machine del móvil. Mientras la página muestre **Esperando al teléfono**, pulsa **Reintentar** para configurarlo de nuevo.

## El móvil no está conectado

Abre la app The Machine en el móvil. La ficha mostrará **Esperando al teléfono** hasta que se conecte, normalmente en unos minutos. Si indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has vinculado el móvil mediante la app OpenClaw, ábrela en el móvil. Para vincular un móvil nuevo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en «Conectarla».
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Desconectarla

- En el panel: abre **Conexiones**, luego Android, **Detalles** y pulsa **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app The Machine en los ajustes de Android. Si la has conectado mediante la app OpenClaw, desactívalo para esa app o desvincula el móvil desde allí. Para las llamadas, desactiva el acceso al registro de llamadas de la app The Machine.
