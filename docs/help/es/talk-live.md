---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu aprobación.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 99c9722a23f544dd
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como en una llamada. The Machine responde en voz alta. Háblale por encima para interrumpirla.

Conoce esta tarea: sus mensajes, el borrador y el chat, y puede consultar tus otras tareas. Di «márcala como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas se ajustan a la zona horaria de tu [Horario laboral](work-hours.md).

Escucha el idioma de la app y los idiomas que aparecen en tu navegador. Si toses, hay ruido o hablas en otro idioma, no responde y eso no aparece en la transcripción.

La barra tiene **Silenciar** y **Finalizar**. Despídete y la conversación terminará sola. Dura hasta 10 minutos, con una cuenta atrás durante el último minuto. Empieza otra vez para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (en el menú, si usas un móvil). The Machine te dice cuántas tareas hay pendientes y va pasando por las de **Para ti** una a una, en el orden en que aparecen en tu lista. Te avisa cuando una tarea marcada como **Preparando…** esté lista.

Hablar tiene su propia página: la tarea actual aparece arriba, con su borrador y **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecha o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Cuando haya una pausa, te avisará de las tareas nuevas. Di «añade una tarea para…» para añadir una sin perder el hilo.

Al limpiar correo no deseado o boletines, nombra cada correo en pocas palabras y te pregunta qué quieres hacer. Responde como lo harías con una persona: «todo es correo no deseado», «conserva el segundo» o «saltar» para dejarlo como está. Te repite lo que has elegido y solo lo guarda cuando lo confirmas claramente, por ejemplo, con **Guardar elección**. No cambia nada antes de eso.

Si hay algún paso que no puede hacer por voz, como Mantener o Cancelar una suscripción, iniciar sesión o copiar un borrador, te dirá que tienes que hacerlo en la pantalla y seguirá adelante. Marcar como hecha y posponer sí funcionan.

Pregúntale por una persona, organización, proyecto, reunión o promesa, y lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Si le preguntas otra cosa, pasará la pregunta al chat de una tarea nueva y te dará la respuesta.

Recuerda tus conversaciones anteriores con ella. Pregúntale «¿qué decidí sobre el encuentro fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, sigue en segundo plano. En iPhone, se detiene cuando sales de la app.

## En tu reloj

En un reloj Wear OS vinculado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj, que se activa con una pulsación larga, inicia Hablar de la barra lateral completa: recorre las tareas de **Para ti** una a una y gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informar de un error». Si abres una tarea en el reloj, también encontrarás **Hablar** para hablar solo sobre esa tarea.

El audio se reproduce por el micrófono y el altavoz del reloj, o por unos auriculares Bluetooth conectados, si los hay. La sesión en vivo funciona en la app del teléfono vinculado. Si el teléfono no está conectado, el reloj muestra **Teléfono desconectado** y no inicia la sesión.

El envío sigue exactamente las mismas reglas: lee los borradores completos en voz alta, incluidos todos los Cc, Bcc, el asunto, los archivos y el texto; hace falta una confirmación clara; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz; y los borradores demasiado largos esperan a que los revises en la pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando te despides. Consulta [App para relojes Wear OS](wear-os.md).

## Pide cosas y confirma antes de enviar

Pídele algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine lo pasa al chat de la tarea como si lo hubieras escrito tú. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te indica que está buscando y puedes seguir hablando. Cuando encuentra la respuesta, The Machine te la cuenta y te dice dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, todos los Cc y Bcc, el asunto, los archivos y el texto) y te pregunta, por ejemplo: «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Da una confirmación clara, como «sí, envíala», y se enviará el borrador.

- Envía exactamente el borrador que ha leído. Si se ha dejado fuera a una persona, un Cc o Bcc, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si se lo deja fuera dos veces, el borrador queda pendiente para que lo revises en la pantalla. Si el borrador cambia, lo lee y vuelve a pedirte confirmación.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4,000 caracteres o más de 20 personas), queda pendiente para que lo revises en la pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das una confirmación clara, no se envía nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo te pregunta, por ejemplo: «¿Se lo envío a Pat?».
- Di «envía todos los que están listos» y nombrará a todas las personas en una sola pregunta. Con una confirmación, los envía todos.
- Después de que confirmes, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si no se ha podido enviar, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, igual que con **Hazlo**. Di «informar de un error» para enviar un informe de error, como al tocar **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, debajo de una línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Iniciar sesión en ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** puedes ver si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio pasa directamente del navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: inténtalo de nuevo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que se haya dicho sigue en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
