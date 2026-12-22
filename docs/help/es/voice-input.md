---
title: Entrada de voz
area: cards
summary: Habla en vez de escribir. Lo que dices aparece en el cuadro de mensaje para que lo revises. No se envía nada.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: e1ae832497bfb5fc
---
## Habla en vez de escribir

Toca el micrófono en un cuadro de mensaje: el chat de una tarea, **Nueva tarea**, **Ayuda** o el cuadro para cambiar un borrador. Habla y luego toca la marca de verificación. También puedes mantener pulsado el micrófono mientras hablas y soltarlo cuando termines.

Mientras escucha, el cuadro muestra un temporizador y lo que ha entendido hasta el momento. Toca la X para detener la grabación sin guardar nada. La grabación se detiene automáticamente al cabo de 2 minutos.

El texto aparece en el cuadro, donde estaba el cursor. No se envía nada: léelo, cambia lo que quieras y envíalo tú.

## Adónde va tu voz

Elige la opción en **Ajustes**, **General**, en **Entrada de voz**. Debajo se indica cuál está en uso.

- **Automático** (opción predeterminada): OpenAI lo convierte en texto cuando tu Machine usa OpenAI (una clave de OpenAI o un plan de ChatGPT que permita usar audio). Si no, tu Machine lo hace por sí misma y la grabación no sale de ella.
- **En esta Machine**: siempre se procesa en tu Machine, aunque OpenAI esté configurado.
- **Con OpenAI**: siempre lo procesa OpenAI.

La grabación se elimina en cuanto el texto está listo.

## Preparación

Para convertir voz en texto por sí misma, tu Machine primero descarga un modelo de voz (de 150 a 500 MB) en segundo plano, cuando no está ocupada. Mientras tanto, en Ajustes aparece **Preparándose (en segundo plano)**. Se omite este paso cuando se usa OpenAI.

Hasta entonces, **Automático** usa el reconocimiento de voz de tu navegador, si lo tiene, y lo indica debajo del cuadro. Algunos navegadores envían la grabación a la empresa que los creó. Si eliges **En esta Machine**, la grabación espera y el cuadro muestra «Preparando la voz…» con el tiempo que queda.

## Ajustes

- **Pasado a texto**: **Automático**, **En esta Machine** o **Con OpenAI**.
- **Precisión** (solo en tu Machine): **Más preciso** funciona mejor con la mayoría de los idiomas. **Más rápido** tarda menos, pero comete más errores. Es la opción predeterminada en una Machine Standard.
- **Idioma**: **Detectar** funciona con todos los idiomas de la app. Elegir el tuyo es un poco más rápido.
- **Tu voz** (solo si está activado el experimento de etiquetas de voz para [Escuchar todo el día](wear-os.md#listen-all-day)): lo que tu Machine ha aprendido de tus clips, para que sus notas identifiquen lo que has dicho. **Eliminar** hace que lo olvide.

Si prefieres hablar en voz alta con The Machine, consulta [Hablar en directo](talk-live.md).

## Si no funciona

Si no pasa nada al tocar el micrófono, empieza por las dos primeras opciones.

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador. En la app móvil, está en los permisos de la app.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se encuentra ningún micrófono**: conecta uno y vuelve a intentarlo.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app y vuelve a intentarlo.
- **No se puede conectar con tu Machine**: la grabación se conserva y se transcribe cuando tu Machine vuelva a estar disponible. Para intentarlo antes, toca **Probar ahora**.
- **No he entendido nada**: habla más cerca del micrófono o durante un poco más de tiempo.
