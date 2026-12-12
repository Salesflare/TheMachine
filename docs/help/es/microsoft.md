---
title: Microsoft Outlook y calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía correos cuando los apruebas.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 8db2a21219893604
---
## Qué lee

- **Outlook**: todo tu correo. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todo lo nuevo.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que hay correo nuevo en tu bandeja de entrada, sin compartir el contenido, y el servicio avisa a tu Machine para que lo compruebe. Si no está configurado, tu Machine lo comprueba cada 5 minutos.

Primero revisa rápidamente el correo de Otros y los boletines: quién lo envía, el asunto y unas pocas palabras. Si algo es importante, lo lee completo y puede convertirlo en una tarea.

## Qué puede enviar y cambiar

- Un correo desde una tarea, solo cuando lo apruebas. Se envía desde la dirección de la propia bandeja de entrada, no desde un alias.
- La respuesta se añade a la conversación de Outlook del correo al que responde.
- Después de enviar una respuesta, los mensajes del hilo se mueven a una carpeta de elementos pospuestos de Outlook durante unos días (3, salvo que la tarea indique otra cosa) y vuelven entonces a la bandeja de entrada, o antes si alguien responde. Nunca permanecen fuera de la bandeja más allá de la fecha límite de la tarea. La revisión te lo indica antes de enviar.

El calendario nunca se modifica.

Una reacción con emoji de Gmail puede aparecer en su correo. La conexión de Outlook no puede enviar reacciones a los correos.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, hasta 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de los compañeros. Si no lo hace, Outlook se conecta igualmente, pero sin esas fotos. Si conectaste una cuenta antes de este cambio, recibirás una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Una cuenta personal (Outlook.com, Hotmail) no tiene compañeros, así que su tarea solo te pide las fotos de tus contactos.

## Conéctalo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación del administrador, envíale a tu administrador de Microsoft 365 el enlace (**Copiar enlace**). Cuando lo apruebe, todos los miembros de tu organización podrán conectarse. Si eres el administrador, pulsa **Soy admin: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, una vez que esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer), abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan juntos. Después de iniciar sesión en Microsoft, volverás a **Conexiones** en el panel.

Para los equipos de TI que tienen su propia aplicación de Microsoft Entra: abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Elimínala

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva allí.
- En tu propio ordenador: **Conexiones**, abre la cuenta, **Detalles** y luego **Desconectar**.

## Desinstálala en Microsoft

Microsoft no nos permite revocar el inicio de sesión, así que elimínala también desde allí:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
