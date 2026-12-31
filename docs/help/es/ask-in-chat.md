---
title: Pregúntale a The Machine en Slack y Telegram
area: connections
summary: Pregunta por tus mensajes, reuniones y contactos, o encarga tareas desde un chat de Slack o Telegram.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: 0478c5f8f9055e20
---
## Qué puedes preguntar

Escribe como lo harías a una asistente que conoce tus mensajes, reuniones, notas y contactos:

- «¿Qué tengo en mi lista?» te dice cuántas tareas hay en **Para ti** y cuáles son las cinco más importantes.
- «¿Qué fue lo último que me pidió mi hermana?» o «¿Quién es Kim?» se responde con tus propios mensajes.
- «Crea una tarea con esto», «pospónla hasta el viernes» o «marca la segunda como hecha» se hace al momento.
- «Escríbele a Sam que el viernes me va bien» se convierte en una tarea y The Machine se pone con ello. El borrador aparece en el chat.

Recuerda los últimos mensajes, así que puedes continuar sin más: «¿Y cuándo es eso?». Pregúntale «¿Cómo lo sabes?» y te cuenta en qué se basa su respuesta, por ejemplo, en un correo de diciembre o en algo que le contaste una vez a ChatGPT.

## Dónde escribir

En Slack, escríbele directamente a The Machine o menciónala en un canal. Si solo escribís los dos en un hilo, no tienes que volver a mencionarla. Está disponible para algunos equipos mientras está en pruebas: [Slack](slack.md#the-machine-in-slack) explica cómo añadirla.

En Telegram, escribe al [bot de The Machine o al tuyo](telegram.md#ask-it-anything). Responde solo con información de tu Machine y solo a ti.

## Quién lee la respuesta

En un canal de Slack, la respuesta aparece donde preguntaste, se basa en todo lo que puedes consultar y cualquiera del canal puede leerla. Añade «dímelo en privado» para recibirla en un mensaje directo.

Cada persona recibe respuestas solo de su propia Machine. Es posible que los administradores de Slack de tu empresa puedan exportar los mensajes directos.

## Qué hace sin preguntarte

Responde y cambia tus tareas cuando se lo indicas. No envía nada a nadie sin tu visto bueno: primero te muestra el borrador completo y tú lo apruebas.

## Cómo detenerla

Pulsa **Detener** debajo de **Me pongo con ello** en Slack, o abre la tarea en la app y detenla allí. En Telegram, envía /new para empezar de nuevo.

Para quitar el bot de un espacio de trabajo de Slack, el propietario o un administrador del Fleet lo elimina en los Ajustes del Fleet, en la página de tu cuenta. Para Telegram, consulta [Cómo quitarlo](telegram.md#remove-it).

## Información útil

- Si una respuesta tarda, te dirá que sigue buscando. Si tu Machine se reinicia, la respuesta llegará después.
- Añade una imagen, un PDF, un escaneo o un archivo de Office o de texto a tu mensaje y también lo leerá. Si la tabla es larga, revisa todas las filas y te calcula los totales. En Slack, esto solo funciona si el espacio de trabajo permite que el bot lea archivos. Si no, te propone crear una tarea con un enlace a tu mensaje, siempre que tengas conectado tu propio Slack.
- Si el resultado es largo, muestra la primera parte y un enlace a la tarea con el resto.
