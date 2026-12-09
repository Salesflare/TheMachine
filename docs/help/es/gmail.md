---
title: Gmail
area: connections
summary: Lee tus correos y redacta respuestas con tu estilo. Solo envía un correo cuando lo apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 49def3a68bd6bd92
---
## Qué lee

Todos tus correos: los de los últimos 7 días cuando la conectas y, después, todos los nuevos, tanto los que recibes como los que envías. Los correos nuevos llegan a tu Machine en aproximadamente un minuto. Los que envías también cuentan, así aprende cómo escribes y qué prometiste.

Primero echa un vistazo rápido a los correos de Promociones, boletines, Actualizaciones y Foros: remitente, asunto y unas pocas palabras, a muchos a la vez. Si alguno es importante, lo lee entero y puede convertirlo en una tarea. No se salta nada sin revisarlo.

Una reacción con emoji de Gmail aparece como un emoji pequeño debajo del correo al que responde, no como un correo aparte. Nunca necesita respuesta ni se convierte en una tarea.

## Qué puede enviar

Un correo desde una tarea, y solo cuando lo apruebas. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también pide permiso a Google para enviar. Si usas tu propia app en tu propio ordenador, el inicio de sesión es de solo lectura hasta que configures el envío por tu cuenta.

**De** en la revisión es un selector pequeño que aparece cuando Gmail permite que este buzón envíe como uno de tus alias (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Una respuesta a un correo que llegó a ese alias se envía desde el alias; los correos nuevos se envían desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

Una respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones, distinto de aquel al que llegó el correo, la tarea te lo indica antes de enviarla. Aun así, la respuesta se añade a su hilo.

Cuando se envía una respuesta, su hilo sale de la bandeja de entrada y queda unos días bajo la etiqueta Pospuesto (3, a menos que la tarea indique otra cosa). Después vuelve, o antes si alguien responde. Nunca permanece fuera más allá de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Esa es tu bandeja: si una respuesta solo promete hacer el trabajo, la tarea sigue abierta.

## Conectarla

En una Machine alojada:

1. Abre la página de configuración en app.themachine.computer/setup.
2. En **Correo y calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan juntos.

¿Te registraste con Google y diste permiso a Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía algo cuando pulsas Enviar.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Al terminar, volverás al panel.

En tu propio ordenador, cuando esté [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan juntos.

Si no está vinculada o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** ahí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te envía Google. También se conecta Google Calendar para esa misma dirección.

Puede que un administrador de Google Workspace tenga que permitir primero la app desde la consola de administración.

## Quitarla

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en la página de configuración. Se desconectan Gmail y Calendar para esa dirección, y tu Machine olvida el inicio de sesión. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗** en Conexiones te lleva allí. **Reconectar** te permite volver a iniciar sesión desde allí sin salir del panel.
- En tu propio ordenador: **Conexiones**, abre Gmail, **Detalles** y luego **Desconectar**. Deja de leer los correos. Lo que ya había importado se queda. Cuando ningún otro servicio de esa Machine use ese inicio de sesión de Google, lo olvida. Tus otras Machines conservan el suyo.

## Desinstalarla en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Quita Salesflare (Iniciar sesión con Google o alojamiento) o tu propia app.
