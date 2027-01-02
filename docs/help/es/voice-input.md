---
title: Entrada de voz
area: cards
summary: Habla en vez de escribir. Lo que digas aparecerá en el cuadro del mensaje para que lo revises. No se enviará nada.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 833b6191a6ca804a
---
## Habla en vez de escribir

Toca el micrófono en un cuadro de mensaje: el chat de una tarea, **Nueva tarea**, **Ayuda** o el cuadro para editar un borrador. Habla y toca la marca de verificación. También puedes mantener pulsado el micrófono mientras hablas y soltarlo cuando termines.

Mientras escucha, el cuadro muestra un temporizador y lo que ha entendido hasta el momento. Toca la X para detener la grabación sin guardar nada. La grabación se detiene automáticamente a los 2 minutos.

El texto aparece en el cuadro, donde estuviera el cursor. No se envía nada: léelo, cambia lo que quieras y envíalo tú.

## Adónde va tu voz

Elige dónde se procesa en **Ajustes**, **General**, en **Entrada de voz**. Una línea breve indica cuál se está usando.

- **Automático** (opción predeterminada): OpenAI lo convierte en texto cuando tu Machine usa OpenAI (una clave de OpenAI o un plan de ChatGPT que permita usar audio). En caso contrario, tu Machine lo hace por sí misma y la grabación no sale de ella.
- **Con Microsoft Azure**: en una Machine alojada sin OpenAI, o con tu propia clave de Azure para Hablar en directo, **Automático** puede preguntarte una vez si puede enviar lo que dices a Microsoft Azure para convertirlo en texto. No guardamos el audio. Los mensajes de voz que envíes a tu propio bot de Telegram y las notas de voz de WhatsApp también se procesan así, hasta 300 minutos al mes. Después, tu Machine se encarga hasta el día 1. Con tu propia clave no hay ese límite. Elige **Dejarlo en esta Machine** y no se envía nada a Azure. [Escuchar todo el día](wear-os.md#listen-all-day) nunca envía audio a Azure.
- **En esta Machine**: siempre en tu Machine, incluso si tienes OpenAI configurado. También se aplica a los mensajes de voz que envíes a [tu bot de Telegram](telegram.md).
- **Con OpenAI**: siempre con OpenAI.

Si no usas OpenClaw, primero se utiliza un modelo de voz a texto que hayas indicado para tu propia dirección de IA, una vez que haya transcrito una grabación de prueba breve. En ese caso, un plan de ChatGPT por sí solo no basta, así que lo hace tu Machine.

La grabación se elimina en cuanto vuelve el texto.

## Preparación

Para convertir la voz en texto en tu Machine, primero descarga un modelo de voz (de 40 a 500 MB) en segundo plano, cuando está inactiva. Mientras tanto, en **Ajustes** aparece **Preparándose (en segundo plano)**. Se omite este paso si se usa OpenAI.

Hasta entonces, **Automático** usa el reconocimiento de voz integrado en el navegador, si lo tiene, y lo indica debajo del cuadro. Algunos navegadores envían la grabación a quien los ha creado. Si eliges **En esta Machine**, la grabación espera y el cuadro muestra «Preparando la voz…» con el tiempo restante.

## Ajustes

- **Pasado a texto**: **Automático**, **En esta Machine** o **Con OpenAI**.
- **Precisión** (en tu Machine, si tiene más de un modelo): **Más preciso** funciona mejor para la mayoría de los idiomas. **Más rápido** tarda menos, pero comete más errores, y es la opción predeterminada en una Machine Estándar.
- **Idioma**: **Detectar** funciona con todos los idiomas de la app. Elegir el tuyo es un poco más rápido.
- **Tu voz** (solo con el experimento de etiquetas de voz activado para [Escuchar todo el día](wear-os.md#listen-all-day)): lo que tu Machine ha aprendido de tus clips, para que sus notas distingan qué has dicho tú. **Eliminar** hace que lo olvide.

Para hablar en voz alta con The Machine, consulta [Hablar en directo](talk-live.md).

## Si no funciona

Si al tocar el micrófono no pasa nada, empieza por las dos primeras opciones.

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador. En la app móvil, está en los permisos de la app.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha encontrado ningún micrófono**: conecta uno e inténtalo de nuevo.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Ciérrala e inténtalo de nuevo.
- **No se puede conectar con tu Machine**: la grabación se conserva y se transcribe cuando tu Machine vuelva a estar disponible. Para intentarlo antes, toca **Probar ahora**.
- **No he oído nada**: acércate al micrófono o habla un poco más.
