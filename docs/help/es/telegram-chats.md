---
title: Chats de Telegram
area: connections
summary: Tus chats y grupos pequeños de Telegram, leídos como un dispositivo de tu propia cuenta. Solo se responde cuando das tu visto bueno.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## Qué lee

Tus chats privados y grupos de hasta 50 personas, como un dispositivo con la sesión iniciada de tu propia cuenta de Telegram, igual que Telegram Desktop. Al conectarlo, lee los últimos 7 días y, después, los mensajes nuevos. Un mensaje nuevo llega a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), una marca significa que Telegram tiene el mensaje. Dos indican que alguien lo ha leído. En un grupo, puede ser cualquier otro miembro. Telegram no muestra una marca de entrega independiente.

Nunca lee canales, bots, Mensajes guardados ni los mensajes de servicio de Telegram. También se saltan los chats silenciados y archivados.

No altera tus estados de lectura ni de conexión: no marca nada como leído y tu móvil sigue mostrando los mensajes nuevos como nuevos.

Esto es independiente de [Telegram](telegram.md), donde tu propio bot te envía tus tareas.

## Qué puede enviar

Un texto a un chat que ya existe, solo después de que lo apruebes en la tarea. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si una tarea te llegó por correo, pero hablas con esa persona por Telegram, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Telegram para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Pasa el cursor por un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de Telegram vinculada. Vuelve a elegir el mismo emoji para quitarlo, o elige otro para cambiarlo. El chat puede limitar los emoji que acepta.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Telegram.
2. Elige **Escanear un código QR con Telegram en otro dispositivo**.
3. En tu móvil, abre Telegram, ve a Ajustes, Dispositivos, **Vincular dispositivo de escritorio** y escanea el código.
4. Si tu cuenta tiene una contraseña en la nube, escríbela cuando te la pidan. Se envía a Telegram y nunca se guarda.

En un móvil, el formulario empieza con **Consigue un código para tu número de teléfono**, ya que no se puede escanear un código QR desde la misma pantalla. Indica dónde ha enviado Telegram el código: a tu app de Telegram en otro dispositivo, por SMS o a tu correo de inicio de sesión. ¿No tienes el código? Pulsa **Enviar el código otra vez**.

En tu propio ordenador también necesitas un ID de app de Telegram. Crea uno en [my.telegram.org](https://my.telegram.org), en Herramientas de desarrollo de API, e introduce su api_id y api_hash en el formulario.

También puedes ejecutar `assistant connect telegram` en un terminal y escanear el código que aparezca.

## Si deja de funcionar

- **Sesión de Telegram cerrada**: Telegram cerró la sesión de este dispositivo o la cerraste desde el móvil. Pulsa **Reconectar** en **Conexiones**.
- **Telegram ya no acepta el ID de app**: Telegram ya no acepta el ID de app que usa esta Machine. No se lee ni se envía nada hasta que pulses **Reconectar** y añadas un ID de app propio.

Telegram puede limitar o cerrar las sesiones de apps como The Machine.

## Fotos

The Machine pide a Telegram las fotos de perfil de las personas de tu Graph que no tienen, hasta un máximo de 50 al día, usando la misma sesión que lee tus chats y solo para las personas de los chats que lee. No se les envía nada. Quien te oculte su foto seguirá sin tenerla.

## Desconectarlo

Abre **Conexiones**, entra en Chats de Telegram y pulsa **Detalles** y, después, **Desconectar**. Tu Machine cierra su sesión en Telegram y elimina lo que había guardado de Telegram.

También puedes cerrar la sesión desde el móvil: abre Telegram, ve a Ajustes, Dispositivos, pulsa The Machine y cierra la sesión.
