---
title: Telegram
area: connections
summary: Recibe tus tareas en Telegram con los mismos botones que en el panel y pregúntale lo que quieras a The Machine mediante un bot propio. Es opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## Qué hace

Recibe tus tareas en Telegram, desde un bot propio, durante tu [horario laboral](work-hours.md). Cada una incluye los botones del panel: **Hazlo**, **Posponer**, **Pedir cambios**, **Hecho**, **No hace falta** y **Enviar** para un mensaje preparado. Si quieres que The Machine lea tus chats de Telegram, consulta [Chats de Telegram](telegram-chats.md).

Es opcional: la app móvil envía las mismas tareas como notificaciones.

## Qué puede enviar

Solo mensajes que te envíe tu propio bot. Para enviar un mensaje a otra persona, aún tienes que aprobarlo desde la tarea.

## Conéctalo

En una Machine alojada:

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En tu página de configuración, debajo de **Añadir más cuando quieras**, abre Telegram, pega el token y pulsa **Añadir mi bot**.

Puedes añadirlo cuando quieras.

En tu propio ordenador, el instalador te lo pedirá. También puedes ejecutar `assistant telegram on` con tu ID de usuario de Telegram.

## Asigna un bot propio a tus tareas

Cuando Telegram esté conectado, The Machine puede tener un bot que solo use ella. Así, sus botones siempre funcionan y también puedes responder a **Pedir cambios** con un mensaje de voz.

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En **Ajustes**, **Notificaciones**, junto a Telegram, pulsa **Configurar**, pega el token y pulsa **Conectar**.
3. Pulsa **Abrir Telegram** y, en el bot nuevo, pulsa **Empieza**. Solo tú puedes hacerlo: el bot no responde a nadie más.

A partir de entonces, recibirás ahí las tareas nuevas, los recordatorios y las preguntas. Los mensajes más recientes del bot antiguo incluirán un enlace al panel en lugar de sus botones. No tienes que cambiar nada más en @BotFather.

## Pregúntale lo que quieras

En ese bot, escribe o di lo que quieras saber: «¿Qué le prometí a Sam?». Busca en tus mensajes, reuniones, personas y tareas.

- El trabajo se convierte en una tarea y empieza de inmediato: «Escríbele a Sam que el viernes me va bien». La respuesta te llega por Telegram. No se envía nada sin tu visto bueno.
- Fotos y archivos: envía uno con tu pregunta o reenvía un mensaje y explica qué quieres hacer con él.
- Para continuar, solo tienes que escribir. Recuerda los últimos mensajes durante una semana. Envía /new para empezar de nuevo.

**Desconectar**, en el mismo sitio, vuelve al bot antiguo y elimina el token de tu Machine.

## Elimínalo

- En una Machine alojada: pulsa **Desconectar Telegram** en tu página de configuración. El bot y su token se eliminan de tu Machine.
- En tu propio ordenador: `assistant telegram off`. Añade `--remove-bot` para que también olvide el bot.

## Elimina el bot de Telegram

Escribe a @BotFather, envía /deletebot y elige tu bot.
