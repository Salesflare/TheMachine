---
title: Microsoft Outlook y Calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo envía correos después de que los apruebes.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## Qué lee

- **Outlook**: todos tus correos. Al conectarlo, lee los de los últimos 7 días y, después, todos los nuevos.
- **Calendario de Outlook**: tus reuniones, solo lectura.

Los correos nuevos suelen llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que tienes correo nuevo en la bandeja de entrada, sin enviarle el contenido. Después, el servicio de alojamiento avisa a tu Machine para que lo revise. Si esto no está configurado, tu Machine comprueba si hay correo cada 5 minutos.

Primero, revisa rápidamente los correos de Otros y los boletines: quién los envía, el asunto y unas pocas palabras. Si alguno es importante, lo lee entero y puede convertirlo en una tarea.

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo después de que lo apruebes. Se envía desde la dirección de la propia bandeja, no desde un alias.
- Las respuestas se añaden a la conversación de Outlook del correo al que responden.
- Cuando Outlook confirma que se ha enviado la respuesta, los mensajes de la conversación que están en Recibidos pasan a una carpeta de pospuestos durante unos días (3, salvo que la tarea indique otra cosa). Vuelven a Recibidos cuando se cumple ese plazo o alguien responde, y nunca permanecen allí más allá de la fecha límite.
- La tarea permanece en **Para ti** y muestra **Enviando…** mientras Outlook comprueba el envío. Durante ese tiempo no puedes editar la respuesta. Si Outlook no puede confirmarlo, la conversación no se mueve y el aviso permanece en **Para ti**. Comprueba Outlook antes de volver a enviarla. Cuando se haya gestionado la respuesta, pulsa **Marcar como hecha**.

El calendario nunca se modifica.

En un correo puede aparecer una reacción con emoji de Gmail. La conexión de Outlook no puede enviar reacciones a correos.

## Fotos de compañeros y contactos

También se pide a Microsoft que lea los perfiles básicos de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, hasta 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de tus compañeros. Si no lo hace, Outlook seguirá conectado, pero no se mostrarán esas fotos. Si conectaste la cuenta antes de este cambio, aparecerá una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Las cuentas personales (Outlook.com, Hotmail) no tienen compañeros, así que su tarea solo te pide las fotos de tus contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación de un administrador, envíale el enlace a tu administrador de Microsoft 365 (**Copiar enlace**). Cuando lo apruebe, cualquier persona de tu organización podrá conectarse. Si eres el administrador, pulsa **Soy administrador: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, cuando esté [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Correo**, elige Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan a la vez. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Si el equipo de TI tiene su propia aplicación de Microsoft Entra: abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva a esa página.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**.

## Desinstalarlo en Microsoft

Microsoft no permite revocar una sesión iniciada, así que también tendrás que quitar el acceso desde Microsoft:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
