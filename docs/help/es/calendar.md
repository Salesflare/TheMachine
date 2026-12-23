---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: 1c012dc82573c0b0
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión aparece en dos calendarios, solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona; nunca generan una tarea. Los eventos que duran todo el día o varios días se muestran como eventos de día completo en cada uno de los días que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada como «Con» y el nombre de la otra persona. Si una promesa trata de una reunión de ese día con la misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra: **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Las tareas que parecen estar hechas, porque ya has respondido o porque su ejecución las ha marcado como hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver días posteriores o hacia arriba (o pulsa **Mostrar días anteriores**) para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra una línea en la parte superior con la fecha desde la que empieza. Cuando se haya cargado tu [historial](history.md), podrás retroceder aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador muestra hasta tres elementos al día; en el móvil muestra puntos y, al tocar uno, aparecen los elementos de ese día.

**Hoy**, ‹ y › en la parte superior te permiten desplazarte por las semanas o los meses. La vista que elijas se guarda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro, pero se pueden leer. El resto se indican como **+N**; al pulsar ahí, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de su tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo, dónde y quiénes participan. Las personas que conoce tu Graph, y las organizaciones y proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, aparecerá el nombre que tenga esa persona en tu Graph o, si no lo hay, su dirección.

Si una reunión tiene una tarea, al hacer clic en la fila se abre la reunión y, al hacer clic en la etiqueta de la tarea (**Tarea**, **Preparación lista**), se abre la tarea. En el móvil, abre la reunión y toca la tarea que aparece bajo **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha la abre allí. Consultarla no cambia nada.

Si una reunión tiene una sala reservada, aparece debajo de la ubicación, nunca como persona ni en tu Graph.

El enlace de una reunión aparece con el nombre de su servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen bajo **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento del aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan si sus fechas coinciden o si una empieza donde termina la otra.

El viaje aparece como una sola franja que abarca sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada actividad, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces un segundo pedido para el mismo evento, se añade al que ya existe. Si reservas el evento en tu buzón de trabajo, se clasifica como Trabajo; de lo contrario, como Personal. Las entradas para algo que tenga lugar durante un viaje se añaden al viaje.

Si un viaje aún no ha empezado, tu Machine te indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no has reservado cómo ir del aeropuerto al hotel. Esas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si no hay ningún alojamiento en el viaje, no se indica nada sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha generado una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otras personas, como el vuelo de un compañero de trabajo que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si alguna no los incluye, por ejemplo, un correo reenviado o de un sitio de reservas pequeño, tu [modelo](model.md) la lee en segundo plano, unas pocas a la vez, y espera si estás cerca del límite de uso. Los correos de reservas del año de [historial](history.md) que conserva tu Machine se leen en segundo plano cuando se carga ese historial.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está contraída y muestra su duración; **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propios botones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda ahí. Si puedes cambiar una reunión, pulsa **Notas** debajo de su formulario para abrirlas.

Si tienes conectados [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción, en Transcripción, con las etiquetas **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran ambas.

También se pueden añadir notas al evento de calendario de la reunión, después de que haya empezado, o por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si son pasos siguientes claros. Si las mismas notas llegan por dos vías, se crea una sola tarea, cuya fuente es la reunión: «Fuente: notas de» la reunión.

Las promesas que se hacen por ti en una reunión también cuentan, incluso si están en notas que te reenvía un compañero. Hay dos cosas que primero se revisan: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar el precio o hacer un pago, y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas pendientes con quién se encarga de cada una, en el idioma de la reunión, además de uno o dos apartados según el tipo de reunión, como las objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no está disponible, las notas de la aplicación; también consulta quiénes estaban invitados según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya interpretado mal se escriben tal como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo se asigna un nombre a las personas sin identificar cuando está claro quiénes son. Si en la reunión se menciona el cargo o la organización de alguien, aparece en **Personas** y tu Graph lo aprende.

**Contrastado con la presentación** señala cifras, nombres o datos mencionados en la reunión que contradicen lo que dice un archivo compartido. Revisa los archivos enviados por correo a los invitados cerca de la fecha de la reunión y tus propios documentos relacionados, de [Documentos](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha revisado.

Se genera una vez por reunión, con tu modelo de fondo más económico y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no ha podido hacerlo, aparece **Reintentar**.

También puedes pedirle a The Machine que las añada. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy sobre el tablero». Una transcripción se añade a Transcripción y un resumen, a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine usa ambas para buscar tareas de seguimiento de la reunión. Se clasifican como Trabajo o Personal, igual que la reunión, y solo se envían a tu equipo si la reunión también se comparte con él.

Los detalles de una reunión aparecen siempre que la abras: desde una cronología, una búsqueda de mensajes o como fuente de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: pulsa **Atrás** arriba a la izquierda o el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu calendario personal de Google. Outlook y otros calendarios solo se muestran. **Nuevo evento** añade uno (en el móvil está bajo **+** en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario sin invitados para cambiarlo o **Eliminar** para borrarlo (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige una sugerencia o conserva el texto que has escrito.

Con una instalación autoalojada de Machine, también puedes elegir tu propio servicio Photon para buscar direcciones o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Las personas que recibirán una invitación aparecen encima del botón, que indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué cambiará y solo se hace si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no tienes un calendario conectado, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente de los dos. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece un nuevo conflicto mientras la tarea sigue abierta, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si más adelante se crea o cambia una reunión.

Los eventos de día completo, disponibles y provisionales nunca cuentan, y cada conflicto solo aparece una vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni la ausencia de la oficina de Google. Lo mismo ocurre con un bloque propio que incluya otras reuniones, como una jornada en la oficina: solo pueden generar conflictos las reuniones que contiene. Un bloque sin otras personas ni reuniones, como un vuelo, sí puede coincidir con un evento que incluya a otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué coincide: los dos primeros elementos y cuántos más hay. Si no haces nada con una tarea, se cierra automáticamente cuando su conflicto forma parte de otra tarea o resulta que no era un conflicto.

## Prepárate para tus reuniones

Antes de una reunión con personas de fuera de tu empresa, The Machine crea una tarea: **Prepárate para** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información de su trayectoria si se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas. Cada línea indica la reunión o el mensaje del que procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decisiones o cosas que llevar:** lo que hay que decidir o llevar, y lo que probablemente les interese.

Aparece la mañana de un día laborable: el mismo día de la reunión si es por la tarde y, si no, el día laborable anterior. Está pensado para consultarlo: cuando lo hayas leído, pulsa **Hecho**. Si incluye una promesa o pregunta que requiere una acción, tendrá su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine te responderá o incorporará tu nota al resumen, por ejemplo, en **Decisiones o cosas que llevar**, y aprenderá de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una versión preliminar, desactivada hasta que actives `meeting_practice` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando esté activada, si un resumen de Trabajo incluye historial y hay algo que resolver, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, revisa el texto y toca **Responder**. Una simulación te hace hasta tres preguntas basadas en el resumen y tus respuestas. No sabe lo que piensa nadie. Si tienes disponible una voz local, puede leer las preguntas en voz alta después de que uses el micrófono.

Cuando tengas configurada la opción [Hablar en vivo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. La persona simulada habla primero y reacciona a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. Nada de lo que digas se guarda en el chat de la tarea.

Después de una respuesta, elige **Recibir comentarios** para ver una oportunidad que no hayas aprovechado y una respuesta mejor, si el resumen ofrece suficiente información. La práctica usa tu modelo y los ajustes de entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat habitual para guardar los cambios que quieras conservar.

Las reuniones anteriores cuentan si incluyen a alguien de fuera, sea cual sea el nombre de la reunión y la dirección que haya usado. The Machine consulta las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te hayan enviado por correo; si no hay, consulta la transcripción o las notas del evento del calendario. Da más peso a las más recientes y no muestra como pendiente un asunto que ya se haya resuelto después.

También cuentan las notas y los mensajes de [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Un resumen de Trabajo no consulta notas personales ni información de la Machine de otra persona. El texto es solo para ti: no se incluye en un traspaso ni se puede enviar para revisión. Si no hay notas, no aparecen esas líneas.

Usa la información que ya hay en tu Machine. Si es tu primera reunión con alguien de una empresa, también consulta la página principal del sitio web de la empresa.

También hace una breve búsqueda en la web sobre el nombre y la empresa de esa persona. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu cuenta de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si tienes una clave de API de OpenAI u otro modelo y no has configurado ningún proveedor, no se hace ninguna búsqueda. Para desactivar solo las búsquedas con tu cuenta, cambia `meeting_prep_signin_search` a `false` en `config.json`.

Solo se envían a la búsqueda el nombre público, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace, pero nadie lo verifica: ábrelo antes de confiar en lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una reunión que hayas aceptado puede tener un resumen antes de que hayas intercambiado una palabra: a qué se dedica la empresa, qué significa para ti y quién es esa persona, si se sabe. Si solo tienes un nombre de pila, solo conserva los resultados de la búsqueda cuando apuntan a una única persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se consulta ni se busca información.

Si una reunión se repite, solo se crea un resumen cuando hay novedades desde la última vez: un mensaje, notas o una promesa. Indica qué hay de nuevo, no lo que decía el resumen anterior. Aparece cuando termina la reunión anterior y se crea como máximo para dos reuniones recurrentes al día.

Una reunión solo con tu equipo tiene un resumen únicamente si las notas anteriores de la misma serie (o del mismo título, si hay una reunión en la serie) dejan algún asunto pendiente para ti: un paso que te corresponde, una pregunta dirigida a ti, una decisión por tomar o una promesa que hayas hecho. Los pasos pendientes que solo corresponden a tus compañeros no generan un resumen. No busca información sobre ellos y, si puede, el resumen llega la misma mañana de la reunión.

Si no hay nada útil que añadir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si una reunión cambia de hora, conserva su tarea. Si la descartas, no vuelve a aparecer; si se cancela, la tarea se cierra automáticamente.

Si una actualización cambia el contenido de un resumen, se vuelven a redactar una sola vez los resúmenes abiertos de reuniones futuras, con la información nueva. Conservan el título, las fuentes y el lugar que ocupan en tu lista. Los que hayas cambiado, pospuesto o cerrado no cambian. Tampoco se actualiza el de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea bajo **Tarea**, a un toque de su chat.
