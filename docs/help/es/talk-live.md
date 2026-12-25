---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu aprobación.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 8338f471c129780a
---
## Inicia una conversación

En el chat de una tarea, toca la onda que aparece junto al micrófono y permite el acceso al micrófono si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Habla por encima para interrumpirla.

Conoce esta tarea: sus mensajes, su borrador y su chat. También puede buscar tus otras tareas. Di «marca esto como hecho», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la aplicación y en los idiomas que indique tu navegador. En una Machine alojada con la voz más reciente, habla un solo idioma, el que hayas elegido en Entrada de voz o, si no, el de la aplicación. Pídele que use otro idioma y cambiará. No responde a la tos, al ruido ni a otros idiomas, que tampoco aparecen en la transcripción.

La barra incluye **Silenciar** y **Finalizar**. Si te despides, la conversación termina sola. Puede durar hasta 10 minutos. Durante el último minuto, aparece una cuenta atrás. Inicia otra conversación para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (o en el menú, si usas un móvil). The Machine te dice cuántas tareas hay pendientes y va pasando por las de **Para ti**, en el orden en que aparecen en la lista. Te avisa cuando está lista una tarea que aparecía como **Preparando…**.

Hablar tiene su propia página: la tarea en la que está aparece arriba, junto con su borrador y **Abrir el chat**. Mientras tu Machine trabaja en esa tarea, el robot aparece abajo y muestra lo que está haciendo, por ejemplo, «Escribiendo el borrador».

Pídele que lea un borrador, lo cambie, posponga la tarea, la marque como hecha o pase a la siguiente. Lo que digas sobre una tarea se añade a su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para…» para añadir una sin perder el hilo.

Al limpiar spam o boletines, te dice en pocas palabras de qué trata cada correo y te pregunta qué quieres hacer. Responde como lo harías con otra persona: «todo es spam», «guarda el segundo» o «saltar» para dejarlo como está. Repite las opciones que has elegido y solo las guarda cuando das un sí claro, por ejemplo, al tocar **Guardar elección**. No cambia nada antes de eso.

Si hay un paso que no puede hacer por voz, como Mantener o Cancelar una suscripción, iniciar sesión o copiar un borrador, te dice que tienes que hacerlo en la pantalla y pasa al siguiente. Marcar como hecha y posponer la tarea sí funcionan.

Pregúntale por una persona, una organización, un proyecto, una reunión o una promesa. Lo buscará y te lo mostrará. Puede leer los mensajes anteriores y posteriores a uno, o enumerar mensajes por remitente y fecha. También puede descartar, cambiar el nombre o volver a abrir tareas, incluidas las de **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te dice la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra sigue abajo y **Hablar** te lleva de vuelta. Esta conversación puede durar hasta 30 minutos. Sigue activa en segundo plano en ordenadores y Android. En iPhone, se detiene cuando la aplicación deja de estar en pantalla.

Si recargas o cierras la página, Hablar termina. Si sigue abierta en otro dispositivo, elige **Terminarlo y empezar aquí**.

## En tu reloj

En un reloj Wear OS emparejado, **Hablar** en la pantalla principal, el mosaico **Hablar** o el botón del asistente del reloj (manteniéndolo pulsado, después de sus [respuestas instantáneas](wear-os.md#instant-answers)) inicia Hablar con la barra lateral completa. Recorre las tareas de **Para ti** una por una y se ocupa de los borradores, las búsquedas, las conversaciones anteriores, «hazlo» e «informa de un error». Al abrir una tarea en el reloj, también puedes elegir **Hablar** para hablar solo de esa tarea.

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. La sesión en vivo se ejecuta en la aplicación del teléfono emparejado. Si el teléfono no está conectado, el reloj muestra **Teléfono desconectado** y no inicia la sesión.

Hablar en el reloj no cuenta como ver un borrador en pantalla. Para leerlo tú, ábrelo en el teléfono o el ordenador.

El envío sigue exactamente las mismas reglas: los borradores se leen enteros, con todos los destinatarios en Cc y Cco, el asunto, los archivos y el texto; hace falta un sí claro; la cuenta atrás de **Deshacer** aparece en la pantalla del reloj y también funciona por voz. Si un borrador es demasiado largo, tendrás que revisarlo en pantalla. El reloj muestra **En marcha**, la tarea actual, **Silenciar**, **Finalizar** y la cuenta atrás del último minuto. La conversación sigue aunque la pantalla esté apagada y termina cuando te despides. Consulta [App de reloj para Wear OS](wear-os.md).

## Pide cosas y confirma antes de enviar

Pide algo, por ejemplo, «escribe una respuesta diciendo que el jueves me va bien», y The Machine lo pasa al chat de la tarea como si lo hubieras escrito. El chat sigue sus reglas habituales.

El chat también puede buscar información, por ejemplo, el horario de apertura de una tienda. Te muestra que está buscando y puedes seguir hablando. Cuando encuentra la respuesta, The Machine te la dice y te indica dónde la encontró.

Para enviar un borrador, díselo. The Machine lo lee en voz alta (a quién va dirigido, todos los destinatarios en Cc y Cco, el asunto, los archivos y el texto) y te pregunta, por ejemplo, «¿Envío esta respuesta a Sam por correo?». Puedes hacerlo con el móvil en el bolsillo. Di un sí claro, como «sí, envíalo», y se enviará el borrador.

- Envía exactamente el borrador que ha leído. Si omite a alguien, un destinatario en Cc o Cco, un archivo, un importe, un «no» o el destino de un enlace, no envía nada y te dice qué ha omitido. Si lo omite dos veces, el borrador queda pendiente en pantalla. Si el borrador cambia, lo vuelve a leer y te pregunta otra vez.
- Si un borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), queda pendiente en pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no se envía nada.
- Si ya has visto o escuchado un borrador, no vuelve a leerlo. Solo te pregunta, por ejemplo, «¿Se lo envío a Pat?».
- Lo mismo se aplica a otros pasos de una tarea, como añadir eventos, invitar a personas o cambiar una incidencia de Linear. Hablar te dice qué va a pasar y un solo sí puede confirmar varios pasos.
- Si preguntas «¿qué he enviado?», lee el mensaje enviado.
- Algunas cosas aún requieren usar la pantalla, como iniciar sesión, enviar un formulario o pasarle algo a un compañero de equipo. Hablar te lo dice antes y muestra el botón en la tarjeta.
- Di «envía todos los que estén listos» y te dirá quiénes son en una sola pregunta. Un sí los envía todos.
- Después de que confirmes, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshacer» o «espera».
- Cuando se envía, Hablar dice «Enviado» y la tarea muestra **Enviado a** esa persona y la hora. Si no se ha podido enviar, Hablar te explica por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo supondrá.

También puedes tocar **Aprobar**.

Di «hazlo» para que The Machine empiece a trabajar en la tarea, igual que con **Hazlo**. Di «informa de un error» para enviar un informe, como al tocar **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, dentro de **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que se dice aparece en el chat de la tarea, bajo una línea **Habló en vivo**, para que puedas volver a leerlo más adelante.

**Practicar por voz** en las instrucciones de una reunión (una versión preliminar, desactivada de forma predeterminada) es la excepción: practica con una otra parte simulada, no guarda nada y no puede buscar información ni enviar nada ([Calendario](calendar.md)).

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General** y **Entrada de voz** indican si Hablar en vivo está listo. Sin OpenAI, no aparece la onda. Después de reiniciar o iniciar sesión de nuevo, puede tardar uno o dos minutos en volver a aparecer. El audio va directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes del navegador.
- **El micrófono está desactivado para The Machine**: en la aplicación de escritorio, actívalo en los ajustes del ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se ha podido iniciar el micrófono**: puede que otra aplicación lo esté usando. Ciérrala y vuelve a intentarlo.
- **No se ha podido iniciar Hablar en vivo**: comprueba tu cuenta de ChatGPT o tu clave de OpenAI y vuelve a intentarlo.
- Si **Hablar ha tardado demasiado en iniciarse** o la IA de tu Machine **no responde**, vuelve a intentarlo dentro de un minuto.
- **Hablar en vivo ha perdido la conexión**: vuelve a iniciarlo. Lo que se haya dicho seguirá en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
