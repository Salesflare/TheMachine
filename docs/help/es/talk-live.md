---
title: Hablar en directo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador después de que digas que sí.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c879fb8c2c9be8b5
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando veas el micrófono y **×** junto al cuadro de mensaje, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Interrúmpela hablando.

Conoce esta tarea: sus mensajes, el borrador y el chat, y puede consultar tus otras tareas. Di «márcala como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. «Mañana» se refiere al día siguiente, también en fin de semana, y te dice el día en que vuelve la tarea. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Reconoce el idioma de la app, los idiomas que indica tu navegador y aquellos en los que escribes tus mensajes, hasta tres. En una Machine alojada con la voz más reciente, habla en un solo idioma: el configurado en **Entrada de voz** o, si no hay ninguno, el de la app. Pídele que use otro y cambiará. La tos, el ruido y otros idiomas no reciben respuesta ni aparecen en la transcripción.

Mientras busca algo, aparece un pequeño indicador debajo del robot que muestra lo que está haciendo, por ejemplo, «Buscando en tus mensajes». Desaparece cuando llega la respuesta. También indica cuándo se está conectando, cuándo espera tu sí y cuándo queda poco tiempo.

El robot también lo muestra. Escucha mientras hablas, habla cuando responde The Machine y lee o piensa mientras busca algo. Levanta el pulgar cuando oye que has dicho que sí, sujeta una llave inglesa mientras trabaja en una tarea que le has pedido y levanta una marca de verificación cuando termina. Se queda quieto si tu dispositivo pide reducir el movimiento.

Junto al cuadro de mensaje, el micrófono silencia la conversación y **×** la termina. Si la terminas mientras busca algo con tu plan de ChatGPT, la respuesta aparece por escrito en el chat. Despídete y terminará sola. La conversación dura hasta 10 minutos y muestra una cuenta atrás durante el último minuto. Empieza otra para continuar.

## Habla sobre todas tus tareas

Abre [Chat](main-chat.md#talk-with-it) desde el menú y toca la onda del cuadro de mensaje. The Machine te dice cuántas tareas tienes pendientes y va haciendo las de **Para ti** una por una, en el orden en que aparecen en tu lista. Te avisa cuando una tarea que aparece como **Preparando…** está lista.

Lo que decís los dos aparece en Chat y se queda ahí. La tarea de la que estáis hablando aparece en una tarjeta con su borrador.

Pídele que lea un borrador, lo cambie, posponga la tarea, la marque como hecha o pase a la siguiente. En el chat de esa tarea solo aparece que habéis hablado de ella. Cuando hay una pausa, te avisa de las tareas nuevas. Di «añade una tarea a...» para añadir una sin perder el hilo.

Al limpiar spam o boletines, te dice en pocas palabras de qué trata cada correo y te pregunta qué quieres hacer. Responde como lo harías con una persona: «todo es spam», «quédate con el segundo» o «saltar» para dejarlo. Te repite tus elecciones y solo las guarda cuando das un sí claro, por ejemplo, **Guardar elección**. La tarea no cambia antes de eso.

Si hay un paso que no puede hacer por voz, como Mantener o Cancelar en las suscripciones, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y continúa. Marcar como hecho y posponer sí funcionan.

Pregunta por una persona, organización, proyecto, reunión o promesa, y lo buscará y te lo mostrará. Puede leer lo que aparece justo antes y después de un mensaje, o enumerar los mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Si le preguntas otra cosa, pasa la pregunta al chat de una tarea nueva y te da la respuesta.

Si la respuesta trata de una de tus tareas, se abre esa tarea. Puedes cambiar de idioma en cualquier momento con una frase completa.

Recuerda las conversaciones anteriores. Pregunta «¿qué decidí sobre el encuentro del equipo?» y te lo dirá, junto con cuándo lo dijiste. Solo funciona con Hablar en Chat.

Mientras tanto, puedes ir a otras páginas: la barra se queda abajo y **Chat** te lleva de vuelta. La conversación puede durar hasta 30 minutos. En ordenadores y Android, sigue en segundo plano. En iPhone, se detiene cuando sales de la app.

Si vuelves a cargar o cierras la página, Hablar termina. Si sigue abierto en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS vinculado, puedes iniciar la misma conversación con **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj, al mantenerlo pulsado (después de sus [respuestas instantáneas](wear-os.md#instant-answers)). La conversación va pasando por las tareas de **Para ti** una por una y puede gestionar borradores, búsquedas, conversaciones anteriores, «hazlo» e «informar de un error». Si abres una tarea en el reloj, también puedes tocar **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj o, si hay unos conectados, los auriculares Bluetooth. La sesión en directo se ejecuta en la aplicación del móvil vinculado. Si el móvil no está conectado, el reloj muestra **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo, ábrelo en el móvil o en el ordenador.

Para enviar, se aplican exactamente las mismas reglas: los borradores se leen enteros, con todos los Cc, Bcc, el asunto, los archivos y el texto; hace falta un sí claro; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz; y los borradores demasiado largos esperan en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La sesión continúa con la pantalla apagada y termina cuando te despides. Consulta la [App de reloj para Wear OS](wear-os.md).

## Pide cosas y envía cuando digas que sí

Pide algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasa al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar cosas, como el horario de una tienda. Te indica que está trabajando y puedes seguir hablando. Cuando tiene la respuesta, The Machine te la dice y te indica dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, todos los Cc y Bcc, el asunto, los archivos y el texto) y te pregunta algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Di que sí claramente, por ejemplo, «sí, envíala», y se enviará ese borrador.

- Envía exactamente el borrador que ha leído. Si omite a una persona, un Cc o Bcc, un archivo, una cantidad, un «no» o el destino de un enlace, no se envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda en pantalla para que lo revises. Si el borrador cambia, lo lee y vuelve a preguntarte.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda en pantalla para que lo revises. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no dices que sí claramente, no se envía nada. El sí tiene que responder a la pregunta sobre el envío, el evento o la incidencia. Decir que sí a «¿Quieres que lo vuelva a leer?» no hace nada.
- Si ya has visto u oído un borrador, no vuelve a leerlo. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea: añadir eventos, invitar a personas o cambiar una incidencia de Linear. The Machine te dice qué va a pasar y un solo sí puede confirmar varias acciones.
- «¿Qué he enviado?» hace que lea el mensaje enviado.
- Estos pasos requieren la pantalla: el último paso en un sitio (enviar un formulario, reservar, pagar o aceptar condiciones), iniciar sesión o pasarle algo a un compañero de equipo. The Machine te lo indica y el botón aparece en la tarjeta. Pregunta por qué y te lo explicará.
- Invitar a personas con una nota más larga o añadir más de seis eventos a la vez requiere que mires primero la pantalla. Después basta con decir que sí.
- Los eventos y las incidencias se gestionan por voz con la voz más reciente. Si un evento está en otro lugar y tiene su propia zona horaria, queda en pantalla. Los demás se indican según tu hora.
- Para un evento o una incidencia, hace una pregunta breve: qué, cuándo y quién. Di que sí en cuanto sepas de qué se trata, con tus propias palabras. Si aún falta algún dato, como una segunda persona invitada, solo te pregunta por eso. «Sí, pero hasta la una» lo cambia primero. Si no detecta tu sí dos veces, te indica qué botón tocar y lo abre ahí.
- Di «envía todos los que están listos» y te dirá quiénes son en una sola pregunta. Si dices que sí, los envía todos.
- Después de que digas que sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshazlo», «espera» o «no lo envíes, por favor». Si hay dudas, se cancela. Cuando se confirma, te dice «Cancelado» o que ya era demasiado tarde.
- Si la llamada termina antes de que The Machine sepa si se ha enviado algo, te lo dice. La tarea también lo muestra.
- Una vez enviado, The Machine dice «Enviado» y la tarea muestra **Enviado a** esa persona, junto con la hora. Si no se ha podido enviar, te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprueba, no lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, igual que con **Hazlo**. Di «informar de un error» para enviar un informe de error, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca reproducir para escucharla. **Cedar** es la predeterminada. Las voces de ChatGPT, como Cove, solo están disponibles cuando [hablas con tu plan de ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, debajo de una línea **Conversación en directo**, para que puedas volver a leerlo más tarde.

## Qué necesitas

En una Machine alojada por nosotros, Hablar en directo funciona con cualquier IA e incluye 60 minutos al mes.

- La primera vez, te pregunta si puede enviar tu voz a Microsoft Azure.
- **Ajustes**, **General**, **Entrada de voz** muestra los minutos que te quedan. The Machine te avisa cuando te quedan 10.
- Los minutos nuevos se añaden el día 1. Hasta entonces, puedes seguir usando el micrófono en un chat.
- Si tienes tu propia clave de API de OpenAI, Hablar seguirá funcionando con ella cuando se agoten los minutos incluidos. OpenAI cobra por minuto y la barra te lo indica.

Si usas tu propio ordenador, tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluida en los planes que la ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** indica si Hablar en directo está listo. Si no tienes OpenAI, no aparece la onda. Después de reiniciar o iniciar sesión de nuevo, puede tardar uno o dos minutos en volver. El audio va directamente de tu navegador a OpenAI, o a Microsoft Azure durante los minutos incluidos.

## Habla con tu plan de ChatGPT

En tu propio ordenador, la voz de [Chat](main-chat.md#talk-with-it) puede funcionar con tu plan de ChatGPT de pago a través de Codex de OpenAI, sin pagar por minuto.

1. Toca la onda. La primera vez, pulsa **Descargar** (unos 100 MB).
2. Pulsa **Empezar a hablar** o **Abrir ChatGPT** si aún no has iniciado sesión en Codex.

Habla con la voz que hayas elegido en ChatGPT, como Cove. Para cambiarla, abre ChatGPT y ve a sus ajustes, en Voz. La próxima conversación por voz usará esa voz. La respuesta tarda unos segundos más que con una clave de OpenAI. Cuando se agoten los minutos del plan para hablar, te lo dirá. Podrás seguir escribiendo.

## Habla en la app de Claude

¿Solo tienes Claude? Habla en la app de Claude con The Machine conectada: consulta [Habla con ella en la app de Claude](ai-connections.md#talk-to-it-in-the-claude-app).

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra aplicación lo esté usando. Ciérrala e inténtalo de nuevo.
- **La conversación en directo no pudo empezar**: comprueba que has iniciado sesión en ChatGPT o que la clave de OpenAI es correcta, e inténtalo de nuevo.
- **La conversación ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: inténtalo de nuevo dentro de un minuto.
- **La conversación terminó por sí sola**: el servicio de voz terminó la llamada. A veces lo hace al oír palabras inofensivas. Normalmente, Hablar se reanuda al cabo de un momento en la misma tarea, y el borrador que estaba leyendo queda en pantalla, listo para enviarlo. Si no puede continuar, oirás dos tonos cortos y Hablar te dirá si se ha enviado algo. Vuelve a empezar para continuar.
- **Hablar requiere un plan de ChatGPT de pago**: OpenAI no ofrece esta voz en el plan gratis. Puedes seguir escribiendo.
- **Hablar con Codex no funciona ahora mismo**: puede que OpenAI haya cambiado algo. Puedes seguir escribiendo. Una actualización de The Machine podría hacer que vuelva a funcionar.
- **La conversación en directo perdió la conexión**: vuelve a empezar. Lo que se ha dicho permanece en el chat.
- Si te dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
