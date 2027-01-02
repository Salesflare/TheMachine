---
title: Telegram
area: connections
summary: Recibe tus tareas en Telegram, con los mismos botones que en el panel, y pregúntale lo que quieras a The Machine. Es opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## Qué hace

Recibe tus tareas en Telegram durante tu [horario laboral](work-hours.md). Cada una incluye los botones del panel: **Hazlo**, **Posponer**, **Pedir cambios**, **Marcar como hecho**, **No hace falta** y **Enviar** para los mensajes preparados. Si quieres que The Machine lea tus chats de Telegram, consulta [Chats de Telegram](telegram-chats.md).

Es opcional: la app móvil te envía las mismas tareas como notificaciones.

## Qué puede enviar

Solo los mensajes para ti. Si el mensaje es para otra persona, tendrás que dar tu visto bueno en la tarea.

## Conectarlo

No tienes que crear ni copiar nada: The Machine tiene un bot para todo el mundo.

1. En Ajustes, **Notificaciones**, pulsa **Conectar** junto a Telegram. Telegram abrirá el bot de The Machine.
2. Pulsa **Iniciar** en el bot en un plazo de 10 minutos.
3. Comprueba el nombre en Ajustes. Si no es el tuyo, pulsa **Deshacer**.

En una Machine alojada, también tienes **Conectar** en la página de configuración. Si usas tu propio ordenador, primero [vincula tu Machine a una cuenta](friends.md#a-machine-on-your-own-computer). ¿No aparece **Conectar**? Puede que tengas que actualizar tu Machine. Un bot propio funciona en cualquier caso.

Cada cuenta de Telegram solo puede vincularse a una Machine. Si la conectas a otra Machine, dejará de enviar mensajes a la anterior.

El bot de The Machine envía tus mensajes a través de nuestros servidores. Se cifran para tu Machine y se eliminan cuando llegan a ella, como máximo al cabo de 24 horas. Los mensajes que te envía tu Machine se reenvían, pero no se guardan. Si tu Machine está apagada, el bot te avisa de que tu mensaje está pendiente. Si usas un bot propio, los mensajes van directamente de tu Machine a Telegram. Telegram puede leer los mensajes que envíes a cualquier bot y los que recibas de él.

## Cambiar desde un bot propio

Tu bot sigue funcionando y nada cambia hasta que tú quieras. Para cambiar, pulsa **Usar el bot de The Machine** junto a Telegram en Ajustes, **Notificaciones**, y luego **Iniciar**. Si aparece el botón **Conectar** en Telegram, púlsalo.

A partir de entonces, recibirás las tareas nuevas en el bot de The Machine. Los mensajes más recientes del bot anterior tendrán un enlace al panel en lugar de los botones. Durante los primeros 10 minutos, puedes pulsar **Deshacer** para volver al bot anterior. Después, **Desconectar** desactiva el bot de The Machine y puedes volver a añadir el tuyo con su token.

## En su lugar, usa un bot propio

En una Machine alojada:

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En tu página de configuración, en **Añadir más cuando quieras**, abre Telegram y pulsa **Usar un bot propio**. Pega el token y pulsa **Añadir mi bot**.

Puedes añadirlo cuando quieras.

En tu propio ordenador, el instalador te lo pedirá. También puedes ejecutar `assistant telegram on` con tu ID de usuario de Telegram.

## Qué cambia en tu OpenClaw

Solo en tu propio ordenador y mientras tus tareas lleguen a través del bot de OpenClaw. El instalador configura dos cosas en OpenClaw, una sola vez, solo si no habías configurado ninguna, y te lo indica:

- Desactiva las vistas previas de enlaces (`channels.telegram.linkPreview`). De lo contrario, Telegram abre automáticamente el primer enlace de un mensaje antes de que lo pulses.
- Anota qué mensaje recibió respuesta (`logging.audit.messages`), si conectaste [Salud de tu Machine](gateway-log.md). La nota se queda en tu ordenador y no incluye el texto de los mensajes. Así puedes saber si algún mensaje se quedó sin respuesta.

Cámbialas cuando quieras: The Machine no volverá a configurarlas. Con un bot que solo use The Machine (más abajo), no necesita ninguna de las dos cosas ni las configura.

## Dale un bot propio a tus tareas

Cuando Telegram ya esté conectado mediante el bot de OpenClaw, The Machine puede tener un bot que solo use ella. Así, sus botones siempre funcionan y también puedes responder a **Pedir cambios** con un mensaje de voz.

1. En Telegram, escribe a @BotFather y envía /newbot. Copia el token que te dé.
2. En **Ajustes**, **Notificaciones**, junto a Telegram, pulsa **Configurar** o **Usar un bot propio**, pega el token y pulsa **Conectar**.
3. Pulsa **Abrir Telegram** y, en el bot nuevo, pulsa Iniciar. Solo tú puedes hacerlo: tu bot no responde a nadie más.

A partir de entonces, las tareas nuevas, los recordatorios y las preguntas llegarán a ese bot. Los mensajes más recientes del bot anterior tendrán un enlace al panel en lugar de los botones. No tienes que cambiar nada más en @BotFather.

## Pregúntale lo que quieras

En el bot de The Machine o en el tuyo, escribe o di lo que quieras saber: «¿Qué le prometí a Sam?». Busca en tus mensajes, reuniones, personas y tareas.

- El trabajo se convierte en una tarea y empieza de inmediato: «Escríbele a Sam que el viernes me va bien». El resultado llega por Telegram. No se envía nada sin tu visto bueno.
- Fotos y archivos: envía uno junto con tu pregunta, o reenvía un mensaje y di qué quieres hacer con él.
- Pegatinas: envía un corazón, como pegatina o simplemente con el emoji, y recibirás una pegatina de su propio paquete de pegatinas de robots. También puedes pedir una: «Mándame una pegatina de fiesta». Si no encuentra ninguna que encaje, o le envías una mientras espera una respuesta, la mandará al chat. Un 👍 que escribas puede contar como un sí, pero una pegatina nunca.
- Reacciones, disponibles para algunas personas mientras se prueban: reacciona a una respuesta y también aparecerá en la app. Si reaccionas a una pregunta, tu reacción cuenta como respuesta. Lo que añadas en la app no aparecerá en Telegram. Consulta [Reacciona con un emoji](main-chat.md#react-with-an-emoji).
- Si tu Machine se está reiniciando o Telegram no funciona, recibirás la respuesta cuando vuelvan a estar disponibles. Si la respuesta se corta mientras se envía, tu Machine te avisará de que quizá no te haya llegado.
- Para continuar, solo tienes que escribir. Es la misma conversación que [Chat](main-chat.md) en la app, donde se conserva hasta que la elimines. Envía /new para empezar de nuevo.

Qué puedes preguntarle y algunos ejemplos: [Pregúntale a The Machine en Slack y Telegram](ask-in-chat.md).

**Desconectar**, en el mismo sitio, vuelve al bot anterior y elimina el token de tu Machine.

## Eliminarlo

- Bot de The Machine: pulsa **Desconectar** junto a Telegram en **Ajustes**, **Notificaciones**, o envía /disconnect al bot.
- Tu bot propio en una Machine alojada: pulsa **Desconectar Telegram** en tu página de configuración. El bot y su token se eliminan de tu Machine.
- Tu bot propio en tu ordenador: `assistant telegram off`. Añade `--remove-bot` para que también se olvide del bot.

## Elimina tu bot en Telegram

Escribe a @BotFather, envía /deletebot y elige tu bot.
