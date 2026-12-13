---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía correos cuando das el visto bueno.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## Qué lee

- **Outlook**: todo tu correo, el de los últimos 7 días cuando lo conectas y, después, todo lo nuevo.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin enviarle el contenido, y el servicio avisa a tu Machine para que lo compruebe. Si no está configurado, tu Machine lo comprueba cada 5 minutos.

Primero echa un vistazo rápido al correo de Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo es importante, lo lee entero y puede convertirlo en una tarea.

También conserva el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, como información, nunca como una tarea. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo cuando das el visto bueno. Se envía desde la dirección de correo de la propia cuenta, no desde un alias.
- Las respuestas se añaden a la conversación de Outlook del correo al que responden.
- Cuando Outlook confirma la respuesta, los mensajes de la conversación que están en la Bandeja de entrada pasan a la carpeta Pospuestos durante unos días (3, salvo que la tarea indique otra cosa). Vuelven entonces o cuando alguien responde, y nunca permanecen allí después de la fecha límite.
- La tarea sigue en **Para ti** y muestra **Enviando…** mientras Outlook lo comprueba. No se puede editar la respuesta en ese momento. Si Outlook no puede confirmarla, la conversación no se mueve y el aviso sigue en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando se haya gestionado la respuesta, pulsa **Marcar como hecho**.

El calendario nunca se modifica.

En el correo puede aparecer una reacción con emoji de Gmail. La conexión con Outlook no puede enviar reacciones a correos.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de las personas de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, hasta 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de tus compañeros. Si no lo hace, Outlook se conecta igualmente, pero sin esas fotos. Si conectaste una cuenta antes de este cambio, recibirás una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Una cuenta personal (Outlook.com, Hotmail) no tiene compañeros, así que su tarea solo te pedirá las fotos de tus contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación de un administrador, envía el enlace a tu administrador de Microsoft 365 (**Copiar enlace**). Cuando lo apruebe, cualquier persona de tu organización podrá conectarse. Si eres el administrador, pulsa **Soy administrador: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, cuando esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer), abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan a la vez. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Si el equipo de TI tiene su propia aplicación de Microsoft Entra: abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva allí.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**.

## Desinstalarlo en Microsoft

Microsoft no nos permite revocar el acceso, así que también tienes que quitarlo desde allí:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
