---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía correos cuando das tu visto bueno.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## Qué lee

- **Outlook**: todo tu correo, los últimos 7 días al conectarlo y, después, todo lo nuevo.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin compartir el contenido, y el servicio avisa a tu Machine para que lo compruebe. Si no está configurado, tu Machine lo comprueba cada 5 minutos.

Primero echa un vistazo rápido al correo de Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo es importante, lo lee entero y puede convertirlo en una tarea.

También conserva como información el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, nunca como tareas. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo después de que des tu visto bueno. Se envía desde la dirección propia del buzón, no desde un alias.
- La respuesta se añade a la conversación de Outlook del correo al que responde.
- Se adjuntan los archivos, hasta 18 MB en total. Si no se puede adjuntar uno, no se envía nada.
- Cuando Outlook confirma la respuesta, los mensajes de la conversación que están en la bandeja de entrada se mueven a una carpeta de pospuestos durante unos días (3, salvo que la tarea indique otra cosa). Vuelven entonces o cuando alguien responde, y nunca permanecen allí después de la fecha límite.
- La tarea sigue en **Para ti** y muestra **Enviando…** mientras Outlook lo comprueba. No puedes editar la respuesta durante ese tiempo. Si Outlook no puede confirmarla, la conversación no se mueve y el aviso sigue en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando la respuesta esté resuelta, pulsa **Marcar como hecha**.

El calendario nunca se modifica.

En un correo puede aparecer una reacción con emoji de Gmail. La conexión con Outlook no puede enviar reacciones a correos.

## Fotos de compañeros y contactos

También se le pide a Microsoft que lea perfiles básicos de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine los usa solo para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, hasta un máximo de 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar pasados 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de tus compañeros. Si no las aprueba, Outlook se conecta igualmente, pero sin esas fotos. Si la cuenta ya estaba conectada, aparecerá una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Una cuenta personal (Outlook.com, Hotmail) no tiene compañeros, así que su tarea solo te preguntará por las fotos de tus contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación del administrador, envía el enlace a tu administrador de Microsoft 365 (**Copiar enlace**). Cuando lo apruebe, todo el mundo de tu organización podrá conectarse. Si eres el administrador, pulsa **Soy el administrador: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, cuando lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer), abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan a la vez. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Si tu equipo de TI tiene su propia aplicación de Microsoft Entra, abre **Usar tu propia app** ahí o ejecuta `assistant connect outlook`.

## Si tu organización lo bloquea

Si aparece **Bloqueado por tu organización** en Conexiones, significa que las reglas de Microsoft de tu empresa impiden el acceso de The Machine. Volver a conectarlo no sirve. Pide al administrador que lo permita. Tu Machine vuelve a intentarlo cada 15 minutos y se pone al día automáticamente.

Para el administrador, en Microsoft Entra:

1. Abre los registros de inicio de sesión de la persona y busca la aplicación **The Machine** en los inicios de sesión no interactivos.
2. El inicio de sesión fallido indica qué directiva de acceso condicional lo ha bloqueado. Permite ahí el acceso a la aplicación o a la persona.
3. ¿No aparece ninguna directiva? Comprueba en Aplicaciones empresariales que The Machine esté activada y que la persona pueda usarla.

The Machine lee tu correo desde su propio ordenador o servidor, no desde el ordenador del trabajo. Una directiva que exija un dispositivo de la empresa o estar conectado a la red de la oficina impedirá el acceso.

## Desconectarlo

- En una Machine alojada: abre **Conexiones**, luego **Detalles** y **Desconectar**. Así se eliminan el correo y el calendario de Outlook de esa cuenta.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**.

## Desinstalarlo en Microsoft

Microsoft no permite revocar una sesión iniciada, así que también tienes que quitar el acceso allí:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
