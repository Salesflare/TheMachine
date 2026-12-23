---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador después de que digas que sí.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 78ab1884e9dba467
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Interrúmpela hablando por encima.

Conoce esta tarea: sus mensajes, el borrador y el chat. También puede consultar tus otras tareas. Di «marca esto como hecho», «pospónlo hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha el idioma de la aplicación y los idiomas que indique tu navegador. No responde a la tos, al ruido ni a otros idiomas, y estos no aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Finalizar**. Despídete y la conversación terminará por sí sola. Dura hasta 10 minutos y muestra una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si estás en un móvil. The Machine te dice cuántas tareas tienes pendientes y va una por una con las que están en **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea que estáis viendo aparece arriba, con su borrador y la opción **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder el hilo.

Cuando limpies spam o boletines, nombrará cada correo en pocas palabras y te preguntará qué quieres hacer. Contesta como lo harías con una persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Te lee las elecciones y solo las guarda cuando das un sí claro, por ejemplo, con **Guardar elección**. No cambia nada antes de eso.

Si hay un paso que no puede hacer por voz, como **Conservar** o **Cancelar** una suscripción, iniciar sesión o copiar un borrador, te dirá que tienes que hacerlo en la pantalla y seguirá. Marcar una tarea como hecha y posponerla sí funciona.

Pregunta por una persona, una organización, un proyecto, una reunión o una promesa, y lo buscará y te lo mostrará. Puede leer lo que se dijo justo antes y después de un mensaje, o enumerar mensajes según quién los envió y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregunta «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes ir a otras páginas: la barra permanece abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, continúa en segundo plano. En iPhone, se detiene cuando sales de la aplicación.

Si vuelves a cargar la página o la cierras, Hablar termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS emparejado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inicia Hablar de la barra lateral en su versión completa. Recorre **Para ti** una por una y gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informa de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio utiliza el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en vivo funciona desde la aplicación del teléfono emparejado. Si el teléfono no está conectado, el reloj muestra **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: lee los borradores completos en voz alta, con todos los destinatarios Cc y Cco, el asunto, los archivos y el texto. Hace falta un sí claro. **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz. Si el borrador es demasiado largo, tendrás que revisarlo en la pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La sesión continúa con la pantalla apagada y termina cuando te despides. Consulta la [App de Wear OS para relojes](wear-os.md).

## Pide cosas y envía cuando des el visto bueno

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te muestra que está trabajando y puedes seguir hablando. Cuando tenga la respuesta, The Machine te la dice y te indica dónde la encontró.

Di que quieres enviar un borrador. The Machine lo lee en voz alta (a quién va dirigido, todos los destinatarios Cc y Cco, el asunto, los archivos y el texto) y pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el teléfono en el bolsillo. Di que sí claramente, por ejemplo, «sí, envíalo», y enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si omite a alguien, un destinatario Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda pendiente para que lo revises en la pantalla. Si el borrador cambia, lo vuelve a leer y te pregunta otra vez.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda pendiente para que lo revises en la pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no envía nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo pregunta algo como «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea, como añadir eventos, invitar a personas o enviar un formulario. Hablar te dice qué va a pasar y un solo sí puede confirmar varios pasos.
- Pregunta «¿Qué he enviado?» y leerá en voz alta el mensaje enviado.
- Hay algunas cosas que aún requieren la pantalla, como iniciar sesión o pasarle algo a un compañero del equipo. Hablar te avisa primero y el botón está en la tarjeta.
- Di «envía todos los que están listos» y nombrará a todas las personas en una sola pregunta. Con un sí, los envía todos.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócala o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado». La tarea muestra **Enviado a** esa persona y la hora. Si no se ha podido enviar, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de error, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, ve a **General** y, en **Entrada de voz**, elige una **Voz**. Toca el botón de reproducción para escucharla. Cedar es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparece en el chat de la tarea, debajo de una línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en una sesión informativa de una reunión (una versión preliminar, desactivada de forma predeterminada) es la excepción: ensaya contigo con una otra parte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la aplicación de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra aplicación lo esté usando. Ciérrala e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o **la IA de tu Machine no responde**: inténtalo de nuevo dentro de un minuto.
- **Se ha perdido la conexión de Hablar en vivo**: vuelve a empezar. Lo que se ha dicho permanece en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
