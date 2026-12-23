---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu visto bueno.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: bd93e33210c14fbd
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra muestre **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Puedes interrumpirla hablando.

Conoce esta tarea: sus mensajes, su borrador y su chat. También puede consultar tus otras tareas. Di «marca esto como hecho», «pospónlo hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la aplicación y en los idiomas que indica tu navegador. No responde a toses, ruido ni a otros idiomas, y estos no aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Finalizar**. Di adiós y la conversación terminará sola. Puede durar hasta 10 minutos; durante el último minuto verás una cuenta atrás. Inicia otra para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si estás en un móvil. The Machine te dice cuántas tareas tienes pendientes y va revisando una a una las de **Para ti**, en el orden en que aparecen en tu lista. También te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea en curso aparece arriba, junto con su borrador y la opción **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder tu sitio.

Al revisar spam o boletines, menciona cada correo en pocas palabras y te pregunta qué quieres hacer. Responde como lo harías con una persona: «todo es spam», «quédate con el segundo» o «saltar» para dejarlo como está. Te repite lo que has elegido y solo lo guarda cuando das un sí claro, por ejemplo, al tocar **Guardar elección**. Antes de eso no cambia nada.

Si hay un paso que no puede hacer por voz, como elegir Conservar o Cancelar en suscripciones, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y continúa. Marcar como hecho y posponer sí funcionan.

Pregunta por una persona, una organización, un proyecto, una reunión o una promesa y lo buscará para mostrártelo. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar mensajes indicando quién los envió y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregunta «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra permanece abajo y **Hablar** te lleva de vuelta. Esta conversación puede durar hasta 30 minutos. En ordenadores y Android, continúa en segundo plano. En iPhone, se detiene cuando sales de la aplicación.

Si recargas o cierras la página, Hablar termina. Si sigue abierto en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS emparejado, puedes iniciar Hablar en la barra lateral completa desde **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente que se activa al mantenerlo pulsado (después de sus [respuestas instantáneas](wear-os.md#instant-answers)). Revisa las tareas de **Para ti** una por una y se ocupa de borradores, búsquedas, conversaciones anteriores, «hazlo» e «informar de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio se graba con el micrófono del reloj y se reproduce por su altavoz, o por unos auriculares Bluetooth conectados, si los hay. La sesión en vivo funciona en la aplicación del teléfono emparejado. Si el teléfono no está conectado, el reloj muestra **Teléfono sin conexión** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen completos, incluidos todos los destinatarios en Cc y Cco, el asunto, los archivos y el texto. Hace falta un sí claro. La cuenta atrás de **Deshacer** aparece en la pantalla del reloj y también se puede controlar por voz. Si un borrador es demasiado largo, tendrás que revisarlo en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando dices adiós. Consulta la [App de Wear OS para el reloj](wear-os.md).

## Pide cosas y confirma antes de enviar

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasará al chat de la tarea como si lo hubieras escrito tú. El chat seguirá sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te indica que está buscando y puedes seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te indicará dónde la encontró.

Di que quieres enviar un borrador. The Machine lo leerá en voz alta, con los destinatarios, todos los contactos en Cc y Cco, el asunto, los archivos y el texto, y te preguntará algo como «¿Envío esta respuesta por correo a Sam?». Puedes tener el teléfono en el bolsillo. Di que sí claramente, por ejemplo, «sí, envíalo», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si se deja a alguien, un contacto en Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no se envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda pendiente para que lo revises en pantalla. Si el borrador cambia, vuelve a leerlo y a pedirte confirmación.
- Si un borrador es demasiado largo para leerlo en voz alta, más de 4,000 caracteres o más de 20 personas, queda pendiente para que lo revises en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no se envía nada.
- Si ya has visto u oído un borrador, no vuelve a leerlo. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea, como añadir eventos, invitar a personas o cambiar una incidencia de Linear. Hablar te dice qué va a pasar y un solo sí puede confirmar varias acciones.
- Si preguntas «¿qué he enviado?», lee el mensaje que se envió.
- Algunas cosas todavía requieren la pantalla, como iniciar sesión, enviar un formulario o pasar algo a un compañero del equipo. Hablar te lo dice primero y el botón está en su tarjeta.
- Di «envía todos los que están listos» y mencionará a todos en una sola pregunta. Con un sí, los envía todos.
- Después de confirmar, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si falla, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, como al tocar **Hazlo**. Di «informar de un error» para enviar un informe de error, como al tocar **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, bajo una línea de **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en una explicación de una reunión es una excepción. Es una vista previa inicial, desactivada de forma predeterminada. Practicas con una otra parte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente del navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la aplicación de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra aplicación lo esté usando. Ciérrala e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: inténtalo de nuevo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a iniciarlo. Lo que se ha dicho sigue en el chat.
- Si te dice que no entiende lo que has dicho, comprueba el micrófono o escribe en el chat.
