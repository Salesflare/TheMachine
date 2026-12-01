---
title: Notificaciones de Android
area: connections
summary: Las notificaciones y llamadas de tu móvil Android, a través de la app de The Machine. Solo las lee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app de The Machine. No se incluyen los códigos de un solo uso ni las notificaciones persistentes, como las de música. Tampoco se reciben los avisos de correo y chat de una app que tu Machine ya lee mediante su propia conexión, como Gmail, Slack o Signal, mientras esa conexión funcione. Las llamadas, los recordatorios y los eventos de esas apps sí se reciben.

Si una app tiene varias cuentas, como Gmail o Slack, solo se excluyen los avisos de la cuenta conectada cuando la línea de cuenta de la notificación coincide exactamente con la dirección o el espacio de trabajo de esa cuenta. Si no hay conexión o esta tiene algún problema, sí se reciben. Los avisos que ya se habían recibido se conservan.

Las notificaciones de otras apps siempre se reciben, incluidas WhatsApp, Teams, LinkedIn, X, Salesflare y Google Calendar, porque sus conexiones solo leen parte de lo que notifican o no pueden saber a qué cuenta corresponde cada aviso. Con la app OpenClaw, no se reciben los avisos de WhatsApp, Telegram, Signal y Discord.

### Llamadas

La app de The Machine también puede recibir tus llamadas: entrantes, salientes, perdidas y rechazadas, junto con el número y su país, si la persona que llama ha ocultado su número, el nombre del contacto que muestra el móvil, la hora, la duración y la app desde la que se ha llamado, si no es la del propio móvil.

Las llamadas tienen una conexión independiente de las notificaciones: en la app, abre **Conexiones**, luego **Otras**, selecciona las llamadas de Android y pulsa **Permitir acceso al registro de llamadas**. La app te explica qué datos se envían y Android te pide permiso para acceder al registro de llamadas. Si un móvil solo envía sus llamadas, sus notificaciones aparecen como desactivadas y tu Machine no te pide que las actives.

Primero se reciben las llamadas de los últimos 30 días y, después, las nuevas llamadas en segundo plano. Las llamadas aparecen en la cronología y se vinculan con las personas por su número. Solo se envían a tu Machine, nunca a la Network.

Las llamadas aparecen en la tarjeta del móvil en **Conexiones**, separadas de sus notificaciones. La opción de llamadas de Android muestra el estado «Conectado» y el nombre del móvil mientras este envía sus llamadas. **Abrir su tarjeta** abre esa tarjeta. Si desactivas el acceso al registro de llamadas, dejará de aparecer como conectado cuando el móvil vuelva a conectarse.

Para detenerlo, desactiva el acceso al registro de llamadas de la app de The Machine en los ajustes de Android o quita el móvil. Las llamadas que ya se hayan recibido se conservan.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones y, cuando das permiso, tus llamadas.

## Conectar

1. Instala la app de The Machine desde Google Play e inicia sesión.
2. En la app, abre **Conexiones**, luego **Otras**, selecciona las notificaciones de Android y pulsa **Permitir acceso a las notificaciones**.
3. Activa The Machine en la pantalla de acceso a las notificaciones de Android y vuelve a la app. La página mostrará «Conectado».

Las notificaciones se reciben a medida que llegan. Si el móvil no tiene conexión, la app las guarda y las envía más tarde. La tarjeta lleva el nombre del modelo del móvil y muestra **Esperando al teléfono** hasta que el móvil envía datos por primera vez.

### O con la app OpenClaw

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel de control, abre **Conexiones**, luego **Otras**, selecciona las notificaciones de Android, pulsa **Usa la app OpenClaw en su lugar** y después **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Vuelve al panel de control y pulsa **Aprobar**.
4. Permite el acceso a las notificaciones cuando te lo pida la app. Después, activa Forward Notification Events en los ajustes de la app para que las notificaciones se reciban a medida que llegan, no solo en la comprobación que se hace cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## Quitar un móvil

En el panel de control: abre **Conexiones**, selecciona Android y pulsa **Quitar** junto al móvil. Dejará de enviar datos de inmediato y también se eliminará lo que haya enviado y aún no se haya leído. Lo que ya se había recibido se conserva. Para volver a conectarlo, abre **Notificaciones de Android** en **Añadir otro**, dentro de la app de The Machine en el móvil. Si la página muestra **Esperando al teléfono**, pulsa **Reintentar** para configurarlo desde cero.

## Móvil sin conexión

Abre la app de The Machine en el móvil. Si la tarjeta indica que el acceso a las notificaciones está desactivado, vuelve a pulsar **Permitir acceso a las notificaciones** en la app.

Si has vinculado el móvil mediante la app OpenClaw, ábrela en ese móvil. Para vincular un móvil nuevo:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo con la app OpenClaw, como se explica en «Conectar».
- En tu propio ordenador: ejecuta `openclaw qr` en una terminal y escanea el código con la app OpenClaw.

## Desconectarlo

- En el panel de control: abre **Conexiones**, selecciona Android, pulsa **Detalles** y después **Desconectar**. Todos los móviles dejarán de enviar datos.
- En una Machine alojada, también puedes pulsar **Quitar** junto al móvil en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app de The Machine en los ajustes de Android, o el de la app OpenClaw, o desvincula el móvil en la app OpenClaw. Para las llamadas, desactiva el acceso al registro de llamadas de la app de The Machine.
