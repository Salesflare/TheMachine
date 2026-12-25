---
title: Entrada de voz
area: cards
summary: Habla en vez de escribir. Lo que digas aparecerá en el cuadro del mensaje para que lo revises. No se enviará nada.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 9dc9d7a919be8e9e
---
## Habla en vez de escribir

Toca el micrófono en un cuadro de mensaje: el chat de una tarea, **Nueva tarea**, **Ayuda** o el cuadro para editar un borrador. Habla y luego toca la marca de verificación. También puedes mantener pulsado el micrófono mientras hablas y soltarlo cuando termines.

Mientras escucha, el cuadro muestra un temporizador y lo que ha entendido hasta el momento. Toca la cruz para detener la grabación sin guardar nada. La grabación se detiene automáticamente después de 2 minutos.

El texto aparece en el cuadro, donde estuviera el cursor. No se envía nada: léelo, cambia lo que quieras y envíalo tú.

## Adónde va tu voz

Elige esta opción en **Ajustes**, **General**, en **Entrada de voz**. Debajo se indica cuál está en uso.

- **Automático** (opción predeterminada): OpenAI lo convierte en texto cuando tu Machine usa OpenAI (con una clave de OpenAI o un plan de ChatGPT que permita usar audio). Si no, tu Machine lo hace por su cuenta y la grabación nunca sale de ella.
- **En esta Machine**: siempre en tu Machine, incluso si OpenAI está configurado.
- **Con OpenAI**: siempre con OpenAI.

La grabación se elimina en cuanto el texto está listo.

## Preparación

Para convertir voz en texto por su cuenta, tu Machine descarga primero un modelo de voz (de 150 a 500 MB) en segundo plano, cuando no la estás usando. Mientras tanto, en Ajustes aparece **Preparando (en segundo plano)**. Si se usa OpenAI, no hace falta descargarlo.

Hasta entonces, **Automático** usa el reconocimiento de voz de tu navegador, si lo tiene, y lo indica debajo del cuadro. Algunos navegadores envían la grabación a sus desarrolladores. Si has elegido **En esta Machine**, la grabación queda a la espera y el cuadro muestra «Preparando la voz…» junto con el tiempo restante.

## Ajustes

- **Pasado a texto**: **Automático**, **En esta Machine** o **Con OpenAI**.
- **Precisión** (solo en tu Machine): **Más preciso** funciona mejor en la mayoría de los idiomas. **Más rápido** tarda menos, pero comete más errores. Es la opción predeterminada en una Machine estándar.
- **Idioma**: **Detectar** funciona con todos los idiomas de la app. Elegir el tuyo es un poco más rápido.
- **Tu voz** (solo si está activado el experimento de etiquetas de voz de [Escucha todo el día](wear-os.md#listen-all-day)): lo que tu Machine ha aprendido de tus clips, para que sus notas puedan indicar lo que has dicho. **Eliminar** borra esa información.

Para hablar en voz alta con The Machine, consulta [Hablar en directo](talk-live.md).

## Si no funciona

Si no pasa nada al tocar el micrófono, empieza por las dos primeras opciones.

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador. En la app del móvil, está en los permisos de la app.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha encontrado ningún micrófono**: conecta uno y vuelve a intentarlo.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app y vuelve a intentarlo.
- **No se puede conectar con tu Machine**: la grabación se conserva y se transcribe cuando tu Machine vuelve a estar disponible. Para intentarlo antes, toca **Probar ahora**.
- **No he entendido nada**: acércate al micrófono o habla un poco más.
