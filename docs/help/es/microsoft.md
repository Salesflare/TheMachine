---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía correos cuando das tu visto bueno.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 86c8f4ffa737780e
---
## Qué lee

- **Outlook**: todo tu correo, los últimos 7 días al conectarte y, después, todos los mensajes nuevos.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin compartir su contenido, y el servicio avisa a tu Machine para que lo revise. Si esto no está configurado, tu Machine comprueba si hay correo cada 5 minutos.

Primero echa un vistazo rápido al correo de Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo es importante, lo lee entero y puede convertirlo en una tarea.

También conserva el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos como información, nunca como tareas. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo cuando das tu visto bueno. Se envía desde la dirección de la propia cuenta, no desde un alias.
- Las respuestas se añaden a la conversación de Outlook del correo al que responden.
- Se pueden adjuntar archivos, hasta un total de 18 MB. Si no se puede adjuntar alguno, no se envía nada.
- Cuando Outlook confirma la respuesta, los mensajes de la conversación que están en la bandeja de entrada se mueven a la carpeta Pospuestos durante unos días (3, salvo que la tarea indique otra cosa). Vuelven a aparecer al terminar ese plazo o cuando alguien responde, y nunca permanecen allí más allá de la fecha límite.
- La tarea sigue en **Para ti** y muestra **Enviando…** mientras Outlook comprueba el envío. Durante ese tiempo no se puede editar la respuesta. Si Outlook no puede confirmarlo, la conversación no se mueve y el aviso sigue en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando se haya gestionado la respuesta, pulsa **Marcar como hecho**.

El calendario nunca se modifica.

Puede aparecer en el correo una reacción con emoji de Gmail. La conexión con Outlook no puede enviar reacciones a correos.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de las personas de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, hasta 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de tus compañeros. Si no las aprueba, Outlook se conecta igualmente, pero sin esas fotos. Si la cuenta se conectó antes de esto, aparecerá una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Una cuenta personal (Outlook.com, Hotmail) no tiene compañeros, así que su tarea solo te pide las fotos de tus contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación del administrador, envía el enlace a tu administrador de Microsoft 365 (**Copiar enlace**). Cuando lo apruebe, cualquier persona de tu organización podrá conectarse. Si eres el administrador, pulsa **Soy el administrador: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, cuando lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan juntos. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Si el equipo de TI tiene su propia aplicación de Microsoft Entra: abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Si tu organización lo bloquea

El mensaje **Bloqueado por tu organización** en Conexiones significa que las reglas de Microsoft de tu empresa impiden que The Machine se conecte. Volver a intentarlo no sirve. Pídele al administrador que permita la conexión. Tu Machine vuelve a intentarlo cada 15 minutos y se pone al día automáticamente.

Para el administrador, en Microsoft Entra:

1. Abre los registros de inicio de sesión de la persona y busca la aplicación **The Machine** en los inicios de sesión no interactivos.
2. El inicio de sesión fallido indica qué directiva de acceso condicional lo bloqueó. Permite la aplicación o a la persona en esa directiva.
3. ¿No aparece ninguna directiva? Comprueba en Aplicaciones empresariales que The Machine esté activada y que la persona tenga permiso para usarla.

The Machine lee tu correo desde su propio ordenador o servidor, no desde el ordenador del trabajo. Una directiva que exija un dispositivo de la empresa o la red de la oficina impedirá la conexión.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva allí.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**.

## Desinstalarlo en Microsoft

Microsoft no permite revocar un inicio de sesión, así que también tienes que quitarlo desde allí:

- Cuenta del trabajo o del centro educativo: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
