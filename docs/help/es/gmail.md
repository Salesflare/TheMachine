---
title: Gmail
area: connections
summary: Lee tu correo y redacta respuestas con tu estilo. Solo envía correos cuando los apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 267a128db9a7acef
---
## Qué lee

Todo tu correo: los últimos 7 días cuando lo conectas y, a partir de entonces, todos los mensajes nuevos que recibas y envíes. El correo nuevo llega a tu Machine en aproximadamente un minuto. También cuenta el correo que envías, para que aprenda cómo escribes y qué prometiste.

El correo que recibes de un alias de envío aparece con ese alias como remitente. Cuando Gmail marca como enviado el correo de ese alias, aparece como tuyo.

Primero echa un vistazo rápido a los mensajes de Promociones, boletines, Actualizaciones y Foros: remitente, asunto y unas pocas palabras, varios a la vez. Si alguno es importante, lo lee entero y puede convertirlo en una tarea. No se salta nada sin verlo.

Las reacciones con emoji de Gmail aparecen como un pequeño emoji debajo del correo al que responden, no como un correo independiente. Nunca necesitan respuesta ni se convierten en tareas.

## Qué puede enviar

Un correo creado a partir de una tarea, y solo después de que lo apruebes. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también solicita permiso a Google para enviar. Si usas tu propia app en tu propio ordenador, el acceso es de solo lectura hasta que añadas tú la función de envío.

En la revisión, **De** muestra un selector cuando Gmail permite que este buzón envíe como uno de tus alias (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo recibido en ese alias, la respuesta se redacta desde el alias; los correos nuevos se redactan desde la dirección de tu buzón. Justo antes de enviar, se vuelve a preguntar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones distinto del que recibió el correo, la tarea te lo indica antes de enviarla. Aun así, la respuesta se añade a ese hilo.

Cuando se envía una respuesta, su hilo sale de la bandeja de entrada y queda bajo la etiqueta Pospuesto durante unos días (3, salvo que la tarea indique otra cosa). Después vuelve a aparecer, o antes si alguien responde. Nunca permanece fuera más allá de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Así funciona tu buzón: si una respuesta solo promete que harás el trabajo, la tarea sigue abierta.

Reacciona una vez desde aquí a un correo directo de una dirección personal de Gmail a la tuya, si tu conexión puede enviar. Gmail lo entrega como una respuesta y no se puede deshacer una vez entregado. Los correos grupales, con copia oculta y protegidos no tienen selector.

## Conéctalo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que creó The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso para Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía cuando pulsas Enviar.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que esté [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

Si no está vinculado o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** allí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te envía Google. También se conecta Google Calendar para esa misma dirección.

Es posible que un administrador de Google Workspace tenga que permitir primero la app en la consola de administración.

## Desconéctalo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Se desconectan Gmail y Calendar para esa dirección, y tu Machine olvida el inicio de sesión. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. **Reconectar** allí te permite volver a iniciar sesión sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo. Lo que ya había importado se conserva. Si ninguna otra función usa ese inicio de sesión de Google, lo olvida. Tus otras Machines conservan el suyo.

## Desinstálalo en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Quita Salesflare (Iniciar sesión con Google o alojada) o tu propia app.
