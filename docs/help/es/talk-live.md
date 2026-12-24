---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador después de que lo apruebes.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 30b3d0a0ded33ef8
---
## Empieza una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responderá en voz alta. Habla mientras está hablando para interrumpirla.

Conoce esta tarea: sus mensajes, su borrador y su chat, y puede consultar tus otras tareas. Di «marca esta tarea como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que aparecen en la lista de tu navegador. No responde a toses, ruidos ni a otros idiomas, y estos no aparecen en la transcripción.

La barra tiene **Silenciar** y **Terminar**. Despídete y la conversación terminará automáticamente. Cada conversación dura hasta 10 minutos, con una cuenta atrás durante el último minuto. Vuelve a empezar para continuar.

## Habla con todas tus tareas

Toca **Hablar** en la barra lateral (en el menú, si estás en un móvil). The Machine te dice cuántas tareas están pendientes y va una por una con las de **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea en la que está aparece arriba, con su borrador y **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea va a su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder tu sitio.

Al limpiar el correo no deseado o los boletines, nombra cada correo en pocas palabras y te pregunta qué quieres hacer. Contéstale como lo harías con una persona: «todo es correo no deseado», «conserva el segundo» o «saltar» para dejarlo. Te repite lo que has elegido y solo lo guarda cuando das un sí claro, como **Guardar elección**. No cambia nada antes de eso.

Si hay un paso que no puede hacer por voz, como Conservar o Cancelar una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y sigue adelante. Marcar como hecho y posponer sí se pueden hacer por voz.

Pregúntale por una persona, una organización, un proyecto, una reunión o una promesa, y lo buscará para mostrártelo. Puede leer lo que se dijo justo antes y después de un mensaje, o enumerar mensajes según quién los envió y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda tus conversaciones anteriores con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. Sigue en segundo plano en ordenadores y Android. En iPhone, se detiene cuando la app deja de estar en pantalla.

Si recargas o cierras la página, Hablar termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS vinculado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (al mantenerlo pulsado, después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inicia Hablar de la barra lateral con todas sus funciones: recorre las tareas de **Para ti** una por una y se ocupa de los borradores, las búsquedas, las conversaciones anteriores, «hazlo» e «informar de un error». Al abrir cualquier tarea en el reloj, también aparece **Hablar** para esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en vivo se ejecuta en la app del móvil vinculado. Si el móvil no está conectado, el reloj indica **Móvil sin conexión** y no inicia la conversación.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el móvil o en el ordenador.

El envío sigue exactamente las mismas reglas: se leen los borradores completos, con cada Cc, Cco, asunto, archivo y texto; hace falta un sí claro; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La conversación sigue con la pantalla apagada y termina cuando te despides. Consulta la [App de reloj para Wear OS](wear-os.md).

## Pide cosas y envía cuando des el visto bueno

Pídele algo, como «escribe una respuesta diciendo que el jueves me viene bien», y The Machine lo enviará al chat de la tarea como si lo hubieras escrito tú. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te muestra que está trabajando y puedes seguir hablando. Cuando tiene la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, con cada Cc y Cco, el asunto, los archivos y el texto) y te pregunta algo como «¿Envío esta respuesta a Sam por correo?». Funciona aunque lleves el móvil en el bolsillo. Di un sí claro, como «sí, envíalo», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si se ha dejado a alguien, un Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué se ha dejado. Si se deja algo dos veces, el borrador queda en pantalla para que lo revises. Si el borrador cambia, vuelve a leerlo y a preguntarte.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda en pantalla para que lo revises. Una pregunta a la que no respondas en 3 minutos caduca.
- Si no das un sí claro, no se envía nada.
- Si ya has visto u oído un borrador, no vuelve a leerlo. Solo te pregunta algo como «¿Lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea: añadir eventos, invitar a gente o cambiar una incidencia de Linear. Hablar te dice qué va a pasar y un solo sí puede confirmar varios pasos.
- Si preguntas «¿Qué he enviado?», lee el mensaje que se envió.
- Algunas cosas siguen requiriendo la pantalla, como iniciar sesión, enviar un formulario o pasar algo a un compañero de equipo. Hablar te avisa antes y el botón está en su tarjeta.
- Di «envía todos los que estén listos» y nombrará a todos en una pregunta. Un sí los envía todos.
- Después de un sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Una vez enviado, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si falla, Hablar te dice por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprueba, no lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, como con **Hazlo**. Di «informa de un error» para enviar un informe de error, como con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, bajo la línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en la información previa a una reunión (una versión preliminar, desactivada de forma predeterminada) es la excepción: practica contigo mediante una simulación de la otra parte, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Iniciar sesión en ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente desde tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Ciérrala e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que se ha dicho sigue en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
