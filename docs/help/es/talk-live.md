---
title: Hablar en directo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu aprobación.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: a190d5f07f092db7
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Puedes interrumpirla hablando.

Conoce esta tarea: sus mensajes, su borrador y su chat. También puede buscar información en tus otras tareas. Di «marca esta tarea como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. «Mañana» significa el día siguiente, también si cae en fin de semana, y te dice qué día vuelve la tarea. Las horas se ajustan a la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indica tu navegador. En una Machine alojada por nosotros con la voz más reciente, habla en un solo idioma: el que hayas elegido en **Entrada de voz** o, si no has elegido ninguno, el de la app. Si le pides que use otro, cambiará de idioma. No responde a toses, ruidos ni otros idiomas, y no aparecen en la transcripción.

La barra tiene las opciones **Silenciar** y **Terminar**. Si te despides, la conversación termina automáticamente. Cada conversación dura hasta 10 minutos y muestra una cuenta atrás durante el último minuto. Empieza otra para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si usas un móvil. The Machine te dice cuántas tareas tienes pendientes y va pasando por las que aparecen en **Para ti**, una por una y en el orden de la lista. Cuando una tarea marcada como **Preparando…** esté lista, te lo dirá.

Hablar tiene su propia página: la tarea actual aparece arriba, con su borrador y la opción **Abrir el chat**. Mientras tu Machine trabaja en esa tarea, el robot la muestra abajo, junto con lo que está haciendo, como «Escribiendo el borrador».

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se añade a su chat. Cuando haya una pausa, te avisará de las tareas nuevas. Di «añade una tarea para...» para añadir una sin perder el sitio.

Al limpiar spam o boletines, te dice en pocas palabras de qué trata cada correo y te pregunta qué quieres hacer. Respóndele como a una persona: «todo es spam», «conserva el segundo» o «saltar» para dejarlo como está. Te repite las opciones elegidas y solo las guarda cuando das una aprobación clara, por ejemplo, al tocar **Guardar elección**. Antes de eso no cambia nada.

Si hay un paso que no puede hacer por voz, como **Conservar** o **Cancelar** una suscripción, iniciar sesión o copiar un borrador, te dirá que tienes que hacerlo en pantalla y seguirá con lo siguiente. Marcar una tarea como hecha y posponerla sí funciona.

Pregúntale por una persona, organización, proyecto, reunión o promesa y lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o listar los mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que aparecen en **Hecho / descartado**. Si le preguntas otra cosa, pasará la pregunta al chat de una tarea nueva y te dirá la respuesta.

Recuerda las conversaciones anteriores. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Esta función solo está disponible en Hablar desde la barra lateral.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, sigue en segundo plano. En iPhone, se detiene cuando sales de la app.

Si recargas o cierras la página, la conversación termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En el reloj

En un reloj Wear OS enlazado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj, al mantenerlo pulsado (después de sus [respuestas instantáneas](wear-os.md#instant-answers)), inicia la experiencia completa de Hablar de la barra lateral: recorre **Para ti** tarea por tarea y gestiona borradores, búsquedas, conversaciones anteriores, «hazlo» e «informa de un error». Si abres una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en directo se ejecuta en la app del teléfono enlazado. Si el teléfono no está conectado, el reloj muestra **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como revisar un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: se leen los borradores completos, con todos los Cc, Bcc, asuntos, archivos y textos; hace falta una aprobación clara; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz; y los borradores demasiado largos esperan en la pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando te despides. Consulta la [App de reloj para Wear OS](wear-os.md).

## Pide cosas y aprueba los envíos

Pídele algo, por ejemplo, «escribe una respuesta diciendo que el jueves me va bien», y The Machine lo envía al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de apertura de una tienda. Te indica que está buscando y puedes seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te contará dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta, con el destinatario, todos los Cc y Bcc, el asunto, los archivos y el texto, y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes tener el teléfono en el bolsillo. Da una aprobación clara, como «sí, envíalo», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si se deja fuera a una persona, un Cc o Bcc, un archivo, un importe, un «no» o el destino de un enlace, no envía nada y te dice qué se ha dejado. Si se deja algo fuera dos veces, el borrador te espera en pantalla. Si el borrador cambia, lo lee y vuelve a pedirte aprobación.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), te espera en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das una aprobación clara, no envía nada. Tu aprobación tiene que responder a la pregunta sobre el envío: decir que sí a «¿Quieres que lo vuelva a leer?» no lo envía.
- Si ya has visto o escuchado un borrador, no lo vuelve a leer. Solo te pregunta algo como «¿Se lo envío a Pat?».
- También funciona con otros pasos de una tarea: añadir eventos, invitar a personas o cambiar una incidencia de Linear. Hablar te dice qué ocurrirá y una sola aprobación puede servir para varios pasos.
- Si preguntas «¿Qué he enviado?», lee el mensaje enviado.
- Hay algunas acciones que todavía requieren la pantalla, como iniciar sesión, enviar un formulario o pasar algo a un compañero. Hablar te lo dice primero y el botón está en la tarjeta.
- Di «envía todos los que estén listos» y nombrará a todos en una sola pregunta. Con una aprobación, los envía todos.
- Después de una aprobación, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se envíe, Hablar dirá «Enviado». La tarea mostrará **Enviado a** esa persona y la hora. Si algo falla, Hablar te dirá por qué. Puedes preguntar «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, igual que si tocaras **Hazlo**. Di «informa de un error» para enviar un informe de errores, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una opción en **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se diga aparece en el chat de la tarea, bajo una línea **Habló en vivo**, para que puedas volver a leerlo más tarde.

**Practicar por voz** en el resumen de una reunión (una versión preliminar, desactivada de forma predeterminada) es la excepción: permite ensayar con una contraparte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

En una Machine alojada por nosotros, Hablar en directo funciona con cualquier IA e incluye 60 minutos al mes.

- La primera vez, te pregunta si puede enviar tu voz a Microsoft Azure.
- **Ajustes**, **General**, **Entrada de voz** muestra cuántos minutos te quedan. Hablar te avisa cuando te queden 10.
- Se añaden minutos nuevos el día 1. Hasta entonces, puedes seguir usando el micrófono en un chat.
- Si tienes tu propia clave de API de OpenAI, Hablar seguirá funcionando con ella cuando se agoten los minutos incluidos. OpenAI cobra por minuto y la barra te lo indica.

En tu propio ordenador, tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** indica si Hablar en directo está listo. Sin OpenAI, no aparece la onda. Después de reiniciar o iniciar sesión de nuevo, puede tardar uno o dos minutos en volver. El audio va directamente desde el navegador a OpenAI o a Microsoft Azure para usar los minutos incluidos.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en directo**: comprueba tu cuenta de ChatGPT o tu clave de OpenAI e inténtalo de nuevo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: inténtalo de nuevo dentro de un minuto.
- **Se ha perdido la conexión de Hablar en directo**: vuelve a empezar. Lo que se haya dicho seguirá en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
