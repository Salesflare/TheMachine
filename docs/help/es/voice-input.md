---
title: Entrada de voz
area: cards
summary: Habla en vez de escribir. Lo que dices aparece en el cuadro de mensaje para que lo revises. No se envía nada.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2286de272ef11d1e
---
## Habla en vez de escribir

Pulsa el micrófono en un cuadro de mensaje: el chat de una tarea, **Nueva tarea**, **Ayuda** o el cuadro para cambiar un borrador. Habla y luego pulsa la marca de verificación. También puedes mantener pulsado el micrófono mientras hablas y soltarlo cuando termines.

Mientras escucha, el cuadro muestra un temporizador y lo que ha entendido hasta el momento. Pulsa la cruz para detener la grabación sin guardar nada. La grabación se detiene automáticamente al cabo de 2 minutos.

El texto aparece en el cuadro, donde estuviera el cursor. No se envía nada: léelo, cambia lo que quieras y envíalo tú.

## Adónde va tu voz

Elige una opción en **Ajustes**, **General**, en **Entrada de voz**. Allí aparece una frase breve que indica cuál está en uso.

- **Automático** (opción predeterminada): OpenAI lo pasa a texto cuando tu Machine usa OpenAI (con una clave de OpenAI o un plan de ChatGPT que permite usar audio). De lo contrario, tu Machine lo hace por su cuenta y la grabación no sale de ella.
- **En esta Machine**: siempre en tu Machine, aunque OpenAI esté configurado.
- **Con OpenAI**: siempre con OpenAI.

La grabación se elimina en cuanto vuelve el texto.

## Preparativos

Para convertir voz en texto por su cuenta, tu Machine primero descarga un modelo de voz (de 150 a 500 MB) en segundo plano, cuando no está ocupada. Mientras tanto, Ajustes muestra **Preparándose (en segundo plano)**. Este paso se omite cuando se usa OpenAI.

Hasta entonces, **Automático** usa el reconocimiento de voz del navegador, si lo tiene, y lo indica debajo del cuadro. Algunos navegadores envían la grabación a su fabricante. Si eliges **En esta Machine**, la grabación queda en espera y el cuadro muestra «Preparando la entrada de voz…» con el tiempo restante.

## Ajustes

- **Pasado a texto**: **Automático**, **En esta Machine** o **Con OpenAI**.
- **Precisión** (solo en tu Machine): **Más preciso** funciona mejor en la mayoría de los idiomas. **Más rápido** tarda menos, pero comete más errores; es la opción predeterminada en una Machine estándar.
- **Idioma**: **Detectar** funciona con todos los idiomas de la app. Si eliges el tuyo, será un poco más rápido.

Para hablar con The Machine en voz alta, consulta [Hablar en directo](talk-live.md).

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador. En la app móvil, está en los permisos de la app.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha encontrado ningún micrófono**: conecta uno y vuelve a intentarlo.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Ciérrala y vuelve a intentarlo.
- **No se puede conectar con tu Machine**: la grabación se conserva y se transcribe cuando tu Machine vuelva a estar disponible. Para intentarlo antes, pulsa **Probar ahora**.
- **No he entendido nada**: acércate al micrófono o habla un poco más.
