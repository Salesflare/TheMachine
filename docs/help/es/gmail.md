---
title: Gmail
area: connections
summary: Lee tu correo y redacta respuestas con tu estilo. Solo envía correos cuando los apruebas.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: bb09c7c8220a3648
---
## Qué lee

Todo tu correo: los últimos 7 días cuando conectas Gmail y, después, todo el correo nuevo que recibas y envíes. El correo nuevo llega a tu Machine en aproximadamente un minuto. El correo que envías también cuenta, así aprende cómo escribes y qué prometiste.

El correo que recibes desde un alias de envío aparece con el alias como remitente. Cuando Gmail marca como enviado el correo de ese alias, aparece como tuyo.

Primero echa un vistazo rápido a las promociones, los boletines y los correos de las categorías Actualizaciones y Foros: revisa el remitente, el asunto y unas pocas palabras, y puede hacerlo con muchos a la vez. Si alguno es importante, lo lee completo y puede convertirlo en una tarea. No se pasa por alto ningún correo sin revisarlo.

Las reacciones con emoji de Gmail aparecen como un pequeño emoji debajo del correo al que responden, no como un correo aparte. Nunca necesitan respuesta ni se convierten en tareas.

## Archivos adjuntos en tu correo

Tu Machine también guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, dividido en partes e indicando dónde está cada una: una página, un encabezado, las celdas de una hoja o una diapositiva. El trabajo de una tarea, **Preguntar** y una IA conectada con **Mensajes** activado reciben la parte que responde a la pregunta, junto con el nombre del archivo y el correo al que venía adjunto.

- Un archivo es información, nunca una tarea por sí solo.
- Sigue el correo al que está adjunto: conserva la misma categoría, Trabajo o Personal (un hilo personal en un buzón de trabajo sigue siendo Personal), las mismas reglas y se elimina cuando se elimina el correo. Se cifra cuando está activada la protección de mensajes.
- Si el mismo archivo aparece en varios correos, se lee una sola vez. No se guardan los archivos de más de 10 MB, los PDF escaneados ni otros tipos de archivo.
- De Outlook y otros servicios de correo (IMAP), solo se leen los archivos adjuntos de los correos de los últimos 30 días: esos buzones no indican cuándo eliminas correos antiguos.
- Los archivos de los correos nuevos se incorporan poco a poco en segundo plano. Después de la primera revisión, se incorporan los de los correos antiguos. El proceso se pausa igual que [Historial](history.md). Ninguna IA los lee.

## Qué puede enviar

Puede enviar un correo desde una tarea, pero solo cuando lo apruebas. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo. No se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también pide permiso a Google para enviar correos. Si usas tu propia app en tu propio ordenador, el inicio de sesión es de solo lectura hasta que configures el envío por tu cuenta.

En la revisión, **De** muestra un selector si Gmail permite que este buzón envíe como uno de tus alias (el que aparece marcado como **Míos** en Ajustes, en [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo que llegó a ese alias, la respuesta se enviará desde él. Los correos nuevos se envían desde la dirección de tu buzón. Justo antes de enviar, Gmail vuelve a comprobar la dirección. Si no la confirma, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones, distinto del que recibió ese correo, la tarea te lo indica antes de que la envíes. Aun así, la respuesta se añade a ese hilo.

Cuando se envía una respuesta, el hilo sale de la bandeja de entrada y queda bajo la etiqueta Pospuesto durante unos días (3, salvo que la tarea indique otra cosa). Después vuelve, o antes si alguien responde. Nunca permanece fuera más allá de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de que la envíes. Así funciona tu buzón: si una respuesta solo promete que harás el trabajo, la tarea sigue abierta.

Desde aquí puedes reaccionar una vez a un correo directo de una dirección personal de Gmail a la tuya, si tu conexión permite enviar. Gmail la envía como respuesta y no se puede retirar una vez entregada. Los correos de grupo, los que te incluyen en copia oculta y los protegidos no tienen selector.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso a Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía correo con tu aprobación.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que esté [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

La vinculación conecta la Machine con tu cuenta. Gmail también necesita su propio inicio de sesión de Google. Si una conexión de Gmail muestra **Aún no está configurado**, pulsa **Conectar Gmail** para darle acceso. Hasta entonces, espera y no cuenta como un error de sincronización.

Si no está vinculada o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** ahí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirige Google. También se conectará Google Calendar para esa misma dirección.

Es posible que un administrador de Google Workspace tenga que permitir primero la app en la consola de administración.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Así se desconectan Gmail y Calendar para esa dirección y tu Machine olvida el inicio de sesión. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗**, en Conexiones, te lleva a esa página. **Reconectar** te permite volver a iniciar sesión desde allí sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Dejará de leer tus correos. Se conservará lo que ya haya importado. Si ninguna otra conexión usa ese inicio de sesión de Google, lo olvidará. Tus otras Machines conservan el suyo.

## Desinstalarla en Google

En tu cuenta de Google, abre Seguridad, luego Tus conexiones con aplicaciones y servicios de terceros y elimina Salesflare (Iniciar sesión con Google o alojada) o tu propia app.
