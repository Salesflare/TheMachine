---
title: Gmail
area: connections
summary: Lee tus correos y redacta respuestas con tu estilo. Solo envía correos cuando los apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e75b65d19ce3d8ac
---
## Qué lee

Todos tus correos: los de los últimos 7 días al conectar la cuenta y, después, todos los nuevos, tanto los que recibes como los que envías. Los nuevos llegan a tu Machine en aproximadamente un minuto. También cuenta los correos que envías, para aprender cómo escribes y qué prometiste.

Los correos que recibes en un alias de envío muestran ese alias como remitente. Cuando Gmail marca como enviado un correo de ese alias, aparece como enviado por ti.

Primero revisa rápidamente los correos de Promociones, newsletters, Actualizaciones y Foros: el remitente, el asunto y unas pocas palabras, varios a la vez. Si alguno es importante, lo lee completo y puede convertirlo en una tarea. No se omite nada sin revisar.

Una reacción con emoji de Gmail aparece como un emoji pequeño debajo del correo al que responde, no como un correo aparte. Nunca necesita respuesta ni se convierte en una tarea.

## Archivos de tus correos

Tu Machine también guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, dividido en partes e indicando dónde está cada parte: una página, un encabezado, las celdas de una hoja o una diapositiva. El trabajo de una tarea, Preguntar y una IA conectada con **Mensajes** activado reciben la parte que responde a la pregunta, junto con el nombre del archivo y el correo al que se adjuntó.

- Un archivo es información, nunca una tarea por sí solo.
- Sigue las reglas de su correo: se mantiene como Trabajo o Personal (un hilo personal en un buzón de trabajo sigue siendo Personal) y desaparece cuando desaparece el correo. Se cifra cuando está activada la protección de mensajes.
- Si el mismo archivo aparece en varios correos, se lee una sola vez. No se guardan archivos de más de 10 MB, PDF escaneados ni otros tipos de archivo.
- De Outlook y otros correos (IMAP), solo se leen los archivos adjuntos a correos de los últimos 30 días: esos buzones no indican cuándo eliminas correos más antiguos.
- Los archivos de los correos nuevos se procesan poco a poco en segundo plano y, después de la primera revisión, se procesan los de los correos más antiguos. Se pausa igual que [Historial](history.md). Ninguna IA los lee.

## Qué puede enviar

Un correo desde una tarea, y solo cuando lo apruebas. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre para que puedas editarlo, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también solicita permiso a Google para enviar. Si usas tu propia app en tu propio ordenador, el acceso es de solo lectura hasta que configures tú el envío.

En la revisión, **De** muestra un selector pequeño si Gmail permite que este buzón envíe correos con uno de tus alias (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Las respuestas a correos recibidos en ese alias empiezan desde ese alias; los correos nuevos empiezan desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones, distinto del que recibió ese correo, la tarea te lo indica antes de enviarla. La respuesta seguirá apareciendo en el hilo de esa persona.

Después de enviar una respuesta, el hilo sale de la bandeja de entrada y queda unos días bajo la etiqueta Pospuesto (3, salvo que la tarea indique otra cosa). Después vuelve a la bandeja, o antes si alguien responde. Nunca permanece fuera más allá de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de enviar. Así funciona tu buzón: si una respuesta solo promete hacer el trabajo, la tarea sigue abierta.

Puedes reaccionar una vez desde aquí a un correo directo de una dirección personal de Gmail a la tuya, siempre que tu conexión permita enviar. Gmail la envía como respuesta y no se puede retirar una vez enviada. Los correos de grupo, con copia oculta y protegidos no tienen selector de reacción.

## Conéctalo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y Calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan a la vez.

Si te registraste con Google y diste permiso a Gmail y Calendar en esa pantalla, se conectan automáticamente. Solo se envía algo cuando pulsas Enviar.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y elige Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

Si no está vinculada o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** allí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirige Google. También se conecta Google Calendar para esa misma dirección.

Es posible que un administrador de Google Workspace tenga que permitir primero la app desde la consola de administración.

## Desconéctalo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Así se desconectan Gmail y Calendar para esa dirección y tu Machine olvida el acceso. Tus otras Machines conservan el suyo. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. **Reconectar** te permite volver a iniciar sesión desde allí sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail y pulsa **Detalles** y luego **Desconectar**. Dejará de leer tus correos. Lo que ya haya importado se conservará. Cuando ningún otro servicio use ese acceso de Google, lo olvidará. Tus otras Machines conservan el suyo.

## Desinstálalo en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Elimina Salesflare (Iniciar sesión con Google o alojada) o tu propia app.
