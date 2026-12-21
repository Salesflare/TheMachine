---
title: Hablar en directo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando dices que sí.
covers: talk-live
code: talk_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 6c7c88a4d73e144d
---
## Inicia una conversación

En el chat de una tarea, toca la onda que hay junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra muestre **En marcha**, habla como si estuvieras en una llamada. The Machine te responderá en voz alta. Puedes interrumpirla hablando.

Conoce esta tarea: sus mensajes, su borrador y su chat, y puede consultar tus otras tareas. Di «marca esto como hecho», «posponlo hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indique tu navegador. No responde a toses, ruidos ni a otros idiomas, y no los incluye en la transcripción.

La barra tiene las opciones **Silenciar** y **Terminar**. Si te despides, la conversación termina automáticamente. Dura hasta 10 minutos y muestra una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si estás en un móvil. The Machine te dirá cuántas tareas te esperan y revisará una a una las que estén en **Para ti**, en el orden en que aparecen en la lista. Te avisará cuando esté lista una tarea marcada como **Preparando…**.

Hablar tiene su propia página: la tarea en curso aparece arriba, junto con su borrador y la opción **Abrir el chat**.

Puedes pedirle que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Cuando haya una pausa, te hablará de las tareas nuevas. Di «añade una tarea para...» para añadir una sin perder el hilo.

Al limpiar spam o boletines, te dirá en pocas palabras de qué trata cada correo y te preguntará qué quieres hacer. Contéstale como lo harías con una persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Te repetirá lo que has elegido y solo lo guardará cuando confirmes claramente, por ejemplo, con **Guardar elección**. No cambiará nada antes de eso.

Si hay un paso que no puede hacer por voz, como elegir Conservar o Cancelar en una suscripción, iniciar sesión o copiar un borrador, te dirá que tienes que hacerlo en pantalla y seguirá adelante. Marcar una tarea como hecha y posponerla sí funciona.

Si preguntas por una persona, organización, proyecto, reunión o promesa, lo buscará y te lo mostrará. Puede leer los mensajes que aparecen justo antes y después de otro, o enumerar los mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasará la pregunta al chat de una tarea nueva y te dirá la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral tiene esta función.

Mientras tanto, puedes ir a otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. Sigue funcionando en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la app.

## En tu reloj

En un reloj Wear OS vinculado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (si lo mantienes pulsado después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inicia la función Hablar de la barra lateral. Revisa las tareas de **Para ti** una a una y se ocupa de los borradores, las búsquedas, las conversaciones anteriores, «hazlo» e «informa de un error». Si abres una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en directo funciona en la app del móvil vinculado. Si el móvil no está conectado, el reloj muestra **Móvil no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el móvil o el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen completos, incluidos todos los destinatarios en Cc y Bcc, el asunto, los archivos y el texto. Hace falta confirmar claramente, y la cuenta atrás de **Deshacer** aparece en la pantalla del reloj y también por voz. Si un borrador es demasiado largo, tendrás que revisarlo en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando te despides. Consulta [App de The Machine para Wear OS](wear-os.md).

## Pide cosas y confirma antes de enviar

Pide algo, por ejemplo, «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasará al chat de la tarea como si lo hubieras escrito tú. El chat seguirá sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te indicará que está buscando y podrás seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te indicará dónde la encontró.

Para enviar un borrador, díselo. The Machine lo leerá en voz alta, incluidos el destinatario, todos los destinatarios en Cc y Bcc, el asunto, los archivos y el texto. Después te preguntará algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo aunque lleves el móvil en el bolsillo. Confirma claramente, por ejemplo, diciendo «sí, envíalo», y enviará el borrador.

- Envía exactamente el borrador que ha leído. Si se ha dejado fuera a una persona, alguien en Cc o Bcc, un archivo, un importe, un «no» o el destino de un enlace, no envía nada y te dice qué se ha dejado. Si se lo deja fuera dos veces, el borrador queda pendiente para que lo revises en pantalla. Si el borrador cambia, lo vuelve a leer y te pide confirmación otra vez.
- Si un borrador es demasiado largo para leerlo en voz alta, más de 4.000 caracteres o más de 20 personas, tendrás que revisarlo en pantalla. Una pregunta caduca si no la respondes en 3 minutos.
- Si no confirmas claramente, no se envía nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todos los que están listos» y nombrará a todas las personas en una sola pregunta. Con un sí los enviará todos.
- Después de que confirmes, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se haya enviado, Hablar dirá «Enviado» y la tarea mostrará **Enviado a** esa persona, junto con la hora. Si no se ha podido enviar, Hablar te dirá por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, como si tocaras **Hazlo**. Di «informa de un error» para enviar un informe de error, como al tocar **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, entra en **General** y, en **Entrada de voz**, elige una **Voz**. Toca el botón de reproducción para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparece en el chat de la tarea, bajo una línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en un resumen de reunión es una excepción. Esta función, que está en fase de prueba inicial y viene desactivada de forma predeterminada, practica con una contraparte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en directo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluido en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** indica si Hablar en directo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente del navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite que el navegador use el micrófono en los ajustes de este sitio.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app y vuelve a intentarlo.
- **No se ha podido iniciar Hablar en directo**: comprueba tu cuenta de ChatGPT o tu clave de OpenAI y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en directo ha perdido la conexión**: vuelve a iniciarlo. Lo que se haya dicho seguirá en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
