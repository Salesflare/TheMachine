---
title: Chat
area: cards
summary: Un chat continuo con The Machine para preguntarle lo que quieras o delegarle trabajo en cualquiera de tus tareas.
covers: main-chat
code: dashboard/main-chat.js, dashboard/main-chat-rows.js, machine/app/ask_connect.py, machine/app/answer_shown.py, machine/app/main_chat.py, machine/app/answer_parts.py, machine/app/chat_reactions.py, machine/app/main_chat_voice.py, machine/app/owner_turn.py, machine/store/main_chat.py
order: 4
translated: e45df4197fc0f9f5
---
## Ábrelo

Elige **Chat** en el menú. Se abre donde lo dejaste, tanto en el móvil como en el ordenador. Para hablar de una sola tarea, usa [su propio chat](card-chat.md).

## Qué puedes preguntar

Escríbelo o pulsa el micrófono y dilo. Puedes añadir fotos y archivos: consulta [Añadir archivos](card-chat.md#add-files). Si envías una foto durante una conversación por voz en directo, recibirás una respuesta por escrito y la conversación continuará.

- «¿Qué debería hacer ahora?» o «¿Quién sigue esperando mi respuesta?» se responde con información de tus tareas, mensajes y calendario.
- «¿Cuándo es la revisión de la caldera?» también busca tareas, oportunidades del CRM, comentarios en documentos y tu calendario. «¿Qué me escribió Kim en Teams?» busca en Teams, e iMessage funciona igual.
- «Pospónla hasta el viernes» o «marca la segunda como hecha» se hace al momento, con **Deshacer** debajo.
- «Escríbele a Sam que el viernes me va bien» se convierte en una tarea, y The Machine empieza a trabajar en ella. El resultado aparece en el chat.

Mientras prepara una respuesta, ves qué está haciendo, por ejemplo, «Comprobando tus tareas» o «Leyendo 14 mensajes», y cuánto tiempo lleva haciéndolo.

Envía solo un emoji, como ❤️, 😂 o 🎉, y el robot te devuelve una pegatina. Cuando espera una respuesta o hay un borrador listo, tu emoji cuenta como respuesta, como si lo hubieras escrito. También puedes pedir: «Envíame una pegatina», «otra» o «una de fiesta».

Recuerda lo que has dicho antes, así que puedes seguir sin más. Si hay dos tareas posibles, pregunta a cuál te refieres.

## Cambiar una respuesta

Esta función está disponible para algunas personas mientras la probamos. Pregunta «¿Cuándo puedo quedar con Sam la semana que viene?», «¿Qué debería hacer primero hoy?» o «Compara esos tres presupuestos», y recibirás una respuesta con una lista breve en filas.

- Di o escribe qué quieres cambiar: «quita la segunda», «solo por las mañanas», «pon la última primero», «vuelve a ponerla». También puedes pulsar **Editar** encima de las filas y usar las flechas y **×**.
- Cada fila conserva su número, aunque se eliminen otras.
- Pulsa **Elegir** o di «quédate con la primera». The Machine creará una tarea para esa opción. No se reserva, envía ni pide nada hasta que lo confirmes allí. Si es una reunión, te dirá si la otra persona recibirá una invitación por correo o te preguntará si quieres escribirle.
- **Deshacer** revierte el último cambio y también una selección, siempre que no haya pasado nada con la tarea.

Pregunta «¿Cómo han ido nuestros costes de alojamiento este año?» para ver un gráfico y cambia el periodo encima del gráfico o diciendo «los últimos seis meses». Toca una barra para ver el importe exacto. «Ponlo en un gráfico», «haz una tabla» y «en euros» continúan con lo que acabas de decir. Pregunta «¿Dónde dijo Sam eso?» para ver el mensaje con las palabras resaltadas, o «¿Qué ha cambiado en el contrato de alquiler?» para ver qué se ha quitado y qué es nuevo.

Los horarios disponibles se basan en tu calendario y tu zona horaria. The Machine no sabe cuándo está disponible la otra persona. En Telegram y Slack, las filas aparecen como texto y puedes modificarlas con palabras.

## Conecta las fuentes que necesita una respuesta

Esta función está disponible para algunas personas mientras la probamos. Pregunta «¿Cuándo es mi próxima reunión con Pieter?» sin tener el calendario conectado y recibirás una respuesta de una frase con un botón, como **Conectar Google Calendar**. Cuando lo conectes, la pregunta se responderá automáticamente. No tienes que volver a preguntar.

- Funciona igual si has cerrado sesión en una fuente (**Volver a iniciar sesión**) o la has desactivado (**Activar**).
- Si The Machine aún no conoce una app, una Machine alojada puede ofrecerte crear la conexión.
- La primera lectura puede tardar unos minutos. The Machine te avisa y responde con la información que tenga.
- Pulsa **Ahora no** y dejará de ofrecerlo durante un mes. Debajo de la respuesta queda un enlace pequeño.
- Una tarea o rutina a la que le falta una fuente muestra el mismo botón y, después, continúa automáticamente.
- En Telegram y Slack, recibes un enlace a la app. La respuesta aparece donde preguntaste.

Conectar solo permite a The Machine leer esa fuente o usarla. Todo lo que se envíe sigue esperando tu visto bueno.

## Reacciona con un emoji

Esta función está disponible para algunas personas mientras la probamos. Haz clic en un mensaje de The Machine o tócalo en el móvil y elige un emoji. Para quitarlo, toca el emoji que aparece debajo del mensaje y pulsa **Quitar reacción**. Si ese mensaje te hacía una pregunta, tu reacción cuenta como respuesta una sola vez: cambiarla después no revierte nada. Nunca envía nada.

The Machine también reacciona a tus mensajes, a veces en vez de escribir, por ejemplo, con un corazón cuando le das las gracias. No lo hace mientras hablas.

## Habla con ella

Toca la onda del cuadro de mensaje y permite el acceso al micrófono si te lo pide. Cuando el micrófono y **×** aparecen junto al cuadro de mensaje, habla como si estuvieras en una llamada. Puedes interrumpirla hablando. Lo que decís aparece en el chat. Consulta [Hablar en directo](talk-live.md) para saber qué puedes hacer.

- Continúa a partir de lo que escribiste antes. También puedes seguir escribiendo y ella responderá en voz alta.
- La tarea en la que está trabajando aparece en el chat, junto con su borrador. Para enviarla por voz, escúchalo y di «sí» en voz alta.
- En tu reloj o con [Habla desde cualquier app](mobile-app.md#talk-from-any-app-android) en Android, se usa el mismo chat.
- Lo que dijiste antes con **Hablar** aparece en la parte superior.
- Mientras tanto, puedes ir a otras páginas: una barra pequeña permanece en la parte inferior y **Chat** te lleva de vuelta. **×** detiene la voz, no el chat.

En tu propio ordenador, la conversación por voz puede usar tu plan de ChatGPT: consulta [Hablar con tu plan de ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

¿No aparecen las ondas? Tu Machine aún no tiene voz. Escribir y usar el micrófono funciona igual, incluso cuando ya has agotado los minutos mensuales de **Hablar**.

## También en Telegram y Slack

Si usas The Machine en [Telegram](telegram.md) o le escribes directamente en [Slack](slack.md#the-machine-in-slack), se usa el mismo chat. Pregunta en un sitio y continúa en el otro. La app lo muestra todo y marca discretamente lo que escribiste en otro sitio. Telegram y Slack solo muestran lo que dijiste allí, y recibes las respuestas donde preguntaste. Lo que preguntes en un canal de Slack no aparece en este chat.

Es posible que los administradores de Slack de tu empresa puedan exportar los mensajes directos.

## Borradores

Cuando surge una tarea, aparece como una tarjeta con su borrador y un botón propio. Lee el borrador y pulsa el botón o responde «envíalo». Un sí solo cuenta para un borrador que ya estuviera en pantalla antes de que escribieras. Si el borrador ha cambiado desde entonces, The Machine te muestra primero el nuevo.

En el chat de la tarea aparece una nota breve, como «Lo he acortado, como pediste en Chat». Lo que hablaste se queda aquí: pulsa **Hablaste de ello en el chat** en la tarea para consultar la conversación.

## Qué se guarda

Tu chat se guarda hasta que lo elimines. Se almacena cifrado en tu Machine y forma parte de una [exportación](knowledge-export.md).

- Para copiar un mensaje, tócalo o haz clic en él y pulsa **Copiar**.
- Para eliminar un mensaje, tócalo o haz clic en él y pulsa **Eliminar**. También puedes hacerlo con lo que hayas dicho en voz alta.
- Para eliminarlo todo, pulsa **Eliminar este chat** en la parte superior del chat. Los cambios en tus tareas se conservan, igual que los mensajes en Telegram y Slack.
