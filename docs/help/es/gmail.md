---
title: Gmail
area: connections
summary: Lee tus correos y redacta respuestas con tu estilo. Solo envía un correo cuando lo apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 90401dd20d64c705
---
## Qué lee

Todo tu correo: los últimos 7 días cuando conectas la cuenta y, a partir de entonces, todos los mensajes nuevos, tanto los que recibes como los que envías. El correo nuevo llega a tu Machine en aproximadamente un minuto. También cuenta el correo que envías, para que aprenda cómo escribes y qué has prometido.

Los correos que recibes desde un alias de envío aparecen con ese alias como remitente. Cuando Gmail marca como enviado un correo de ese alias, aparece como tuyo.

Primero echa un vistazo rápido a los correos de Promociones, boletines, Actualizaciones y Foros: el remitente, el asunto y unas pocas palabras, a varios a la vez. Si alguno es importante, lo lee entero y puede convertirlo en una tarea. No se pasa por alto ningún correo sin revisar.

Una reacción con emoji de Gmail aparece como un emoji pequeño debajo del correo al que reacciona, no como un correo aparte. Nunca necesita respuesta ni se convierte en una tarea.

## Archivos en tus correos

Tu Machine también guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, dividido en partes e indicando dónde está cada una: una página, un encabezado, las celdas de una hoja o una diapositiva. Después, el trabajo de una tarea, Preguntar y una IA conectada con **Mensajes** activado reciben la parte que responde a la consulta, junto con el nombre del archivo y el correo al que venía adjunto.

- Un archivo es información, nunca una tarea por sí solo.
- Sigue las reglas de su correo: el mismo Trabajo o Personal (un hilo personal en un buzón de trabajo sigue siendo Personal), las mismas normas, y se elimina cuando se elimina el correo. Se cifra cuando está activada la protección de mensajes.
- Si el mismo archivo aparece en varios correos, se lee una sola vez. No se guardan archivos de más de 10 MB, PDF escaneados ni archivos de otros tipos.
- De Outlook y otros servicios de correo (IMAP), solo se leen los archivos adjuntos a correos de los últimos 30 días: esos buzones no indican cuándo eliminas correos más antiguos.
- Los archivos de los correos nuevos se incorporan poco a poco en segundo plano. Después de la primera revisión, se incorporan los de los correos más antiguos. El proceso se pausa igual que [Historial](history.md). Ninguna IA los lee.

## Qué puede enviar

Un correo desde una tarea, y solo cuando lo apruebas. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también solicita permiso para enviar. Si usas tu propia app en tu propio ordenador, la conexión es de solo lectura hasta que configures tú el envío.

En la revisión, **De** muestra un selector pequeño si Gmail permite que este buzón envíe como un alias tuyo (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo que llegó a ese alias, la respuesta sale desde él; los correos nuevos salen desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde uno de tus otros buzones y no desde el que recibió ese correo, la tarea te lo indica antes de enviarla. Aun así, la respuesta se añade a ese hilo.

Después de enviar una respuesta, su hilo sale de la bandeja de entrada y queda bajo la etiqueta Pospuesto durante unos días (3, salvo que la tarea indique otra cosa). Después vuelve, o antes si alguien responde. Nunca permanece fuera más allá de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Es tu buzón: si una respuesta solo promete hacer el trabajo, la tarea sigue abierta.

Desde aquí puedes reaccionar una vez a un correo individual enviado desde una dirección personal de Gmail a la tuya, siempre que tu conexión pueda enviar. Gmail la envía como respuesta y no se puede retirar una vez entregada. Los correos de grupo, con copia oculta y protegidos no tienen selector.

## Conéctalo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y Calendario**, pulsa **Conectar Google** e inicia sesión. La pantalla de Google menciona a Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso para Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía algo cuando pulsas Enviar.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

La vinculación conecta Machine con tu cuenta. Gmail sigue necesitando su propio inicio de sesión de Google. Si una conexión de Gmail indica **Aún no está configurado**, pulsa **Conectar Gmail** para darle acceso. Hasta entonces, espera y no cuenta como una sincronización fallida.

Si no está vinculada o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** allí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirige Google. También se conecta Google Calendar para esa misma dirección.

Es posible que un administrador de Google Workspace tenga que permitir primero la app desde la consola de administración.

## Elimínalo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Se desconectan Gmail y Calendar para esa dirección y tu Machine olvida los datos de inicio de sesión. Tus otras Machines conservan los suyos. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. **Reconectar** te permite iniciar sesión de nuevo desde allí, sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Deja de leer los correos. Se conserva lo que ya había importado. Cuando ningún otro servicio use ese inicio de sesión de Google, lo olvida. Tus otras Machines conservan los suyos.

## Desinstálalo en Google

En tu cuenta de Google, abre Seguridad, luego Tus conexiones con apps y servicios de terceros y elimina Salesflare (Iniciar sesión con Google o alojado) o tu propia app.
