---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo se envía un correo cuando lo apruebas.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## Qué lee

- **Outlook**: todo tu correo de los últimos 7 días cuando conectas la cuenta y, después, todos los mensajes nuevos.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin enviarle ningún mensaje. Después, el servicio de alojamiento le dice a tu Machine que compruebe el correo. Si esto no está configurado, tu Machine lo comprueba cada 5 minutos.

Primero echa un vistazo rápido al correo de Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo es importante, lo lee entero y puede convertirlo en una tarea.

También guarda como conocimiento el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, nunca como tareas. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo cuando lo apruebas. Se envía desde la dirección de la propia bandeja de entrada, no desde un alias.
- Las respuestas se añaden a la conversación de Outlook del correo al que responden.
- Se pueden adjuntar archivos, hasta un total de 18 MB. Si no se puede adjuntar alguno, no se envía nada.
- Cuando Outlook confirma la respuesta, los mensajes de la conversación que están en la Bandeja de entrada pasan a una carpeta de mensajes pospuestos durante unos días (3, salvo que la tarea indique otro plazo). Vuelven a la Bandeja de entrada entonces o cuando alguien responde, y nunca se quedan fuera después de la fecha límite.
- La tarea sigue en **Para ti** y muestra **Enviando…** mientras Outlook comprueba el envío. No se puede editar la respuesta en ese momento. Si Outlook no puede confirmarlo, la conversación no se mueve y el aviso sigue en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando se haya gestionado la respuesta, pulsa **Marcar como hecho**.

El calendario nunca se modifica.

En un correo de Gmail puede aparecer una reacción con emoji. La conexión con Outlook no puede enviar reacciones a correos.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, con un máximo de 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de compañeros. Si no lo hace, Outlook se conecta igualmente, pero no se muestran esas fotos. Si ya habías conectado una cuenta, aparecerá una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Las cuentas personales (Outlook.com, Hotmail) no tienen compañeros, así que la tarea solo te pedirá las fotos de tus contactos.

## Conéctalo

En una Machine alojada:

1. Abre la página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación de un administrador, envíale el enlace (**Copiar enlace**). Cuando lo apruebe, todas las personas de tu organización podrán conectarse. Si eres el administrador, pulsa **Soy el administrador: aprobar ahora**.

También puedes hacerlo desde el panel: abre **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, una vez que lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan juntos. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Si tu equipo de TI tiene su propia aplicación de Microsoft Entra, abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Si tu organización lo bloquea

Si aparece **Bloqueado por tu organización** en Conexiones, significa que las reglas de Microsoft de tu empresa impiden que The Machine se conecte. Intentarlo de nuevo no servirá. Pide al administrador que permita el acceso. Tu Machine volverá a intentarlo cada 15 minutos y se pondrá al día automáticamente.

El administrador puede seguir estos pasos en Microsoft Entra:

1. Abre los registros de inicio de sesión de la persona y busca la aplicación **The Machine** en los inicios de sesión no interactivos.
2. En el inicio de sesión fallido aparece el nombre de la directiva de acceso condicional que lo ha bloqueado. Permite el acceso a la aplicación o a la persona desde allí.
3. ¿No aparece ninguna directiva con nombre? Comprueba en Aplicaciones empresariales que The Machine esté activada y que la persona tenga permiso para usarla.

The Machine lee tu correo desde su propio ordenador o servidor, no desde el ordenador del trabajo. Una directiva que exija un dispositivo de empresa o la red de la oficina lo impedirá.

## Desconéctalo

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en la página de configuración. **Desconectar ↗** en Conexiones te lleva allí.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**.

## Elimínala también en Microsoft

Microsoft no nos permite revocar un inicio de sesión, así que elimínala también allí:

- Cuenta del trabajo o del centro educativo: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
