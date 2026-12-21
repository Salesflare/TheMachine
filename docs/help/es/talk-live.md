---
title: Hablar en directo
area: cards
summary: Una conversación por voz con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador después de que digas que sí.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: b71a90ec653e27e0
---
## Inicia una conversación

En el chat de una tarea, toca la onda que hay junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine responde en voz alta. Háblale por encima para interrumpirla.

Conoce esta tarea: sus mensajes, borradores y chat, y puede consultar tus otras tareas. Di «márcala como hecha», «pospónla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indica tu navegador. Las toses, el ruido y otros idiomas no reciben respuesta ni aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Finalizar**. Despídete y la conversación terminará sola. Cada conversación dura hasta 10 minutos, con una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú del móvil. The Machine te dice cuántas tareas tienes pendientes y va una por una con las que están en **Para ti**, en el orden en que aparecen en la lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea en la que está aparece arriba, junto con su borrador y la opción **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Cuando haya una pausa, te hablará de las tareas nuevas. Di «añade una tarea para...» para añadir una sin perder tu sitio.

Cuando limpies spam o boletines, te dirá en pocas palabras de qué va cada correo y te preguntará qué quieres hacer. Contéstale como a una persona: «todo es spam», «guarda el segundo» o «saltar» para dejarlo como está. Te repetirá tus elecciones y solo las guardará cuando confirmes claramente, por ejemplo con **Guardar elección**. No cambiará nada antes de eso.

Si hay un paso que no puede hacer por voz, como **Conservar** o **Cancelar** una suscripción, iniciar sesión o copiar un borrador, te dirá que tienes que hacerlo en la pantalla y seguirá adelante. Marcar como hecho y posponer sí funciona.

Pregúntale por una persona, organización, proyecto, reunión o promesa y lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasará la pregunta al chat de una tarea nueva y te dirá la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, continúa en segundo plano. En iPhone, se detiene cuando sales de la app.

## En tu reloj

En un reloj Wear OS enlazado, **Hablar** en la pantalla principal, la tarjeta **Hablar** o el botón del asistente del reloj (después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inician Hablar, la opción completa de la barra lateral. Recorre las tareas de **Para ti** una por una y gestiona borradores, consultas, conversaciones anteriores, «hazlo» e «informa de un error». Al abrir cualquier tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en directo se ejecuta en la app del teléfono enlazado. Si el teléfono no está conectado, el reloj muestra **Teléfono sin conexión** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen enteros, incluidos todos los Cc, Cco, el asunto, los archivos y el texto; hace falta un sí claro; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz; y los borradores demasiado largos esperan en la pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando te despides. Consulta la [App de The Machine para Wear OS](wear-os.md).

## Pide cosas y envía borradores con un sí

Pide algo, como «escribe una respuesta para decir que el jueves me va bien», y The Machine lo envía al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te muestra que está buscando y puedes seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te contará dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta, incluidos los destinatarios, todos los Cc y Cco, el asunto, los archivos y el texto, y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes tener el teléfono en el bolsillo. Di que sí claramente, por ejemplo «sí, envíala», y se enviará el borrador.

- Envía exactamente el borrador que ha leído. Si omite a alguien, un Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda pendiente en la pantalla. Si el borrador cambia, lo vuelve a leer y te pregunta de nuevo.
- Si el borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda pendiente en la pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no dices claramente que sí, no se envía nada.
- Si ya has visto o escuchado un borrador, no lo vuelve a leer. Solo te pregunta, por ejemplo, «¿Se lo envío a Pat?».
- Di «envía todos los que estén listos» y nombrará a todos en una sola pregunta. Con un sí los envía todos.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona y la hora. Si falla, Hablar te dice por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprueba, nunca lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, como con **Hazlo**. Di «informa de un error» para enviar un informe de error, como al tocar **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparece en el chat de la tarea, debajo de la línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

La opción **Practicar por voz** en el resumen de una reunión (una vista previa inicial, desactivada de forma predeterminada) es la excepción: practica contigo simulando a la otra parte, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en directo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** indica si Hablar en directo está listo. Si no tienes OpenAI, no aparecerá la onda. El audio pasa directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app y vuelve a intentarlo.
- **No se ha podido iniciar Hablar en directo**: comprueba tu cuenta de ChatGPT o tu clave de OpenAI y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en directo ha perdido la conexión**: vuelve a empezar. Lo que dijiste seguirá en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
