---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía un correo cuando lo apruebas.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: e2801111e1a33fd1
---
## Qué lee

- **Outlook**: todo tu correo, el de los últimos 7 días cuando conectas la cuenta y, después, todo el correo nuevo.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin compartir el contenido, y el servicio de alojamiento le dice a tu Machine que lo compruebe. Si esto no está configurado, tu Machine comprueba el correo cada 5 minutos.

Primero echa un vistazo rápido al correo de la carpeta Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo importa, lo lee entero y puede convertirlo en una tarea.

También conserva el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos al correo como información, nunca como tarea. Consulta [Archivos adjuntos al correo](gmail.md#files-in-your-email).

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo cuando lo apruebas. Se envía desde la dirección de correo de la cuenta, no desde un alias.
- La respuesta se añade a la conversación de Outlook del correo al que responde.
- Se adjuntan archivos, hasta 18 MB en total. Si no se puede adjuntar alguno, no se envía nada.
- Cuando Outlook confirma la respuesta, los mensajes de la conversación que están en la bandeja de entrada se mueven a una carpeta de Pospuestos durante unos días (3, salvo que la tarea indique otra cosa). Vuelven entonces o cuando alguien responde, y nunca permanecen allí más allá de la fecha límite.
- La tarea sigue en **Para ti** y muestra **Enviando…** mientras Outlook lo comprueba. No puedes editar la respuesta durante ese tiempo. Si Outlook no puede confirmarlo, la conversación no se mueve y el aviso sigue en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando se haya enviado la respuesta, pulsa **Marcar como hecho**.

El calendario nunca se modifica.

Una reacción con emoji de Gmail puede aparecer en su correo. La conexión con Outlook no puede enviar reacciones por correo.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de las personas de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, hasta 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de los compañeros. Si no las aprueba, Outlook se conecta igualmente, pero sin esas fotos. Si conectaste la cuenta antes, recibirás una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Una cuenta personal (Outlook.com, Hotmail) no tiene compañeros, así que su tarea solo te pide las fotos de tus contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft solicita la aprobación de un administrador, envía el enlace a tu administrador de Microsoft 365 (**Copiar enlace**). Cuando lo apruebe, cualquier persona de tu organización podrá conectarse. Si eres el administrador, pulsa **Soy el administrador: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, una vez [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan a la vez. Después de pasar por Microsoft, volverás a **Conexiones** en tu panel.

Si el equipo de TI usa su propia aplicación de Microsoft Entra: abre **Usar tu propia app** o ejecuta `assistant connect outlook`.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva allí.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**.

## Desinstalarlo en Microsoft

Microsoft no nos permite revocar una sesión iniciada, así que elimínala también allí:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
