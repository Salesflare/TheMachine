---
title: Microsoft Outlook y calendario
area: connections
summary: Correo y reuniones de Outlook para Microsoft 365 y Outlook.com. Solo se envía un correo cuando lo apruebas.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## Qué lee

- **Outlook**: todo tu correo, el de los últimos 7 días cuando lo conectas y, después, todo el correo nuevo.
- **Calendario de Outlook**: tus reuniones, solo lectura.

El correo nuevo suele llegar en menos de un minuto: Microsoft avisa al servicio de alojamiento de que tienes correo nuevo en la bandeja de entrada, sin enviarle ningún mensaje, y el servicio de alojamiento le dice a tu Machine que compruebe si hay correo. Si esto no está configurado, tu Machine comprueba si hay correo cada 5 minutos.

Primero, echa un vistazo rápido al correo de Otros y a los boletines: remitente, asunto y unas pocas palabras. Si algo es importante, lo lee entero y puede convertirse en una tarea.

## Qué puede enviar y cambiar

- Un correo a partir de una tarea, solo cuando lo apruebas. Se envía desde la dirección de la propia cuenta, no desde un alias.
- Las respuestas se añaden a la conversación de Outlook del correo al que responden.
- Después de enviar una respuesta, los mensajes del hilo pasan a una carpeta Pospuestos de Outlook durante unos días (3, salvo que la tarea indique otra cosa) y luego vuelven a la bandeja de entrada, o antes si alguien responde. Nunca permanecen fuera más allá de la fecha límite de la tarea. La revisión te lo indica antes de enviar.

El calendario nunca se modifica.

## Fotos de compañeros y contactos

También se le pide a Microsoft que lea los perfiles básicos de las personas de tu organización (nombre, correo y foto) y tus contactos de Outlook. Tu Machine solo los usa para mostrar fotos, cargos y empresas de personas que ya están en tu Graph, con un máximo de 200 fotos al día. Si alguien no tiene foto, se vuelve a comprobar al cabo de 30 días.

Es posible que el administrador de tu organización tenga que aprobar las fotos de tus compañeros. Si no las aprueba, Outlook se conecta igualmente, pero sin estas fotos. Las cuentas conectadas antes de este cambio reciben una tarea: pulsa **Reconectar** o **No hace falta** para cerrarla definitivamente. Las cuentas personales (Outlook.com, Hotmail) no tienen compañeros, así que la tarea solo pide las fotos de los contactos.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. Pulsa **Conectar Microsoft** e inicia sesión.
3. Si Microsoft pide la aprobación de un administrador, envía el enlace a tu administrador de Microsoft 365 (**Copiar enlace**). Cuando lo apruebe, todas las personas de tu organización podrán conectarse. Si eres el administrador, pulsa **Soy administrador: aprobar ahora**.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, selecciona Outlook y pulsa **Iniciar sesión con Microsoft**. El enlace para el administrador está justo debajo del botón.

En tu propio ordenador, cuando esté [emparejado con tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Correo**, selecciona Outlook y pulsa **Iniciar sesión con Microsoft**. El correo y el calendario se conectan juntos. Después de pasar por Microsoft, volverás a **Conexiones** en el panel.

Para los equipos de TI que tengan su propia aplicación de Microsoft Entra: abre **Usar tu propia app** allí o ejecuta `assistant connect outlook`.

## Quitar la conexión

- En una Machine alojada: pulsa **Desconectar** junto a la cuenta en tu página de configuración. **Desconectar ↗** en Conexiones te lleva allí.
- En tu propio ordenador: abre **Conexiones**, selecciona la cuenta y pulsa **Detalles** y luego **Desconectar**.

## Desinstalarla en Microsoft

Microsoft no nos permite revocar un inicio de sesión, así que también tienes que quitarlo allí:

- Cuenta profesional o educativa: myapps.microsoft.com
- Cuenta personal: account.live.com/consent/Manage
