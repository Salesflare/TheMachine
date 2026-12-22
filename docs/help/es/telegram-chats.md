---
title: Chats de Telegram
area: connections
summary: Tus chats y grupos pequeños de Telegram, leídos desde un dispositivo conectado a tu cuenta. Solo responde cuando lo apruebas.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## Qué lee

Tus chats privados y grupos de hasta 50 personas, como un dispositivo con sesión iniciada en tu propia cuenta de Telegram, igual que Telegram Desktop. Al conectarlo, lee los últimos 7 días y, después, los mensajes nuevos. Un mensaje nuevo llega a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), una marca significa que Telegram ha recibido el mensaje. Dos indican que alguien lo ha leído. En un grupo, puede ser cualquier otro miembro. Telegram no muestra una marca de entrega aparte.

Nunca lee canales, bots, Mensajes guardados ni mensajes de servicio de Telegram. También omite los chats silenciados y archivados.

Respeta tus estados de lectura y conexión: no marca nada como leído y tu móvil sigue mostrando los mensajes nuevos como nuevos.

Esto es independiente de [Telegram](telegram.md), donde tu propio bot te envía tus tareas.

## Qué puede enviar

Un mensaje de texto a un chat que ya existe, solo después de que lo apruebes en la tarea. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si recibiste una tarea por correo, pero hablas con esa persona por Telegram, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Telegram para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de Telegram vinculada. Vuelve a elegir el emoji para quitarlo o elige otro para sustituirlo. El chat puede limitar los emojis que acepta.

## Conéctalo

1. En el panel, abre **Conexiones**, luego **Chat** y elige **Chats de Telegram**.
2. Elige **Escanea un código QR con Telegram en otro dispositivo**.
3. En tu móvil, abre Ajustes y Dispositivos en Telegram, pulsa **Vincular dispositivo de escritorio** y escanea el código.
4. Si tu cuenta tiene una contraseña en la nube, escríbela cuando te la pidan. Se envía a Telegram y nunca se guarda.

En un móvil, el formulario muestra primero **Recibir un código para tu número de teléfono**, porque no puedes escanear un código QR desde la misma pantalla. Indica dónde envió Telegram el código: a tu app de Telegram en otro dispositivo, por SMS o a tu correo de inicio de sesión. ¿No tienes el código? Pulsa **Enviar el código otra vez**.

En tu propio ordenador también necesitas un ID de app de Telegram propio. Crea uno en [my.telegram.org](https://my.telegram.org), en Herramientas de desarrollo de API, e introduce el ID de app (api_id) y el hash de la app (api_hash) en el formulario.

También puedes ejecutar `assistant connect telegram` en un terminal y escanear el código que aparece.

## Si deja de funcionar

- **Sesión de Telegram cerrada**: Telegram cerró la sesión de este dispositivo o la cerraste desde el móvil. Pulsa **Reconectar** en **Conexiones**.
- **Telegram ya no acepta el ID de app**: Telegram ya no acepta el ID de app que usa esta Machine. No se lee ni se envía nada hasta que pulses **Reconectar** y añadas tu propio ID de app.

Telegram puede limitar o cerrar sesiones de aplicaciones como The Machine.

## Fotos

The Machine pide a Telegram las fotos de perfil de las personas de tu Graph que no tienen una, hasta 50 al día, usando la misma sesión con la que lee tus chats y solo para las personas de los chats que lee. No les envía nada. Si alguien te oculta su foto, seguirá sin aparecer.

## Desconéctalo

Abre **Conexiones**, entra en Chats de Telegram y pulsa **Detalles** y luego **Desconectar**. Tu Machine cierra su sesión en Telegram y borra lo que había guardado de Telegram.

También puedes cerrarla desde el móvil: abre Ajustes y Dispositivos en Telegram, pulsa The Machine y finaliza la sesión.
