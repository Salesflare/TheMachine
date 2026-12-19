---
title: Habla en vivo
area: cards
summary: Una conversación por voz con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando dices que sí.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: cfbde93b139101d7
---
## Empieza una conversación

En el chat de una tarea, toca la onda que aparece junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Interrúmpela hablando por encima.

Conoce esta tarea: sus mensajes, su borrador y su chat, y puede consultar tus otras tareas. Di «marca esto como hecho», «pospónla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que aparecen en la lista de tu navegador. No responde a toses, ruidos ni otros idiomas, y no aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Finalizar**. Di adiós y la conversación terminará sola. Cada conversación dura hasta 10 minutos, con una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla con todas tus tareas

Toca **Hablar** en la barra lateral (en el menú, si usas un móvil). The Machine te dice cuántas tareas tienes pendientes y va tarea por tarea de las que aparecen en **Para ti**, en el orden de la lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

**Hablar** tiene su propia página: la tarea en la que está aparece arriba, con su borrador y la opción **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Te menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder el hilo.

Al limpiar el spam o los boletines, nombra cada correo en pocas palabras y te pregunta qué quieres hacer. Contéstale como lo harías con una persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Te repite lo que has elegido y solo lo guarda cuando le das un sí claro, por ejemplo, **Guardar elección**. No cambia nada antes de eso.

Si hay algo que no puede hacer por voz, como Conservar o Cancelar una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y sigue con lo siguiente. Marcar una tarea como hecha y posponerla sí funciona.

Pregúntale por una persona, organización, proyecto, reunión o promesa, y lo buscará y te lo mostrará. Puede leer lo que se dijo justo antes o después de un mensaje, o enumerar mensajes por quién los envió y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te comunica la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la salida del equipo?» y te lo dirá, junto con cuándo lo dijiste. Solo **Hablar** en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra permanece abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. Sigue activa en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la app.

## En tu reloj

En un reloj Wear OS emparejado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (manteniéndolo pulsado, después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inicia la función **Hablar** de la barra lateral completa: recorre las tareas de **Para ti** una a una y gestiona borradores, consultas, conversaciones anteriores, «hazlo» e «informa de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en vivo se ejecuta en la app del móvil emparejado. Si el móvil no está conectado, el reloj muestra **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como haber visto un borrador en pantalla. Para leerlo tú, ábrelo en el móvil o el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen completos, con todos los campos CC y CCO, el asunto, los archivos y el texto; hace falta un sí claro; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz; y los borradores demasiado largos esperan en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando dices adiós. Consulta la [App de Wear OS para el reloj](wear-os.md).

## Pide cosas y confirma el envío

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito tú. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te muestra que está trabajando y puedes seguir hablando. Cuando tiene la respuesta, The Machine te la comunica y te dice dónde la ha encontrado.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, con todos los campos CC y CCO, el asunto, los archivos y el texto) y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Di un sí claro, como «sí, envíalo», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si se ha dejado fuera a alguien, una dirección CC o CCO, un archivo, una cantidad, un «no» o el destino de un enlace, no se envía nada y te dice qué ha omitido. Si se lo deja fuera dos veces, el borrador queda pendiente en pantalla. Si el borrador cambia, lo vuelve a leer y te pregunta de nuevo.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda pendiente en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no se envía nada.
- Si ya has visto o escuchado un borrador, no vuelve a leerlo. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todos los que estén listos» y nombrará a todas las personas en una sola pregunta. Con un sí, los envía todos.
- Después de que digas que sí, **Hablar** muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se envía, **Hablar** dice «Enviado» y la tarea muestra **Enviado a** esa persona, con la hora. Si falla, **Hablar** te dice por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprueba, nunca lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, como con **Hazlo**. Di «informa de un error» para enviar un informe de error, como con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, bajo una línea de **Habló en vivo**, para que puedas volver a leerlo más tarde.

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio pasa directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes de tu navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba tu inicio de sesión de ChatGPT o tu clave de OpenAI e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que se haya dicho seguirá en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
