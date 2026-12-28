---
title: Chats de Telegram
area: connections
summary: Tus chats y grupos pequeños de Telegram, leídos como si fueran de un dispositivo de tu propia cuenta. Solo responde cuando lo apruebas.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## Qué lee

Tus chats privados y grupos de hasta 50 personas, como un dispositivo más con la sesión iniciada en tu cuenta de Telegram, igual que Telegram Desktop. Al conectarla, lee los últimos 7 días y, después, los mensajes nuevos, incluidos los que hayan llegado mientras tu Machine estaba apagada. Cada mensaje nuevo llega a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), una marca significa que Telegram tiene el mensaje. Dos significan que alguien lo ha leído. En un grupo, puede ser cualquier otra persona. Telegram no muestra una marca de entrega aparte.

Nunca lee canales, bots, Mensajes guardados ni los mensajes de servicio de Telegram. También omite los chats silenciados y archivados.

No altera tu estado de lectura ni tu estado en línea: no marca nada como leído y tu móvil sigue mostrando los mensajes nuevos como nuevos.

Esto es independiente de [Telegram](telegram.md), donde tu propio bot te envía las tareas.

## Qué puede enviar

Puede enviar un texto a un chat que ya existe, pero solo después de que lo apruebes en la tarea. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si una tarea llega por correo, pero hablas con esa persona por Telegram, dilo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Telegram para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de Telegram vinculada. Vuelve a elegir el mismo emoji para quitarlo o elige otro para cambiarlo. El chat puede limitar los emojis que acepta.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Telegram.
2. Elige **Escanear un código QR con Telegram en otro dispositivo**.
3. En tu móvil, abre Telegram y ve a Ajustes, Dispositivos, **Vincular dispositivo de escritorio**. Luego, escanea el código.
4. Si tu cuenta tiene una contraseña en la nube, escríbela cuando te la pidan. Se envía a Telegram y nunca se guarda.

En un móvil, el formulario muestra primero **Recibir un código para tu número de teléfono**, porque no puedes escanear un código QR desde la misma pantalla. Indica dónde ha enviado Telegram el código: a tu app de Telegram en otro dispositivo, por SMS o a tu correo de inicio de sesión. ¿No tienes el código? Pulsa **Enviar el código otra vez**.

En tu propio ordenador también necesitas un ID de app de Telegram propio. Crea uno en [my.telegram.org](https://my.telegram.org), en API development tools, y completa los campos App ID (api_id) y App hash (api_hash) del formulario.

También puedes ejecutar `assistant connect telegram` en un terminal y escanear el código que aparece.

## Si deja de funcionar

- **Sesión de Telegram cerrada**: Telegram ha cerrado la sesión de este dispositivo o la has cerrado desde el móvil. Pulsa **Reconectar** en **Conexiones**.
- **Telegram ya no acepta el ID de app**: Telegram ya no acepta el ID de app que usa esta Machine. No se lee ni se envía nada hasta que pulses **Reconectar** y añadas un ID de app propio.

Telegram puede limitar o cerrar sesiones de apps como The Machine.

## Fotos

The Machine pide a Telegram las fotos de perfil de las personas de tu Graph que no tienen ninguna, hasta un máximo de 50 al día. Lo hace a través de la misma sesión que lee tus chats y solo para las personas de los chats que lee. No les envía nada. Si alguien te oculta su foto, seguirá sin tenerla.

## Desconectarla

Abre **Conexiones**, entra en Chats de Telegram y pulsa **Detalles** y luego **Desconectar**. Tu Machine cierra su sesión en Telegram y borra lo que había guardado de Telegram.

También puedes cerrarla desde el móvil: abre Telegram, ve a Ajustes y Dispositivos, pulsa The Machine y cierra la sesión.
