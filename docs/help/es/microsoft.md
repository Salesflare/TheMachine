---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía un correo cuando lo apruebas.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 4c7e37514a2e0251
---
## Qué lee

- **Outlook**: todo tu correo. Al conectarlo, lee los últimos 7 días y, después, todo el correo nuevo.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin compartir el correo, y el servicio avisa a tu Machine para que lo compruebe. Si esto no está configurado, tu Machine comprueba si hay correo nuevo cada 5 minutos.

Primero echa un vistazo rápido al correo de Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo es importante, lo lee entero y puede convertirlo en una tarea.

También guarda como conocimiento el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, pero nunca los convierte en tareas. Consulta [Archivos adjuntos a tus correos](gmail.md#files-in-your-email).

## Qué puede enviar y cambiar

- Puede enviar un correo a partir de una tarea, pero solo cuando lo apruebas. Se envía desde la dirección propia del buzón, no desde un alias.
- Las respuestas se añaden a la conversación de Outlook del correo al que responden.
- Se adjuntan archivos, hasta un total de 18 MB. Si no se puede adjuntar alguno, no se envía nada.
- Cuando Outlook confirma el envío de la respuesta, los mensajes de la conversación que están en la Bandeja de entrada se mueven a una carpeta de mensajes pospuestos durante unos días (3, salvo que la tarea indique otra cosa). Vuelven a la Bandeja de entrada al cumplirse ese plazo o cuando alguien responde, y nunca permanecen fuera después de la fecha límite.
- La tarea sigue en **Para ti** y muestra **Enviando…** mientras Outlook lo comprueba. Durante ese tiempo no puedes editar la respuesta. Si Outlook no puede confirmar el envío, la conversación no se mueve y el aviso sigue en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando se haya gestionado la respuesta, pulsa **Marcar como hecho**.

El calendario nunca se modifica.

En un correo de Outlook puede aparecer una reacción emoji de Gmail. La conexión con Outlook no puede enviar reacciones a correos.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de las personas de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo usa estos datos para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, con un máximo de 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar después de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de tus compañeros. Si no las aprueba, Outlook se conecta igualmente, pero sin esas fotos. Si la cuenta ya estaba conectada, recibirás una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Las cuentas personales (Outlook.com, Hotmail) no tienen compañeros, así que su tarea solo pide las fotos de los contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación de un administrador, envíale el enlace (**Copiar enlace**). Cuando lo apruebe, todas las personas de tu organización podrán conectarse. Si eres el administrador, pulsa **Soy el administrador: aprobar ahora**.

También puedes hacerlo desde el panel: abre **Conexiones**, pulsa **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, una vez que lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer), abre **Conexiones**, pulsa **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan a la vez. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Si el equipo de TI tiene su propia aplicación de Microsoft Entra, abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Si tu organización lo bloquea

Si en Conexiones aparece **Bloqueado por tu organización**, significa que las reglas de Microsoft de tu empresa impiden que The Machine se conecte. Volver a conectarte no sirve. Pídele al administrador que lo permita. Tu Machine vuelve a intentarlo cada 15 minutos y se pone al día automáticamente.

El administrador puede seguir estos pasos en Microsoft Entra:

1. Abre los registros de inicio de sesión de la persona y busca la aplicación **The Machine** en los inicios de sesión no interactivos.
2. El inicio de sesión fallido indica qué directiva de Acceso condicional lo ha bloqueado. Permite la aplicación o a la persona en esa directiva.
3. ¿No aparece ninguna directiva? Comprueba en Aplicaciones empresariales que The Machine esté activada y que la persona pueda usarla.

The Machine lee tu correo desde su propio ordenador o servidor, no desde tu ordenador del trabajo. Las directivas que exigen un dispositivo de la empresa o la conexión a la red de la oficina impiden que se conecte.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva a esa página.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y, después, **Desconectar**.

## Desinstalarlo en Microsoft

Microsoft no permite revocar una sesión, así que también tienes que quitar el acceso desde Microsoft:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
