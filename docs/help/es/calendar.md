---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 75a3160ccefb6b3e
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos de trabajos que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión aparece en dos calendarios, solo se muestra una vez. Los eventos de un calendario que alguien haya compartido contigo aparecen atenuados, con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada una de las fechas que abarcan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una franja que los abarca, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada con «Con» y el nombre de la otra persona. Si una promesa tiene que ver con una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Una reunión con una tarea pendiente muestra su estado: **Preparación lista**, **Preparando** o **Tarea**. Una tarea que parece completada, porque ya has respondido o porque su ejecución la ha marcado como hecha, no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras el calendario, y muestra una línea en la parte superior que indica desde qué día. Cuando se haya cargado el [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil se muestran tres días.
- **Mes** muestra el mes completo. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten cambiar de semana o de mes. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro, pero se siguen leyendo bien. El resto se muestran como **+N**. Tócalo para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de su tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, verás sus detalles: cuándo, dónde y quién asiste. Las personas que conoce tu Graph, así como las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tiene esa persona en tu Graph o, si no lo hay, su dirección.

**Abrir en Google Calendar** (o **Abrir en Outlook**), en el menú **⋮** de la parte superior derecha, abre el evento en ese servicio. Consultarlo no cambia nada.

Si se ha reservado una sala para una reunión, aparece en el campo del lugar, nunca como persona ni en tu Graph.

El enlace a una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque procedan de distintos buzones: el tren al aeropuerto, los vuelos, el coche, la estancia y el viaje de vuelta. Las reservas se agrupan si sus fechas coinciden o si una empieza cuando termina la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento. Se muestra dónde es, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Si reservas las entradas desde tu buzón de trabajo, el evento es de trabajo; si no, es personal. Las entradas para algo que tenga lugar durante un viaje se añaden al viaje.

Si tienes un viaje próximo, tu Machine te indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ninguna reserva para ir del aeropuerto al hotel. Estas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si el viaje no incluye ninguna estancia, no se muestra información sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea; si se cancela, se elimina. Cuando se cancelan todas las reservas, también se elimina el viaje o el evento.
- Las reservas de otras personas, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si se trata de un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, unos pocos cada vez, y espera si estás cerca del límite de uso. Una vez cargado el [historial](history.md), también se leen en segundo plano los correos de reservas del año que tu Machine conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas. **Transcripción** es lo que se dijo, palabra por palabra. Al principio aparece plegada junto con su duración; pulsa **Mostrar** para abrirla.

Si no se carga, vuelve a intentarlo automáticamente durante unos treinta segundos. Después, pulsa **Reintentar**.

Cada parte tiene su propio botón **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda ahí. En una reunión que puedas modificar, **Notas**, debajo del formulario, las abre.

Si conectas [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, marcadas como **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran ambas.

También puedes añadir notas en el propio evento de calendario de la reunión, una vez que haya empezado, o recibirlas por correo de Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si los próximos pasos están claros. Si recibe las mismas notas por dos vías, crea una sola tarea, con la reunión como origen: «Origen: notas de» la reunión.

Las promesas que alguien hace por ti en una reunión también cuentan, incluso si aparecen en notas que te reenvía un compañero. Primero se comprueban dos cosas: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar el precio o hacer un pago, y que alguien te pida enviar cosas a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la app, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas, con la persona responsable, en el idioma de la reunión. También pueden incluir una o dos secciones propias del tipo de reunión, como las objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no está disponible, las notas de la app, quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya entendido mal se escriben tal como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». A los interlocutores sin identificar solo les asigna un nombre cuando está claro quiénes son. Los cargos o las organizaciones que se mencionan durante la reunión aparecen en **Personas**, y tu Graph los aprende.

**Contrastado con la presentación** muestra cifras, nombres o datos mencionados en la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados cerca de la fecha de la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de fondo más económico y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no ha podido hacerlo, aparece **Reintentar**.

También puedes pedirle a The Machine que las añada. Por ejemplo, en una tarea, dile «añade esta transcripción a la reunión de hoy sobre el tablero». La transcripción se añade a Transcripción y el resumen a Notas. Si una reunión las incluye, el Calendario muestra **Notas** o **Transcripción**.

The Machine lee ambas para encontrar los seguimientos de la reunión. Son de trabajo o personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una cronología, en los resultados de búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla aparte: pulsa **Atrás** en la parte superior izquierda o el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y otros calendarios son solo de consulta. **Nuevo evento** añade uno (en el móvil está en **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero, los que has usado antes y tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige una sugerencia o deja el texto que has escrito.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Solo aparece en tu propio calendario. Las personas invitadas se muestran encima del botón, que indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones al pulsar el botón, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué va a cambiar; solo se aplica si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no has conectado ningún calendario, **Conecta tu calendario** abre Conexiones, donde puedes conectar [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea para ese evento. Si hay un nuevo conflicto mientras la tarea sigue pendiente, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si más adelante se crea o se cambia una reunión.

Los eventos de todo el día, los que aparecen como libre y los provisionales no cuentan, y cada conflicto se muestra una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Tampoco cuenta un bloque tuyo que incluya otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que haya dentro. Un bloque sin nadie más ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que tenga a otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué entra en conflicto: primero los dos primeros y luego cuántos más hay. Una tarea en la que no hayas hecho nada se cierra automáticamente si su conflicto ya está incluido en otra tarea o si resulta que no había conflicto.

## Preparación para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar** la reunión. Incluye un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información sobre su trayectoria si está disponible.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes son las fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** qué salió de reuniones anteriores con las mismas personas. Cada línea indica la reunión o el mensaje de donde procede.
- **Promesas pendientes:** lo que aún os debéis mutuamente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que resolver o llevar, y qué es probable que les interese.

La tarea llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está pensada para leerla: pulsa **Hecho** cuando la hayas leído. Las promesas o preguntas que requieran una acción tienen su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes: The Machine te responde o incorpora tu nota al resumen, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una vista previa inicial. Está desactivada hasta que `meeting_practice` la active en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando está activada, si un resumen de trabajo incluye historial y algo que resolver, puedes elegir **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, comprueba el texto y pulsa **Responder**. La simulación te hace hasta tres preguntas basadas en el resumen y tus respuestas. No sabe qué piensa nadie. Si tienes disponible una voz local, puede leer las preguntas en voz alta después de que uses el micrófono.

Si has configurado [Hablar en directo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. La otra parte simulada habla primero y reacciona a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. Lo que digas no se guarda en el chat de la tarea.

Después de responder, elige **Recibir comentarios** para conocer una oportunidad que se te ha escapado y una respuesta mejor, si el resumen permite sugerirla. La práctica usa la configuración de tu modelo y de entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat habitual para los cambios que quieras conservar.

Se tienen en cuenta las reuniones anteriores en las que haya participado alguien ajeno a tu empresa, independientemente del nombre de la reunión y de la dirección que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de la app de reuniones o las que te haya enviado por correo. Si no hay, lee la transcripción o las notas del evento del calendario. Las notas más recientes tienen más peso, y no se muestra como pendiente un asunto que se haya resuelto después.

También se tienen en cuenta las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Los resúmenes de trabajo no leen notas personales ni nada de la Machine de otra persona. El texto es solo para ti: no se incluye al delegar una tarea ni se puede enviar para que alguien lo revise. Si no hay notas, no aparecen esas líneas.

Usa la información que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio de la web de la empresa.

También hace una búsqueda breve en la web sobre el nombre de la persona y su empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia cuenta de ChatGPT o Claude, lo que consume una pequeña parte de tu plan. Si tienes una clave de API de OpenAI u otro modelo, pero no has configurado ningún proveedor, no se realiza ninguna búsqueda. Para desactivar solo la búsqueda con tu cuenta, cambia `meeting_prep_signin_search` por `false` en `config.json`.

En la búsqueda solo se envían el nombre público de la persona, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace, pero nadie lo verifica: ábrelo antes de fiarte de la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayáis intercambiado una palabra: a qué se dedica su empresa, qué significa para ti y, si se sabe, quiénes son. Si solo tienes el nombre de pila, solo conserva los resultados de la búsqueda cuando apuntan a una única persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se busca información ni se hacen búsquedas en la web.

Las reuniones periódicas solo tienen un resumen si ha habido novedades desde la última vez: un mensaje, notas o una promesa. El resumen indica lo nuevo, no lo que decía el anterior. Llega cuando ha terminado la reunión anterior y se genera para un máximo de dos reuniones periódicas al día.

Una reunión solo con tu equipo tiene un resumen únicamente si las notas anteriores de la misma serie (o del mismo título, si participaste en alguna) dejan algo pendiente para ti: un paso que te corresponde, una pregunta dirigida a ti, una decisión que aún tienes que tomar o una promesa que hiciste. Los pasos que solo deben hacer tus compañeros no generan un resumen. No consulta información sobre tus compañeros y, si puede, el resumen llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y rechazadas no generan ninguna. Si cambia la hora de una reunión, se conserva su tarea y se actualiza la hora. Una tarea descartada no vuelve a aparecer y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia la información del resumen, se vuelven a redactar una sola vez los resúmenes de las reuniones que aún no han ocurrido. Se conservan el título, las fuentes y el lugar que ocupan en la lista. Los resúmenes que hayas cambiado, pospuesto o cerrado no se modifican. Tampoco se modifica el de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**. Tócala una vez para abrir su chat.
