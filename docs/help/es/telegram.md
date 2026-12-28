---
title: Telegram
area: connections
summary: Recibe tus tareas en Telegram con los mismos botones que en el panel y pregúntale lo que quieras a The Machine mediante tu propio bot. Es opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## Qué hace

Recibe tus tareas en Telegram, desde tu propio bot y dentro de tu [horario laboral](work-hours.md). Cada tarea incluye los botones del panel: **Hazlo**, **Posponer**, **Pedir cambios**, **Marcar como hecho**, **No hace falta** y **Enviar** para enviar un mensaje preparado. Si quieres que The Machine lea tus chats de Telegram, consulta [Chats de Telegram](telegram-chats.md).

Es opcional: la app móvil envía las mismas tareas como notificaciones.

## Qué puede enviar

Solo mensajes para ti, desde tu propio bot. Para enviar un mensaje a otra persona, necesitas dar tu visto bueno en la tarea.

## Conéctalo

En una Machine alojada:

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En tu página de configuración, en **Añade más cuando quieras**, abre Telegram, pega el token y pulsa **Añadir mi bot**.

Puedes añadirlo cuando quieras.

En tu propio ordenador, el instalador te lo pedirá. También puedes ejecutar `assistant telegram on` con tu ID de usuario de Telegram.

## Crea un bot exclusivo para tus tareas

Cuando Telegram esté conectado, The Machine puede tener un bot de uso exclusivo. Así, sus botones siempre funcionan y también puedes responder con un mensaje de voz a **Pedir cambios**.

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En **Ajustes**, ve a **Notificaciones** y, junto a Telegram, pulsa **Configurar**. Pega el token y pulsa **Conectar**.
3. Pulsa **Abrir Telegram** y, en el bot nuevo, pulsa Empieza. Solo tú puedes hacerlo: el bot no responde a nadie más.

A partir de entonces, recibirás ahí las tareas, los recordatorios y las preguntas. Los últimos mensajes del bot antiguo tendrán un enlace al panel en lugar de los botones. No tienes que cambiar nada más en @BotFather.

## Pregúntale lo que quieras

Escribe o di en ese bot lo que quieras saber: «¿Qué le prometí a Sam?». Busca en tus mensajes, reuniones, contactos y tareas.

- El trabajo se convierte en una tarea y empieza enseguida: «Escríbele a Sam que el viernes me va bien». El resultado te llega por Telegram. No se envía nada sin tu visto bueno.
- Fotos y archivos: envía uno junto con tu pregunta, o reenvía un mensaje y di qué quieres hacer con él.
- Si tu Machine se está reiniciando o Telegram no funciona, recibirás la respuesta cuando vuelva a estar disponible.
- Para continuar, escribe sin más. Recuerda los últimos mensajes durante una semana. Envía /new para empezar de nuevo.

**Desconectar**, en el mismo sitio, vuelve al bot antiguo y elimina el token de tu Machine.

## Elimínalo

- En una Machine alojada: pulsa **Desconectar Telegram** en tu página de configuración. Se eliminarán de tu Machine el bot y su token.
- En tu propio ordenador: `assistant telegram off`. Añade `--remove-bot` para que también olvide el bot.

## Elimina el bot en Telegram

Escribe a @BotFather, envía /deletebot y selecciona tu bot.
