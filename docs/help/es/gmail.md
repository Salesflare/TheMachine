---
title: Gmail
area: connections
summary: Lee tus correos y redacta respuestas con tu estilo. Solo envía un correo cuando lo apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4c90de9b9bc34fd8
---
## Qué lee

Todo tu correo: los últimos 7 días cuando conectas Gmail y, después, todo lo nuevo que envíes y recibas. El correo nuevo llega a tu Machine en aproximadamente un minuto. También cuenta el correo que envías, para que aprenda cómo escribes y qué has prometido.

Si recibes un correo enviado desde un alias, verás el alias como remitente. Cuando Gmail marque como enviado un correo de ese alias, aparecerá como enviado por ti.

Primero se hace una revisión rápida de los correos de Promociones, boletines, Actualizaciones y Foros: el remitente, el asunto y unas pocas palabras, de varios correos a la vez. Si alguno es importante, se lee entero y puede convertirse en una tarea. No se omite nada sin revisar.

Una reacción con emoji de Gmail aparece como un pequeño emoji debajo del correo al que responde, no como un correo aparte. Nunca necesita respuesta ni se convierte en una tarea.

## Archivos de tus correos

Tu Machine también guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, por fragmentos e indicando dónde está cada uno: una página, un título, las celdas de una hoja o una diapositiva. Al trabajar en una tarea, usar Preguntar o una IA conectada con **Mensajes** activado, se obtiene el fragmento que responde, junto con el nombre del archivo y el correo al que venía adjunto.

- Un archivo es conocimiento, nunca una tarea por sí solo.
- Sigue el correo al que está adjunto: conserva la misma clasificación, Trabajo o Personal (un hilo personal en un buzón de trabajo sigue siendo Personal), las mismas reglas y se elimina cuando se elimina el correo. Se cifra cuando está activada la protección de mensajes.
- Si el mismo archivo aparece en varios correos, se lee una sola vez. No se guardan los archivos de más de 10 MB, los PDF escaneados ni otros tipos de archivo.
- De Outlook y otros servicios de correo (IMAP), solo se leen archivos adjuntos a correos de los últimos 30 días: esos buzones no indican cuándo eliminas correos más antiguos.
- Los archivos de los correos nuevos se procesan poco a poco en segundo plano y, después de la primera revisión, se hace lo mismo con los correos más antiguos. El proceso se pausa igual que [Historial](history.md). Ninguna IA los lee.

## Qué puede enviar

Un correo desde una tarea, y solo después de que lo apruebes. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también solicita a Google permiso para enviar. Si usas tu propia app en tu propio ordenador, el acceso es de solo lectura hasta que configures el envío por tu cuenta.

En la revisión, **De** es un selector pequeño cuando Gmail permite que ese buzón envíe correo como uno de tus alias (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo recibido en ese alias, la respuesta se envía desde él; los correos nuevos se envían desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones, distinto del que recibió ese correo, la tarea te lo indica antes de enviarla. La respuesta seguirá apareciendo en el hilo de la otra persona.

Cuando se envía una respuesta, su hilo sale de la bandeja de entrada y pasa a la etiqueta Pospuesto durante unos días (3, salvo que la tarea indique otra cosa). Luego vuelve, o antes si alguien responde. Nunca permanece fuera más allá de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Así funciona tu buzón: una respuesta que solo promete hacer el trabajo no cierra la tarea.

Desde aquí puedes reaccionar una vez a un correo directo de una dirección personal de Gmail a la tuya, si la conexión permite enviar. Gmail la envía como respuesta y no se puede retirar después de entregarla. Los correos de grupo, con copia oculta o protegidos no tienen selector.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparecerá Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso para Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía correo con tu aprobación.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

Vincularla conecta la Machine a tu cuenta. Gmail necesita su propio inicio de sesión de Google. Si una conexión de Gmail indica **Aún no está configurado**, pulsa **Conectar Gmail** para darle acceso. Mientras tanto, espera y no cuenta como un error de sincronización.

Si no está vinculada o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** ahí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirige Google. También se conecta Google Calendar para esa misma dirección.

Puede que un administrador de Google Workspace tenga que permitir la app desde la consola de administración.

## Quitarla

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Así se desconectan Gmail y Calendar para esa dirección y tu Machine olvida el inicio de sesión. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. Pulsa **Reconectar** allí para volver a iniciar sesión sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo. Lo que ya haya importado se conserva. Cuando ningún otro servicio use ese inicio de sesión de Google, lo olvidará. Tus otras Machines conservan el suyo.

## Quitarla de Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Quita Salesflare si usas Iniciar sesión con Google o una Machine alojada, o quita tu propia app.
