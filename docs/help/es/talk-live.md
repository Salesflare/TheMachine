---
title: Hablar en directo
area: cards
summary: Una conversación por voz con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador después de que digas que sí.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 2a4d5d30276a673f
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra muestre **En marcha**, habla como si estuvieras en una llamada. The Machine responde en voz alta. Habla por encima para interrumpirla.

Conoce esta tarea: sus mensajes, borrador y chat, y puede consultar tus otras tareas. Di «márcala como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indique tu navegador. En una Machine alojada con la voz más reciente, habla un solo idioma: el configurado en Entrada de voz o, si no, el de la app. Pídele que use otro y cambiará de idioma. No responde a tos, ruido ni a otros idiomas, que tampoco aparecen en la transcripción.

La barra incluye **Silenciar** y **Finalizar**. Di adiós y la conversación terminará sola. La conversación dura hasta 10 minutos. Durante el último minuto, aparece una cuenta atrás. Empieza otra para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (o en el menú, si estás en un móvil). The Machine te dice cuántas tareas hay pendientes y va pasando por las de **Para ti**, en el orden de la lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea en la que está aparece arriba, con su borrador y **Abrir el chat**. Mientras tu Machine trabaja en esa tarea, el robot aparece abajo, con lo que está haciendo debajo, por ejemplo, «Escribiendo el borrador».

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Cuando haya una pausa, te mencionará las tareas nuevas. Di «añade una tarea para…» para añadir una sin perder el sitio.

Al limpiar spam o newsletters, menciona cada correo en pocas palabras y te pregunta qué quieres hacer. Responde como lo harías con una persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Repite tus elecciones y solo las guarda después de que confirmes claramente, por ejemplo, con **Guardar elección**. No cambia nada antes de eso.

Si hay algo que no puede hacer por voz, como elegir Conservar o Cancelar en una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y pasa a lo siguiente. Marcar como hecho y posponer sí funcionan.

Pregúntale por una persona, organización, proyecto, reunión o promesa: lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluidas las de **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te cuenta la respuesta.

Recuerda tus conversaciones anteriores. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo funciona con Hablar en la barra lateral.

Mientras tanto, puedes usar otras páginas: la barra sigue abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. Sigue en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la app.

Si vuelves a cargar o cierras la página, Hablar termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS vinculado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (al mantenerlo pulsado, después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inicia Hablar de la barra lateral con todas sus funciones: recorre las tareas de **Para ti** una por una, gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informa de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** solo para esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en directo funciona en la app del móvil vinculado. Si el móvil no está conectado, el reloj muestra **Teléfono desconectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el móvil o en el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen enteros, con cada Cc, Bcc, asunto, archivo y texto; hace falta una confirmación clara; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La sesión continúa con la pantalla apagada y termina cuando dices adiós. Consulta la [App de reloj para Wear OS](wear-os.md).

## Pide lo que quieras y confirma antes de enviar

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito tú. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te muestra que está trabajando y puedes seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te indicará dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, con cada Cc y Bcc, el asunto, los archivos y el texto) y te pregunta, por ejemplo: «¿Envío esta respuesta a Sam por correo?». Puedes hacerlo con el móvil en el bolsillo. Confirma claramente, por ejemplo, «sí, envíalo», y se enviará el borrador.

- Envía exactamente el borrador que ha leído. Si se ha dejado fuera a alguien, un Cc o Bcc, un archivo, un importe, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si se lo deja fuera dos veces, el borrador espera en pantalla. Si el borrador cambia, vuelve a leerlo y te lo pregunta.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), espera en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no confirmas claramente, no se envía nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea, como añadir eventos, invitar a personas o cambiar una incidencia de Linear. Hablar te dice qué va a pasar y una sola confirmación puede servir para varias acciones.
- Si preguntas «¿Qué he enviado?», lee el mensaje que se envió.
- Algunas acciones siguen requiriendo la pantalla, como iniciar sesión, enviar un formulario o pasar algo a un compañero de equipo. Hablar te avisa primero y el botón está en la tarjeta.
- Di «envía todas las que estén listas» y nombrará a todas en una sola pregunta. Con una confirmación, las envía todas.
- Después de confirmar, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se envía, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, con la hora. Si falla, Hablar te explica por qué. Pregunta «¿Se ha enviado?» cuando quieras: lo comprueba, no lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, como con **Hazlo**. Di «informa de un error» para enviar un informe de error, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, debajo de una línea que dice **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en el resumen de una reunión (una versión preliminar, desactivada de forma predeterminada) es la excepción: ensaya contigo con una contraparte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Lo que necesitas

Hablar en directo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

En **Ajustes**, **General**, **Entrada de voz** puedes ver si Hablar en directo está listo. Si no tienes OpenAI, no aparece la onda. El audio va directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app y vuelve a intentarlo.
- **No se ha podido iniciar Hablar en directo**: comprueba que has iniciado sesión en ChatGPT o revisa la clave de OpenAI y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Se ha perdido la conexión de Hablar en directo**: vuelve a empezar. Lo que se haya dicho seguirá en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
