---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu aprobación.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: f6249e74b461e3b2
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responderá en voz alta. Interrúmpela hablando.

Conoce esta tarea: sus mensajes, borradores y chat. También puede consultar tus otras tareas. Di «marca esto como hecho», «pospónlo hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas se ajustan a la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indique tu navegador. En una Machine alojada con la voz más reciente, habla en un solo idioma: el configurado en Entrada de voz o, si no, el de la app. Pídele que use otro y cambiará de idioma. No responderá a toses, ruidos ni a otros idiomas, y estos no aparecerán en la transcripción.

La barra incluye **Silenciar** y **Finalizar**. Si te despides, la conversación termina automáticamente. Dura hasta 10 minutos y muestra una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (o en el menú, si usas un móvil). The Machine te dirá cuántas tareas están pendientes y repasará las que aparecen en **Para ti**, una por una y en el orden de la lista. Te avisará cuando una tarea marcada como **Preparando…** esté lista.

Hablar tiene una página propia: la tarea que estás revisando aparece arriba, con su borrador y **Abrir el chat**. Mientras tu Machine trabaja en esa tarea, el robot aparece abajo, con lo que está haciendo debajo, como «Escribiendo el borrador».

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Mencionará las tareas nuevas cuando haya una pausa. Di «añade una tarea para...» para añadir una sin perder el hilo.

Al limpiar spam o boletines, te dirá en pocas palabras de qué trata cada correo y te preguntará qué quieres hacer. Contéstale como a una persona: «todo el spam», «conserva el segundo» o «sáltatelo» para dejarlo como está. Repetirá tus elecciones y solo las guardará cuando des una aprobación clara, por ejemplo, con **Guardar elección**. No cambiará nada antes de eso.

Si un paso no se puede hacer por voz, como Conservar o Cancelar en una suscripción, iniciar sesión o copiar un borrador, te dirá que tienes que hacerlo en pantalla y pasará al siguiente. Marcar una tarea como hecha y posponerla sí funciona.

Pregúntale por una persona, organización, proyecto, reunión o promesa: lo buscará y te lo mostrará. Puede leer los mensajes justo anteriores y posteriores a uno, o enumerar mensajes según quién los haya enviado y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, enviará la pregunta al chat de una tarea nueva y te dirá la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión externa?» y te lo dirá, junto con cuándo lo dijiste. Esto solo funciona al usar Hablar desde la barra lateral.

Mientras tanto, puedes usar otras páginas: la barra seguirá abajo y **Hablar** te llevará de vuelta. Esta conversación dura hasta 30 minutos. Sigue funcionando en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la app.

Si recargas o cierras la página, Hablar termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En el reloj

En un reloj Wear OS enlazado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inician Hablar desde la barra lateral: repasa las tareas de **Para ti** una por una y gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informa de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio se reproduce por el micrófono y el altavoz del reloj, o por los auriculares Bluetooth conectados, si los hay. La sesión en vivo funciona en la app del teléfono enlazado. Si el teléfono no está conectado, el reloj muestra **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen enteros, con todos los destinatarios en Cc y Cco, el asunto, los archivos y el texto; hace falta una aprobación clara; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos quedan pendientes para que los revises en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. Sigue funcionando con la pantalla apagada y termina cuando te despides. Consulta la [App de reloj para Wear OS](wear-os.md).

## Pide cosas y confirma antes de enviar

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasará al chat de la tarea como si lo hubieras escrito tú. El chat seguirá sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te indicará que está buscando y podrás seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te indicará dónde la ha encontrado.

Para enviar un borrador, díselo. The Machine lo leerá en voz alta (a quién va dirigido, todos los destinatarios en Cc y Cco, el asunto, los archivos y el texto) y te preguntará algo como «¿Envío esta respuesta a Sam por correo?». Puedes hacerlo con el móvil en el bolsillo. Da una aprobación clara, como «sí, envíalo», y enviará el borrador.

- Envía exactamente el borrador que ha leído. Si omite a una persona, un destinatario en Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no enviará nada y te dirá qué ha omitido. Si vuelve a omitir algo, el borrador quedará pendiente para que lo revises en pantalla. Si el borrador cambia, lo leerá y te volverá a pedir aprobación.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), quedará pendiente para que lo revises en pantalla. Si no respondes a una pregunta en 3 minutos, caducará.
- Si no das una aprobación clara, no se envía nada.
- Si ya has visto u oído un borrador, no volverá a leerlo. Solo te preguntará algo como «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea, como añadir eventos, invitar a personas o cambiar una incidencia de Linear. Hablar te dirá qué va a hacer y una sola aprobación puede servir para varias acciones.
- Si preguntas «¿qué he enviado?», leerá el mensaje que se envió.
- Algunas acciones siguen requiriendo la pantalla, como iniciar sesión, enviar un formulario o pasar algo a un compañero de equipo. Hablar te avisará primero y encontrarás el botón en la tarjeta.
- Di «envía todos los que estén listos» y mencionará a todos en una sola pregunta. Una aprobación los enviará todos.
- Después de aprobar, Hablar mostrará **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dirá «Enviado» y la tarea mostrará **Enviado a** esa persona, junto con la hora. Si no se ha podido enviar, Hablar te dirá por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo supondrá.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de error, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, en **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparecerá en el chat de la tarea, debajo de una línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en una descripción de reunión (una versión preliminar, desactivada de forma predeterminada) es una excepción: sirve para ensayar con una contraparte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

En una Machine alojada por nosotros, Hablar en vivo funciona con cualquier IA e incluye 60 minutos al mes.

- La primera vez, te preguntará si puede enviar tu voz a Microsoft Azure.
- **Ajustes**, **General** y **Entrada de voz** muestran los minutos que te quedan. Hablar te avisará cuando te queden 10.
- Los minutos se renuevan el día 1. Hasta entonces, puedes seguir usando el micrófono en un chat.
- Si tienes tu propia clave de API de OpenAI, Hablar seguirá funcionando con ella cuando se agoten los minutos. OpenAI te cobra por minuto y la barra te lo indicará.

En tu propio ordenador, tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra te lo indicará. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General** y **Entrada de voz** indican si Hablar en vivo está listo. Si no tienes OpenAI, no aparecerá la onda. Después de reiniciar o iniciar sesión de nuevo, puede tardar uno o dos minutos en volver. El audio va directamente desde el navegador a OpenAI o, para los minutos incluidos, a Microsoft Azure.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que se ha dicho seguirá en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
