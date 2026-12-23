---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu aprobación.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 73673ff2f439578c
---
## Inicia una conversación

En el chat de una tarea, toca la onda que aparece junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra muestre **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Háblale por encima para interrumpirla.

Conoce la tarea: sus mensajes, el borrador y el chat. También puede buscar información en tus otras tareas. Di «márcala como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas se ajustan a la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la aplicación y en los idiomas que aparecen en la lista de tu navegador. No responde a toses, ruido ni a otros idiomas, y estos no aparecen en la transcripción.

La barra incluye **Silenciar** y **Terminar**. Di adiós y la conversación terminará sola. Cada conversación dura un máximo de 10 minutos y muestra una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (o en el menú, si estás en el móvil). The Machine te dice cuántas tareas tienes pendientes y va repasando una por una las de **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene una página propia: la tarea en la que estás aparece arriba, junto con su borrador y **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder el hilo.

Al limpiar spam o boletines, te dice en pocas palabras de qué trata cada correo y te pregunta qué quieres hacer. Contéstale como lo harías con otra persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Te repite lo que has elegido y solo lo guarda cuando das un sí claro, por ejemplo, **Guardar elección**. No cambia nada antes de eso.

Si hay un paso que no puede hacer por voz, como elegir Conservar o Cancelar en una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y continúa. Marcar como hecho y posponer siguen funcionando.

Pregúntale por una persona, organización, proyecto, reunión o promesa, y lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar mensajes por remitente y fecha. También puede descartar, cambiar el nombre o reabrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te da la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura un máximo de 30 minutos. Sigue activa en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la aplicación.

## En tu reloj

En un reloj Wear OS vinculado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj, al mantenerlo pulsado (después de sus [respuestas instantáneas](wear-os.md#instant-answers)), inicia la función Hablar completa de la barra lateral: recorre **Para ti** tarea por tarea, gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informar de un error». Al abrir cualquier tarea en el reloj, también aparece **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en vivo se ejecuta en la aplicación del teléfono vinculado. Si el teléfono no está conectado, el reloj muestra **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: lee los borradores enteros en voz alta, con cada Cc, Bcc, asunto, archivo y texto; exige un sí claro; muestra una cuenta atrás de **Deshacer** en la pantalla del reloj y por voz, y deja en espera en pantalla los borradores demasiado largos. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando dices adiós. Consulta la [App para relojes Wear OS](wear-os.md).

## Pide cosas y envía con un sí

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te muestra que está buscando y puedes seguir hablando. Cuando encuentra la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, con cada Cc y Bcc, el asunto, los archivos y el texto) y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Di un sí claro, como «sí, envíalo», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si ha omitido a alguien, un Cc o Bcc, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda en espera en pantalla. Si el borrador cambia, vuelve a leerlo y a pedirte confirmación.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda en espera en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no se envía nada.
- Si ya has visto u oído un borrador, no vuelve a leerlo. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Di «envía todos los que estén listos» y nombrará a todos en una sola pregunta. Con un sí, los envía todos.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si el envío falla, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprueba, no lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de error, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, en **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice se añade al chat de la tarea, bajo una línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en la preparación de una reunión (una versión preliminar, desactivada de forma predeterminada) es la excepción: ensayas con otra parte simulada, no se guarda nada y no se puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Iniciar sesión con ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** puedes ver si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente desde tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la aplicación de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra aplicación lo esté usando. Cierra esa aplicación y vuelve a intentarlo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión con ChatGPT o que la clave de OpenAI es correcta, y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Se ha perdido la conexión de Hablar en vivo**: vuelve a empezar. Lo que se haya dicho sigue en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
