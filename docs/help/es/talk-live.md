---
title: Hablar en vivo
area: cards
summary: Una conversación hablada con The Machine sobre una tarea, con la voz de OpenAI. Funciona en el chat de la tarea y solo envía un borrador cuando das tu aprobación.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 42f5b9dd6bfcfcf7
---
## Inicia una conversación

En el chat de una tarea, toca la onda junto al micrófono y permite el acceso si te lo pide. Cuando la barra indique **En marcha**, habla como si estuvieras en una llamada. The Machine te responde en voz alta. Habla por encima para interrumpirla.

Tiene presente esta tarea: sus mensajes, el borrador y el chat. También puede consultar tus otras tareas. Di «márcala como hecha», «posponla hasta mañana a las 9» o «no hace falta» y lo hará. Di «no, eso no» justo después para deshacerlo. Las horas siguen la zona horaria de tu [Horario laboral](work-hours.md).

Escucha en el idioma de la app y en los idiomas que indique tu navegador. No responde a toses, ruidos ni a otros idiomas, y no los incluye en la transcripción.

La barra tiene las opciones **Silenciar** y **Finalizar**. Despídete y la conversación terminará sola. Dura hasta 10 minutos; durante el último minuto verás una cuenta atrás. Vuelve a empezar para continuar.

## Habla sobre todas tus tareas

Toca **Hablar** en la barra lateral (o en el menú, si usas un móvil). The Machine te dice cuántas tareas están pendientes y va revisando una por una las de **Para ti**, en el orden de la lista. Te avisa cuando una tarea que está **Preparando…** ya está lista.

Hablar tiene su propia página: la tarea activa aparece arriba, con su borrador y la opción **Abrir el chat**.

Pídele que lea un borrador, lo cambie, lo posponga, lo marque como hecho o pase a la siguiente tarea. Lo que digas sobre una tarea aparecerá en su chat. Menciona las tareas nuevas cuando hay una pausa. Di «añade una tarea para…» para agregar una sin perder tu sitio.

Pregúntale por una persona, una organización, un proyecto, una reunión o una promesa: lo buscará y te lo mostrará. Puede leer los mensajes justo antes y después de otro mensaje, o enumerar los mensajes según quién los envió y cuándo. También puede descartar, cambiar el nombre o volver a abrir tareas, incluso las que están en **Hecho / descartado**. Para cualquier otra cosa, pasa la pregunta al chat de una tarea nueva y te da la respuesta.

Recuerda las conversaciones anteriores que has tenido con ella. Pregúntale «¿qué decidí sobre la reunión fuera de la oficina?» y te lo dirá, junto con cuándo lo dijiste. Solo Hablar en la barra lateral puede hacerlo.

Mientras tanto, puedes usar otras páginas: la barra se queda abajo y **Hablar** te lleva de vuelta. Esta conversación dura hasta 30 minutos. En ordenadores y Android, continúa en segundo plano. En iPhone, se detiene cuando sales de la app.

## Pide algo y confirma antes de enviarlo

Pídele algo, como «escribe una respuesta diciendo que el jueves me va bien», y The Machine se lo pasará al chat de la tarea como si lo hubieras escrito tú. El chat seguirá sus reglas habituales.

El chat también puede buscar información, como el horario de una tienda. Te muestra que está buscando y puedes seguir hablando. Cuando tenga la respuesta, The Machine te la dirá y te indicará dónde la encontró.

Para enviar un borrador, díselo. The Machine lo leerá en voz alta (a quién va dirigido, todas las personas en copia y copia oculta, el asunto, los archivos y el texto) y te preguntará algo como «¿Envío esta respuesta por correo a Sam?». Puedes hacerlo con el móvil en el bolsillo. Di claramente que sí, por ejemplo «sí, envíala», y se enviará el borrador.

- Envía exactamente el borrador que leyó. Si omite a alguien, una persona en copia o copia oculta, un archivo, una cantidad, un «no» o el destino de un enlace, no se enviará nada y te dirá qué omitió. Si se equivoca dos veces, el borrador te esperará en la pantalla. Si el borrador cambia, volverá a leerlo y te preguntará otra vez.
- Si el borrador es demasiado largo para leerlo en voz alta (más de 4.000 caracteres o más de 20 personas), te esperará en la pantalla. Si no respondes a una pregunta en 3 minutos, caduca.
- Si no das un sí claro, no se envía nada.
- Si ya viste o escuchaste un borrador, no lo volverá a leer. Solo te preguntará algo como «¿Lo envío a Pat?».
- Di «envía todos los que están listos» y mencionará a todos en una sola pregunta. Con un sí, los enviará todos.
- Después de que confirmes, Hablar muestra **Deshacer** con una cuenta atrás. Tócalo o di «deshazlo» o «espera».
- Cuando se envíe, Hablar dirá «Enviado». La tarea mostrará **Enviado a** esa persona y la hora. Si no se pudo enviar, Hablar te dirá por qué. Pregunta «¿se ha enviado?» cuando quieras: lo comprobará, no lo adivinará.

También puedes tocar **Aprobar**.

Di «hazlo» para iniciar The Machine en la tarea, como con **Hazlo**. Di «informa de un error» para enviar un informe de error, como con **Informar de un error** en Ayuda.

## Elige una voz

En **Ajustes**, **General**, ve a **Entrada de voz**, elige una **Voz** y toca el botón de reproducción para escucharla. **Cedar** es la voz predeterminada. La voz Cove de ChatGPT no está disponible.

## Un registro en el chat

Todo lo que digas aparecerá en el chat de la tarea, debajo de la línea **Habló en vivo**, para que puedas leerlo después.

## Qué necesitas

Hablar en vivo usa la voz de OpenAI, así que tu Machine necesita una de estas opciones:

- Una cuenta de ChatGPT: incluido en los planes que lo ofrecen.
- Una clave de API de OpenAI: OpenAI te cobra por minuto y la barra te lo indica. Si tienes ambas opciones, tu Machine usa la clave.

**Ajustes**, **General**, **Entrada de voz** muestra si Hablar en vivo está listo. Si no tienes OpenAI, no aparecerá la onda. El audio va directamente de tu navegador a OpenAI.

## Si no funciona

- **El micrófono está bloqueado**: permite el acceso al micrófono para este sitio en los ajustes de tu navegador.
- **El micrófono está desactivado para The Machine**: en la app de escritorio, actívalo en los ajustes de tu ordenador. En un Mac: Ajustes del Sistema, Privacidad y seguridad, Micrófono.
- **No se pudo iniciar el micrófono**: puede que otra app lo esté usando. Cierra esa app e inténtalo de nuevo.
- **No se pudo iniciar Hablar en vivo**: comprueba tu cuenta de ChatGPT o tu clave de OpenAI e inténtalo de nuevo.
- **Hablar tardó demasiado en iniciarse** o la **asistente de tu Machine no responde**: vuelve a intentarlo dentro de un minuto.
- **Se perdió la conexión de Hablar en vivo**: vuelve a empezar. Lo que se dijo seguirá en el chat.
- Si dice que no entiende lo que dices, comprueba el micrófono o escribe en el chat.
