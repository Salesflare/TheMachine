---
title: Gmail
area: connections
summary: Lee tu correo y redacta respuestas con tu estilo. Solo envía un correo cuando lo apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4ed5381c46e23c62
---
## Qué lee

Todo tu correo: los últimos 7 días cuando conectas la cuenta y, después, todo lo nuevo que envíes y recibas. El correo nuevo llega a tu Machine en aproximadamente un minuto. También cuenta el correo que envías, para que aprenda cómo escribes y qué prometiste.

El correo que recibes en un alias de envío aparece con el alias como remitente. Cuando Gmail marca como enviado el correo de ese alias, aparece como tuyo.

Primero echa un vistazo rápido al correo de Promociones, boletines, Novedades y Foros: remitente, asunto y unas pocas palabras, a muchos mensajes a la vez. Si alguno es importante, lo lee entero y puede convertirlo en una tarea. No se pasa por alto nada sin verlo.

Una reacción con emoji de Gmail aparece como un emoji pequeño debajo del correo al que reacciona, no como un correo aparte. Nunca necesita respuesta ni se convierte en una tarea.

## Qué puede enviar

Un correo a partir de una tarea, y solo después de que lo apruebes. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre listo para editar, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también pide permiso a Google para enviar. Si usas tu propia app en tu propio ordenador, el acceso es de solo lectura hasta que configures tú el envío.

**De** en la revisión es un selector pequeño cuando Gmail permite enviar desde un alias tuyo de este buzón (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Una respuesta a un correo que llegó a ese alias se prepara desde el alias; los correos nuevos se preparan desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones distinto al que recibió ese correo, la tarea te lo indica antes de enviarla. Aun así, la respuesta aparece en el mismo hilo.

Después de enviar una respuesta, el hilo sale de la bandeja de entrada y queda bajo la etiqueta Pospuesto durante unos días (3, salvo que la tarea indique otra cosa). Luego vuelve, o antes si alguien responde. Nunca permanece fuera después de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Esa es tu bandeja de entrada: una respuesta que solo promete hacer el trabajo mantiene abierta la tarea.

## Conectarla

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y Calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, que es quien crea The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso para Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía algo cuando pulsas Enviar.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

Si no está vinculada o usas tu propio cliente de OAuth de Google, abre **Usar tu propia app** allí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirige Google. También se conecta Google Calendar con esa misma dirección.

Puede que un administrador de Google Workspace tenga que permitir primero la app en la consola de administración.

## Desconectarla

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Así se desconectan Gmail y Calendar de esa dirección y tu Machine olvida el acceso. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗** en Conexiones te lleva allí. Pulsa **Reconectar** allí para volver a iniciar sesión sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo. Lo que ya haya importado se conserva. Cuando ningún otro servicio lo use para acceder a Google, olvidará ese acceso. Tus otras Machines conservan el suyo.

## Desinstalarla en Google

En tu cuenta de Google, abre Seguridad, luego Tus conexiones con aplicaciones y servicios de terceros, y elimina Salesflare (Iniciar sesión con Google o alojada) o tu propia app.
