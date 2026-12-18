---
title: Gmail
area: connections
summary: Lee tu correo y prepara borradores de respuesta con tu estilo. Solo envía correos cuando das el visto bueno.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e1941700fbd0e372
---
## Qué lee

Todo tu correo: los últimos 7 días cuando lo conectas y, a partir de entonces, todo lo nuevo que recibas y envíes. El correo nuevo llega a tu Machine en aproximadamente un minuto. También cuenta el correo que envías, para que aprenda cómo escribes y qué prometiste.

El correo que recibes en un alias de envío muestra el alias como remitente. Cuando Gmail marca como enviado un correo de ese alias, aparece como tuyo.

Primero echa un vistazo rápido a los correos de Promociones, boletines, Actualizaciones y Foros: el remitente, el asunto y unas pocas palabras, a muchos a la vez. Si alguno es importante, lo lee entero y puede convertirlo en una tarea. No se salta nada sin verlo.

Una reacción con emoji de Gmail aparece como un emoji pequeño debajo del correo al que responde, no como un correo aparte. Nunca necesita respuesta ni se convierte en una tarea.

## Archivos de tus correos

Tu Machine también guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, dividido en partes e indicando dónde está cada una: una página, un encabezado, las celdas de una hoja o una diapositiva. El trabajo de una tarea, **Preguntar** y una IA conectada con **Mensajes** activado reciben la parte que responde a la pregunta, junto con el nombre del archivo y el correo al que venía adjunto.

- Un archivo es información, nunca una tarea por sí solo.
- Sigue a su correo: conserva la misma categoría, Trabajo o Personal (un hilo personal en un buzón de trabajo sigue siendo Personal), las mismas reglas, y desaparece cuando desaparece el correo. Se cifra cuando la protección de mensajes está activada.
- Si el mismo archivo aparece en varios correos, se lee una sola vez. No se guardan los archivos de más de 10 MB, los PDF escaneados ni otros tipos de archivo.
- De Outlook y otros servicios de correo (IMAP), solo se leen los archivos adjuntos a correos de los últimos 30 días: esos buzones no indican cuándo borras los correos más antiguos.
- Los archivos de los correos nuevos se procesan poco a poco en segundo plano y, después de la primera revisión, también los de los correos más antiguos. El proceso se pausa igual que [Historial](history.md). Ninguna IA los lee.

## Qué puede enviar

Un correo asociado a una tarea, y solo después de que des tu visto bueno. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo. No se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también pide permiso a Google para enviar. Si usas tu propia app en tu propio ordenador, el inicio de sesión solo permite leer hasta que configures tú el envío.

En la revisión, **De** es un selector pequeño si Gmail permite que este buzón envíe como uno de tus alias (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo recibido en ese alias, la respuesta sale desde ahí; los correos nuevos salen desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail. Si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones, distinto del que recibió ese correo, la tarea te lo indica antes de enviarla. Aun así, la respuesta llega a su hilo.

Cuando se envía una respuesta, su hilo sale de la bandeja de entrada y pasa a la etiqueta Pospuestos durante unos días (3, salvo que la tarea indique otro plazo). Después vuelve, o antes si alguien responde. Nunca permanece pospuesto después de la fecha límite de la tarea: vuelve el día laborable anterior. Si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Así funciona tu buzón: si la respuesta solo promete hacer el trabajo, la tarea sigue abierta.

Desde aquí puedes reaccionar una vez a un correo directo que te hayan enviado desde una dirección personal de Gmail, siempre que tu conexión pueda enviar. Gmail la entrega como respuesta y no se puede retirar después de entregarla. Los correos grupales, con copia oculta o protegidos no tienen selector de reacción.

## Conectarla

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan juntos.

¿Te registraste con Google y diste permiso a Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía correo con tu visto bueno.

También puedes hacerlo en el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, después de [vincularlo a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones** y luego **Correo**, y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan juntos.

La vinculación conecta la Machine a tu cuenta. Gmail necesita su propio inicio de sesión de Google. Si una conexión de Gmail indica **Aún no está configurado**, pulsa **Conectar Gmail** para darle acceso. Hasta entonces, espera y no cuenta como un error de sincronización.

Si no está vinculada o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** ahí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirige Google. También se conecta Google Calendar para esa misma dirección.

Es posible que un administrador de Google Workspace tenga que permitir primero la app desde la consola de administración.

## Quitarla

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Así se desconectan Gmail y Calendar para esa dirección y tu Machine olvida el inicio de sesión. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. Desde allí, **Reconectar** vuelve a iniciar sesión sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Deja de leer el correo. Lo que ya había importado se conserva. Cuando ninguna otra conexión use ese inicio de sesión de Google, lo olvida. Tus otras Machines conservan el suyo.

## Desinstalarla de Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Quita Salesflare (Iniciar sesión con Google o alojamiento) o tu propia app.
