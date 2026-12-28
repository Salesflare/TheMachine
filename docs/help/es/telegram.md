---
title: Telegram
area: connections
summary: Recibe tus tareas en Telegram con los mismos botones que en el panel y pregúntale lo que quieras a The Machine mediante tu propio bot. Es opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## Qué hace

Recibe tus tareas en Telegram, desde tu propio bot y durante tu [horario laboral](work-hours.md). Cada tarea incluye los botones del panel: **Hazlo**, **Posponer**, **Pedir cambios**, **Marcar como hecha**, **No hace falta** y **Enviar** para un mensaje preparado. Si prefieres que The Machine lea tus chats de Telegram, consulta [Chats de Telegram](telegram-chats.md).

Es opcional: la app móvil te envía las mismas tareas como notificaciones.

## Qué puede enviar

Solo mensajes dirigidos a ti desde tu propio bot. Para enviar un mensaje a otra persona, necesitas aprobarlo en la tarea.

## Conectarlo

En una Machine alojada:

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En tu página de configuración, en **Añadir más cuando quieras**, abre Telegram, pega el token y pulsa **Añadir mi bot**.

Puedes añadirlo cuando quieras.

En tu propio ordenador, el instalador te lo pedirá. También puedes ejecutar `assistant telegram on` con tu ID de usuario de Telegram.

## Qué cambia en tu OpenClaw

Solo en tu propio ordenador y mientras tus tareas lleguen a través del bot de OpenClaw. El instalador configura dos cosas en OpenClaw, una sola vez, solo si no habías configurado ninguna, y te lo indica:

- Desactiva las vistas previas de enlaces (`channels.telegram.linkPreview`). De lo contrario, Telegram abre automáticamente el primer enlace de un mensaje antes de que lo pulses.
- Anota qué mensaje recibió respuesta (`logging.audit.messages`), si conectaste [Salud de tu Machine](gateway-log.md). La nota se queda en tu ordenador y no incluye el texto de los mensajes. Así puedes saber si algún mensaje se quedó sin respuesta.

Cámbialas cuando quieras: The Machine no volverá a configurarlas. Con un bot que solo use The Machine (más abajo), no necesita ninguna de las dos cosas ni las configura.

## Dale un bot propio a tus tareas

Cuando Telegram esté conectado, The Machine puede tener un bot que solo use ella. Así, sus botones siempre funcionan y también puedes responder a **Pedir cambios** con un mensaje de voz.

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En **Ajustes**, ve a **Notificaciones** y, junto a Telegram, pulsa **Configurar**. Pega el token y pulsa **Conectar**.
3. Pulsa **Abrir Telegram** y luego **Iniciar** en el nuevo bot. Solo tú puedes hacerlo: el bot no responde a nadie más.

A partir de entonces, las tareas nuevas, los recordatorios y las preguntas llegarán a ese bot. Los mensajes más recientes del bot anterior tendrán un enlace al panel en lugar de los botones. No tienes que cambiar nada más en @BotFather.

## Pregúntale lo que quieras

En ese bot, escribe o di lo que quieras saber, por ejemplo: «¿Qué le prometí a Sam?». Busca en tus mensajes, reuniones, contactos y tareas.

- El trabajo se convierte en una tarea y empieza de inmediato: «Escríbele a Sam que el viernes me va bien». El resultado llega por Telegram. No se envía nada sin tu visto bueno.
- Fotos y archivos: envía uno junto con tu pregunta, o reenvía un mensaje y di qué quieres hacer con él.
- Si tu Machine se está reiniciando o Telegram no funciona, recibirás la respuesta cuando vuelvan a estar disponibles.
- Para continuar, solo tienes que escribir. Recuerda los últimos mensajes durante una semana. Envía /new para empezar de nuevo.

Qué puedes preguntarle y algunos ejemplos: [Pregúntale a The Machine en Slack y Telegram](ask-in-chat.md).

**Desconectar**, en el mismo sitio, vuelve al bot anterior y elimina el token de tu Machine.

## Eliminarlo

- En una Machine alojada: pulsa **Desconectar Telegram** en tu página de configuración. El bot y su token se eliminan de tu Machine.
- En tu propio ordenador: `assistant telegram off`. Añade `--remove-bot` para que también olvide el bot.

## Eliminar el bot en Telegram

Escribe a @BotFather, envía /deletebot y elige tu bot.
