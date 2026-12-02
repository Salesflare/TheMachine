---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando dices que sí.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c29de216450f0302
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Habla por encima para interrumpirla.

Conoce esta tarea: sus mensajes, borrador y chat. También puede consultar tus otras tareas. Di «marca esto como hecho», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Los horarios siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que aparecen en tu navegador. Si toses, hay ruido o hablas en otro idioma, no responde ni lo incluye en la transcripción.

La barra tiene **Silenciar** y Terminar. Despídete y la conversación terminará sola. Puede durar hasta 10 minutos. Durante el último minuto, verás una cuenta atrás. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si usas un móvil. The Machine te dice cuántas tareas están pendientes y va una por una con las de **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando está lista una tarea que aparecía como **Preparando…**.

Hablar tiene su propia página: la tarea en la que está aparece arriba, junto con su borrador y **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Te avisa de las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder tu sitio.

Pregúntale por una persona, organización, proyecto, reunión o promesa, y lo buscará y te lo mostrará. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Si le preguntas otra cosa, le pasa la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda las conversaciones anteriores contigo. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo puedes hacerlo con Hablar en la barra lateral.

Mientras tanto, puedes ir a otras páginas: la barra sigue abajo y **Hablar** te lleva de vuelta. Esta conversación puede durar hasta 30 minutos. Continúa en segundo plano en ordenadores y Android. En iPhone, se detiene cuando la app deja de estar en pantalla.

## Pide algo y confirma antes de enviar

Pídele algo, por ejemplo, «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito tú. El chat sigue las reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te muestra que está trabajando y puedes seguir hablando. Cuando tiene la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta, incluidos el destinatario, todas las personas en Cc y Cco, el asunto, los archivos y el texto, y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes tener el móvil en el bolsillo. Di que sí claramente, por ejemplo, «sí, envíala», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si omite a alguien, una persona en Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no se envía nada y te dice qué ha omitido. Si omite algo dos veces, el borrador se queda en pantalla para que lo revises. Si el borrador cambia, lo lee y vuelve a preguntarte.
- Si un borrador es demasiado largo para leerlo en voz alta, se queda en pantalla para que lo revises: más de 4.000 caracteres o más de 20 personas. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no dices claramente que sí, no se envía nada.
- No vuelve a leer un borrador que ya hayas visto o escuchado. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todas las tareas listas» y mencionará a todas las personas en una sola pregunta. Con un sí, las enviará todas.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se envía, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si falla, Hablar te dice por qué. Puedes preguntar «¿se ha enviado?» en cualquier momento: lo comprueba, no lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de error, como con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas se añade al chat de la tarea, bajo una línea de **Habló en vivo**, para que puedas volver a leerlo más tarde.

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Iniciar sesión en ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está lista. Si no tienes OpenAI, no aparece la onda. El audio va directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes de tu navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes de tu ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: inténtalo de nuevo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que hayas dicho se queda en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
