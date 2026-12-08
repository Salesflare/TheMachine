---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador después de que le des el visto bueno.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 31683e45e9bfc9bc
---
## Inicia una conversación

En el chat de una tarea, toca la onda que aparece junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Puedes hablar por encima para interrumpirla.

Conoce esta tarea: sus mensajes, su borrador y su chat. También puede consultar tus otras tareas. Di «márcala como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas se basan en la zona horaria de tu [Horario laboral](work-hours.md).

Escucha el idioma de la app y los idiomas que aparecen en la lista de tu navegador. No responde a toses, ruido ni otros idiomas, y estos no aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Terminar**. Si te despides, la conversación termina automáticamente. Puede durar hasta 10 minutos. Durante el último minuto, aparece una cuenta atrás. Inicia otra conversación para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si estás en un móvil. The Machine te dice cuántas tareas tienes pendientes y va pasando una por una por las de **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando está lista una tarea que aparece como **Preparando…**.

Hablar tiene su propia página: la tarea en la que estás aparece arriba, junto con su borrador y **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Cuando haya una pausa, te menciona las tareas nuevas. Di «añade una tarea para...» para añadir una sin perder el hilo.

Pregunta por una persona, organización, proyecto, reunión o promesa: lo buscará y te lo mostrará. Puede leer los mensajes que aparecen justo antes y después de uno, o enumerar los mensajes según quién los haya enviado y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluidas las de **Hecho / descartado**. Si le preguntas otra cosa, pasa la pregunta al chat de una tarea nueva y te da la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregunta «¿qué decidí sobre la jornada fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo la opción Hablar de la barra lateral lo hace.

Mientras tanto, puedes ir a otras páginas: la barra permanece abajo y **Hablar** te lleva de vuelta. Esta conversación puede durar hasta 30 minutos. Sigue en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la app.

## En tu reloj

En un reloj Wear OS emparejado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj, al mantenerlo pulsado, inicia Hablar de la barra lateral con todas sus funciones. Recorre las tareas de **Para ti** una por una y permite gestionar borradores, búsquedas, conversaciones anteriores, «hazlo» e «informa de un error». Si abres una tarea en el reloj, también puedes tocar **Hablar** para hablar solo sobre esa tarea.

El audio se reproduce con el micrófono y el altavoz del reloj, o con unos auriculares Bluetooth conectados, si los hay. La sesión en vivo se ejecuta en la app del móvil emparejado. Si el móvil no está conectado, el reloj muestra **Teléfono sin conexión** y no inicia la sesión.

El envío sigue exactamente las mismas reglas: los borradores se leen completos, con cada Cc, Bcc, asunto, archivo y texto. Hace falta un sí claro. **Deshacer** muestra una cuenta atrás en la pantalla del reloj y también por voz. Si el borrador es demasiado largo, tendrás que revisarlo en la pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La sesión sigue aunque la pantalla esté apagada y termina cuando te despides. Consulta [App de Wear OS para el reloj](wear-os.md).

## Pide cosas y da el visto bueno para enviar

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito tú. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te muestra que está buscando y puedes seguir hablando. Cuando encuentra la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta, con el destinatario, cada Cc y Bcc, el asunto, los archivos y el texto, y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Di que sí claramente, por ejemplo «sí, envíala», y se enviará el borrador.

- Envía exactamente el borrador que ha leído. Si se ha dejado fuera a alguien, un Cc o Bcc, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué se ha dejado. Si no lo entiende dos veces, el borrador queda pendiente en la pantalla. Si el borrador cambia, vuelve a leerlo y a pedirte confirmación.
- Si el borrador es demasiado largo para leerlo en voz alta, es decir, tiene más de 4.000 caracteres o más de 20 personas, queda pendiente en la pantalla. Una pregunta caduca si no respondes en un plazo de 3 minutos.
- Si no dices que sí claramente, no se envía nada.
- Si ya has visto u oído un borrador, no vuelve a leerlo. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todos los que estén listos» y te dirá los nombres en una sola pregunta. Con un sí los envía todos.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshazlo» o «espera».
- Cuando se envía, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si no se ha podido enviar, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de error, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, ve a **General** y, en **Entrada de voz**, elige una **Voz**. Toca el botón de reproducción para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparece en el chat de la tarea, bajo la línea **Habló en vivo**, para que puedas leerlo más tarde.

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Iniciar sesión en ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** puedes ver si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes de tu navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Ciérrala y vuelve a intentarlo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que has introducido la clave de OpenAI y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a iniciarlo. Lo que hayas dicho seguirá en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
