---
title: Hablar en directo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando dices que sí.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 107ec0366c3a16a5
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Habla por encima para interrumpirla.

Conoce esta tarea: sus mensajes, borrador y chat, y puede consultar tus otras tareas. Di «marca esto como hecho», «pospónla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas se basan en la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la aplicación y en los idiomas que indica tu navegador. No responde a toses, ruidos ni a otros idiomas, y estos no aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Finalizar**. Di adiós y la conversación terminará automáticamente. Cada conversación dura hasta 10 minutos. Durante el último minuto, verás una cuenta atrás. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (o en el menú, si usas un móvil). The Machine te dice cuántas tareas tienes pendientes y va revisando una a una las que aparecen en **Para ti**, en el orden de la lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea activa aparece arriba, con su borrador y la opción **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea aparece en su chat. Cuando haya una pausa, mencionará las tareas nuevas. Di «añade una tarea sobre...» para añadir una sin perder tu sitio.

Al limpiar el spam o las newsletters, nombra cada correo en pocas palabras y te pregunta qué quieres hacer. Responde como lo harías con una persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Repite tus elecciones y solo las guarda cuando das un sí claro, por ejemplo, al decir **Guardar elección**. Antes de eso, no cambia nada.

Si hay un paso que no puede hacer por voz, como elegir Conservar o Cancelar en una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y sigue adelante. Marcar una tarea como hecha y posponerla sí funciona.

Pregúntale por una persona, organización, proyecto, reunión o promesa. Lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar los mensajes según quién los envió y cuándo. También puede descartar, cambiar el nombre o reabrir tareas, incluidas las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te da la respuesta.

Recuerda tus conversaciones anteriores. Pregúntale «¿qué decidí sobre el encuentro fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, continúa en segundo plano. En iPhone, se detiene cuando sales de la aplicación.

## En tu reloj

En un reloj Wear OS vinculado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj, que se activa manteniéndolo pulsado, inicia la función Hablar completa de la barra lateral: revisa las tareas de **Para ti** una por una y gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informa de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o unos auriculares Bluetooth conectados, si los hay. La sesión en directo funciona en la aplicación del móvil vinculado. Si el móvil no está conectado, el reloj muestra **El móvil no está conectado** y no inicia la conversación.

Hablar en el reloj no cuenta como haber visto un borrador en pantalla. Para leerlo tú, ábrelo en el móvil o en el ordenador.

El envío sigue exactamente las mismas reglas: se leen los borradores completos en voz alta, con cada destinatario en CC o CCO, el asunto, los archivos y el texto; hace falta un sí claro; la cuenta atrás de **Deshacer** aparece en la pantalla del reloj y también funciona por voz; y los borradores demasiado largos esperan en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando dices adiós. Consulta [App de Wear OS para el reloj](wear-os.md).

## Pide cosas y envía cuando des el visto bueno

Pide algo, por ejemplo, «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar cosas, como el horario de una tienda. Te indica que está buscando y puedes seguir hablando. Cuando encuentra la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Si quieres enviar un borrador, díselo. The Machine lo lee en voz alta, incluidos los destinatarios en CC y CCO, el asunto, los archivos y el texto, y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Di que sí claramente, por ejemplo, «sí, envíalo», y se enviará el borrador.

- Envía exactamente el borrador que ha leído. Si se deja fuera a alguien, un destinatario en CC o CCO, un archivo, una cantidad, un «no» o el destino de un enlace, no se envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda pendiente en la pantalla. Si el borrador cambia, vuelve a leerlo y te lo consulta.
- Si el borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda pendiente en la pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no se envía nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todos los que están listos» y nombrará a todos en una sola pregunta. Con un sí, los envía todos.
- Después de que des el sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se envía, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si no se ha podido enviar, Hablar te explica por qué. Puedes preguntar «¿se ha enviado?» en cualquier momento: lo comprueba, no lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, como al elegir **Hazlo**. Di «informa de un error» para enviar un informe de errores, como al elegir **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparece en el chat de la tarea, debajo de una línea que indica **Habló en vivo**, para que puedas volver a leerlo más tarde.

## Qué necesitas

Hablar en directo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** puedes ver si Hablar en directo está listo. Si no tienes OpenAI, no aparece la onda. El audio pasa directamente del navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la aplicación de escritorio, actívalo en los ajustes del ordenador. En un Mac, ve a Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra aplicación lo esté usando. Ciérrala e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en directo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en directo ha perdido la conexión**: vuelve a empezar. Lo que has dicho sigue en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
