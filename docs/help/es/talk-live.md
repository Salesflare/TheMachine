---
title: Hablar en vivo
area: cards
summary: Una conversación por voz con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu visto bueno.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 0dc851a2fcac51b7
---
## Inicia una conversación

En el chat de una tarea, toca la onda que aparece junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine responde en voz alta. Habla por encima para interrumpirla.

Conoce esta tarea: sus mensajes, su borrador y su chat. También puede buscar información sobre tus otras tareas. Di «marca esto como hecho», «posponlo hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. «Mañana» significa mañana, aunque sea fin de semana, y te dice el día en que vuelve la tarea. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indique tu navegador. En una Machine alojada, con la nueva voz, habla en un solo idioma: el que esté configurado en Entrada de voz o, si no hay ninguno, el de la app. Si le pides otro idioma, cambia. No responde a toses, ruidos ni a otros idiomas, que tampoco aparecen en la transcripción.

La barra incluye **Silenciar** y **Terminar**. Si te despides, la llamada termina sola. La conversación puede durar hasta 10 minutos; durante el último minuto verás una cuenta atrás. Vuelve a empezar para continuar.

## Habla con todas tus tareas

Toca **Hablar** en la barra lateral, o en el menú si estás en el móvil. The Machine te dice cuántas tareas hay pendientes y va repasando una por una las de **Para ti**, en el orden en que aparecen en tu lista. Te avisa cuando una tarea marcada como **Preparando…** está lista.

Hablar tiene su propia página: la tarea en curso aparece arriba, con su borrador y **Abrir el chat**. Mientras tu Machine trabaja en esa tarea, el robot la muestra abajo e indica debajo qué está haciendo, por ejemplo, «Escribiendo el borrador».

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea se guarda en su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para...» para añadir una sin perder tu sitio.

Al limpiar spam o boletines, nombra cada correo en pocas palabras y pregunta qué hacer. Responde como lo harías con una persona: «todo spam», «conserva el segundo» o «saltar» para dejarlo como está. Te repite las opciones y solo las guarda cuando das un sí claro, por ejemplo, con **Guardar elección**. No cambia nada antes de eso.

Si hay un paso que no puede hacer por voz, como **Mantener** o **Cancelar** en una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en pantalla y sigue adelante. Marcar como hecho y posponer sí funcionan.

Si preguntas por una persona, organización, proyecto, reunión o promesa, lo busca y te lo muestra. Puede leer los mensajes anteriores y posteriores a uno, o enumerar los mensajes según quién los haya enviado y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las de **Hecho / descartado**. Para cualquier otra cosa, envía la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda tus conversaciones anteriores. Pregunta «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra permanece abajo y **Hablar** te lleva de vuelta. Esta conversación puede durar hasta 30 minutos. Sigue en segundo plano en ordenadores y Android. En iPhone, se detiene cuando sales de la app.

Si recargas o cierras la página, Hablar termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS emparejado, puedes iniciar Hablar en la barra lateral tocando **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón de la asistente del reloj (al mantenerlo pulsado, después de sus [respuestas instantáneas](wear-os.md#instant-answers)). Repasa las tareas de **Para ti** una por una, gestiona borradores, búsquedas y conversaciones anteriores, y responde «hazlo» o «informa de un error». Al abrir cualquier tarea en el reloj, también puedes elegir **Hablar** para esa tarea.

El audio usa el micrófono y el altavoz del reloj o, si hay unos conectados, unos auriculares Bluetooth. La sesión en vivo se ejecuta en la app del teléfono emparejado. Si el teléfono no está conectado, el reloj indica **Teléfono no conectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: lee los borradores completos, con todos los destinatarios en Cc y Cco, el asunto, los archivos y el texto; exige un sí claro; muestra **Deshacer** con una cuenta atrás en la pantalla del reloj y por voz, y deja en espera los borradores demasiado largos para leerlos en voz alta. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Terminar** y la cuenta atrás del último minuto. La conversación continúa con la pantalla apagada y termina cuando te despides. Consulta la [App de reloj para Wear OS](wear-os.md).

## Pide cosas y confirma los envíos

Pide algo, por ejemplo, «escribe una respuesta diciendo que el jueves me va bien», y The Machine lo envía al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te muestra que está buscando y puedes seguir hablando. Cuando tiene la respuesta, The Machine te la dice y te cuenta dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta, incluidos los destinatarios, todos los campos Cc y Cco, el asunto, los archivos y el texto, y pregunta algo como «¿Envío esta respuesta por correo a Sam?». No hace falta que tengas el teléfono en la mano. Di que sí claramente, por ejemplo, «sí, envíalo», y el borrador se enviará.

- Envía exactamente el borrador que ha leído. Si se ha dejado fuera a una persona, un destinatario en Cc o Cco, un archivo, una cantidad, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si se lo deja fuera dos veces, el borrador queda en espera para que lo revises en pantalla. Si el borrador cambia, lo vuelve a leer y te pregunta otra vez.
- Si el borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda en espera para que lo revises en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no envía nada. El sí debe responder a la pregunta sobre el envío, el evento o el problema: decir que sí a «¿Quieres que lo vuelva a leer?» no hace nada.
- Si ya has visto u oído un borrador, no lo vuelve a leer. Solo te pregunta algo como «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea, como añadir eventos, invitar a personas o cambiar un problema de Linear. Hablar te dice qué va a pasar y un solo sí puede confirmar varias acciones.
- Si preguntas «¿Qué he enviado?», lee el mensaje que se envió.
- Estos pasos requieren la pantalla: el último paso en un sitio web (enviar un formulario, hacer una reserva, pagar o aceptar las condiciones), iniciar sesión o pasarle algo a un compañero de equipo. Hablar te lo dice y el botón está en la tarjeta. Pregunta por qué y te lo explica.
- Los eventos y los problemas se pueden gestionar por voz con la nueva voz. Si un evento tiene su propia zona horaria, queda en espera para que lo revises en pantalla. Los demás se indican según tu hora.
- Para un evento o un problema, hace una pregunta completa: qué, cuándo, dónde, la nota y quién. Si te lo pregunta con otras palabras, lo pregunta una vez más. Después dice «Aprueba este elemento en pantalla» y lo abre allí.
- Di «envía todos los que estén listos» y te dirá quiénes son en una sola pregunta. Un sí los envía todos.
- Después de un sí, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshazlo» o «espera». Cuando esté confirmado que se ha cancelado, te lo dirá. Si ya es demasiado tarde, también te lo dirá.
- Si la llamada termina antes de que Hablar sepa si se ha enviado algo, te lo dice. La tarea también lo muestra.
- Una vez enviado, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona, con la hora. Si falla, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprueba y nunca lo adivina.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe de errores, igual que con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la opción predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, bajo la línea **Habló en vivo**, para que puedas consultarlo más tarde.

## Qué necesitas

En una Machine alojada por nosotros, Hablar en vivo funciona con cualquier IA e incluye 60 minutos al mes.

- La primera vez, te pregunta si puede enviar tu voz a Microsoft Azure.
- **Ajustes**, **General**, **Entrada de voz** muestra los minutos que te quedan. Hablar te avisa cuando quedan 10.
- Se añaden minutos nuevos el día 1. Hasta entonces, puedes seguir usando el micrófono en un chat.
- Si tienes tu propia clave de API de OpenAI, Hablar sigue funcionando con ella cuando se agotan los minutos. OpenAI te cobra por minuto y la barra lo indica.

En tu propio ordenador, tu Machine necesita una de estas opciones:

- Iniciar sesión con ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra lo indica. Si tienes las dos opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** indica si Hablar en vivo está listo. Si no tienes OpenAI, no aparece la onda. Después de reiniciar o iniciar sesión de nuevo, puede tardar uno o dos minutos en volver a aparecer. El audio va directamente desde tu navegador a OpenAI o a Microsoft Azure para los minutos incluidos.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se ha podido iniciar Hablar en vivo**: comprueba que has iniciado sesión en ChatGPT o revisa tu clave de OpenAI, y vuelve a intentarlo.
- **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**: vuelve a intentarlo dentro de un minuto.
- **Hablar ha terminado solo**: el servicio de voz ha terminado la llamada. Oirás dos tonos cortos y Hablar te dirá si aún se está enviando algo. Vuelve a empezar para continuar.
- **Hablar en vivo ha perdido la conexión**: vuelve a empezar. Lo que se haya dicho permanece en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
