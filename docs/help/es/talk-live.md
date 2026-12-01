---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando dices que sí.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: eff30f82125089cc
---
## Empieza una conversación

En el chat de una tarea, toca la onda que aparece junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine responde en voz alta. Háblale por encima para interrumpirla.

Conoce esta tarea: sus mensajes, su borrador y su chat. También puede consultar tus otras tareas. Di «márcala como hecha», «pospónla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha el idioma de la app y los idiomas que aparecen en la lista de tu navegador. No responde a toses, ruidos ni a otros idiomas, que tampoco aparecen en la transcripción.

La barra incluye **Silenciar** y **Finalizar**. Despídete y la conversación terminará sola. Dura hasta 10 minutos y muestra una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (en el menú, si estás en un móvil). The Machine te dice cuántas tareas están pendientes y va una por una con las de **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea en la que estás aparece arriba, junto con su borrador y **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para…» para añadir una sin perder tu sitio.

Pregúntale por una persona, organización, proyecto, reunión o promesa. Lo buscará y te lo mostrará. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral lo hace.

Mientras tanto, puedes ir a otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, continúa en segundo plano. En iPhone, se detiene cuando sales de la app.

## Pide cosas y di que sí para enviar

Pide algo, por ejemplo: «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito tú. El chat sigue sus reglas habituales.

El chat también puede buscar cosas, como el horario de apertura de una tienda. Te muestra que está trabajando y puedes seguir hablando. Cuando tiene la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta, incluido el destinatario, el asunto y el texto, y pregunta algo como «¿Envío esta respuesta a Sam por correo?». Puedes tener el móvil en el bolsillo. Di un sí claro, como «sí, envíala», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si el borrador cambia, lo vuelve a leer y te pregunta de nuevo. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no dices claramente que sí, no se envía nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todos los que estén listos» y dirá todos los destinatarios en una sola pregunta. Con un sí, los envía todos.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado». La tarea muestra **Enviado a** esa persona y la hora. Si no se ha podido enviar, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras. Lo comprobará, no lo supondrá.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de errores, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, ve a **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparece en el chat de la tarea, debajo de una línea que dice **Habló en vivo**, para que puedas consultarlo después.

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: está incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio pasa directamente del navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes de tu navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes de tu ordenador. En Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: inténtalo de nuevo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que hayas dicho seguirá en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
