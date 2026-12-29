---
title: Gmail
area: connections
summary: Lee tus correos y redacta respuestas con tu estilo. Solo envía un correo cuando lo apruebas.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: c7d1546a0af4a304
---
## Qué lee

Todo tu correo: los últimos 7 días cuando la conectas y, después, todo lo nuevo, enviado y recibido. Tu Machine recibe el correo nuevo en aproximadamente un minuto. También cuenta el correo que envías, así aprende cómo escribes y qué has prometido.

El correo que recibes de un alias de envío muestra ese alias como remitente. Cuando Gmail marca como enviado el correo de ese alias, aparece como tuyo.

Primero, el correo de Promociones, boletines, Actualizaciones y Foros recibe una revisión rápida: remitente, asunto y unas pocas palabras, de muchos mensajes a la vez. Si alguno es importante, se lee entero y puede convertirse en una tarea. No se omite nada sin revisar.

Una reacción con emoji de Gmail aparece como un emoji pequeño debajo del correo al que reacciona, no como un correo aparte. Nunca necesita una respuesta ni se convierte en una tarea.

## Archivos adjuntos en tu correo

Tu Machine también guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, dividido en fragmentos e indicando dónde está cada uno: una página, un encabezado, las celdas de una hoja o una diapositiva. El trabajo de una tarea, Preguntar y una IA conectada con **Mensajes** activado reciben el fragmento que responde a la pregunta, junto con el nombre del archivo y el correo al que venía adjunto.

- Un archivo es información, nunca una tarea por sí solo.
- Sigue a su correo: tiene la misma categoría, Trabajo o Personal (un hilo personal en un buzón de trabajo sigue siendo Personal), las mismas reglas y desaparece cuando desaparece el correo. Se cifra cuando está activada la protección de mensajes.
- Si el mismo archivo aparece en varios correos, se lee una sola vez. No se guardan archivos de más de 10 MB, PDF escaneados ni otros tipos de archivo.
- De Outlook y otros servicios de correo (IMAP), solo se leen los archivos adjuntos a correos de los últimos 30 días: esos buzones no indican cuándo eliminas los correos más antiguos.
- Los archivos de los correos nuevos se procesan poco a poco en segundo plano y, después de la primera revisión, también los de los correos antiguos. El proceso se pausa igual que [Historial](history.md). Ninguna IA los lee.

## Qué puede enviar

Un correo de una tarea, y solo después de que lo apruebes. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre listo para editar, y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también solicita a Google permiso para enviar. Si usas tu propia app en tu propio ordenador, el inicio de sesión es de solo lectura hasta que configures tú el envío.

**De** muestra un selector pequeño durante la revisión si Gmail permite que este buzón envíe como uno de tus alias (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo que llegó a ese alias, la respuesta se envía desde él; los correos nuevos se envían desde la dirección de tu buzón. Justo antes de enviar, se vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde uno de tus otros buzones, en lugar del buzón que recibió ese correo, la tarea te lo indica antes de que la envíes. La respuesta se añade igualmente a ese hilo.

Cuando envías una respuesta, su hilo sale de la bandeja de entrada y queda bajo la etiqueta Pospuesto durante unos días (3, salvo que la tarea indique otra cosa). Después vuelve, o antes si alguien responde. Nunca permanece fuera de la bandeja después de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en la bandeja de entrada. La revisión te lo indica antes de que envíes. Así funciona tu buzón: una respuesta que solo promete hacer el trabajo no cierra la tarea.

Reacciona una vez desde aquí a un correo directo de una dirección personal de Gmail a la tuya, si tu conexión puede enviar. Gmail lo envía como una respuesta y no se puede retirar después de que llegue. Los correos de grupo, con copia oculta o protegidos no tienen selector.

## Conectar

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y Calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que crea The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso para Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía con tu aprobación.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, selecciona Gmail y pulsa **Iniciar sesión con Google**. Al terminar, volverás al panel.

En tu propio ordenador, una vez que esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y selecciona Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

La vinculación conecta la Machine a tu cuenta. Gmail también necesita su propio inicio de sesión de Google. Si una conexión de Gmail muestra **Aún no está configurado**, pulsa **Conectar Gmail** para darle acceso. Hasta entonces, queda en espera y no cuenta como un error de sincronización.

¿Prefieres no vincularla? Usa tu propio cliente OAuth de Google: abre **Usar tu propia app** allí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google** e inicia sesión. Google Calendar de esa misma dirección también se conecta.

En la app de The Machine, en tu móvil o en el ordenador, y en un navegador del propio ordenador de la Machine, el proceso continúa automáticamente cuando permites el acceso.

En otro navegador, pulsa **Abrir en la app de The Machine**: la configuración continúa allí y la página que dejaste se actualiza automáticamente. ¿No tienes la app en este dispositivo? Pulsa **Descargar la app** o **Pegar una dirección en su lugar**: permite el acceso, copia la dirección de la página que no se abre y pégala en el panel.

¿Has cerrado la página de Google o has vuelto tarde? La configuración sigue abierta: pulsa **Abrir Google de nuevo**.

Puede que el administrador de Google Workspace tenga que permitir primero la app en la consola de administración.

## Desconectarla

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Se desconectan Gmail y Calendar para esa dirección y tu Machine olvida el inicio de sesión. Tus otras Machines lo conservan. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. **Reconectar**, también en Conexiones, inicia sesión de nuevo sin salir del panel.
- En tu propio ordenador: abre Gmail desde **Conexiones**, pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo. Lo que ya haya importado se conserva. Cuando ningún otro servicio de esa Machine use ese inicio de sesión de Google, la Machine lo olvida. Tus otras Machines lo conservan.

## Desinstalarla en Google

En tu Cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Elimina Salesflare (si usaste Iniciar sesión con Google o tienes una Machine alojada) o tu propia app.
