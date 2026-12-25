---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 6d364ba0821a501c
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión está en dos calendarios, solo aparece una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona; nunca crean una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día, cada uno de los días que ocupan. En Agenda, un viaje aparece el primero de cada uno de sus días. En Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada «Con» y el nombre de la otra persona. Si tienes una promesa relacionada con una reunión de ese día y con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Una tarea que parece estar hecha, porque ya has respondido o porque su ejecución la ha dado por hecha, no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras el calendario y muestra arriba una línea que indica desde qué día. Cuando se carga tu [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador aparecen hasta tres elementos por día; en el móvil aparecen puntos y, al tocarlos, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, sirven para recorrer las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en el horario aparecen uno al lado del otro y se pueden leer. El resto se muestra como **+N**. Al seleccionarlo, se abre ese día en la agenda.

## Abrir algo

Selecciona una fila para abrir el chat de la tarea, la promesa, el viaje o evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque pertenece a otra persona o tiene invitados, verás sus detalles: cuándo, dónde y quién. Las personas que conoce tu Graph, así como las organizaciones y los proyectos relacionados con la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, aparece el nombre que tiene esa persona en tu Graph o, si no lo hay, su dirección.

Si una reunión tiene una tarea, la fila abre la reunión y su etiqueta (**Tarea**, **Preparación lista**) abre la tarea. En el móvil, abre la reunión y toca la tarea que aparece en **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha la abre en esa aplicación. Consultarla no cambia nada.

Si una reunión tiene reservada una sala, aparece debajo de dónde, nunca como persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**, cada uno enlazado a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan cuando coinciden en fechas o cuando una empieza justo al terminar la otra.

El viaje aparece como una franja que abarca sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, partido, festival o conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo evento. Un evento reservado en tu buzón de trabajo es de trabajo; de lo contrario, es personal. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún falta para el viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches**, o que no hay ninguna reserva para ir del aeropuerto al hotel. Estas líneas aparecen atenuadas y con la etiqueta **Sin reserva**. Si un viaje no incluye ningún alojamiento, no se indica nada sobre las noches.

- Cada línea indica de dónde viene la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha creado una tarea, por ejemplo, para pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o evento.
- Las reservas de otras personas, como el vuelo de un compañero de trabajo que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen sus detalles en un formato que tu Machine puede leer sin IA. Si alguna no lo hace, como un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de pocos en pocos, y espera si estás cerca del límite de uso. Cuando se carga el [historial](history.md), tu Machine lee en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio aparece plegada, con su duración; **Mostrar** la abre.

Si no se cargan, la aplicación vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada una tiene sus propias opciones: **Añadir notas** o **Añadir transcripción**, **Subir archivo** para añadir un archivo de texto o Markdown, **Editar** y **Quitar** (tócalo dos veces). El contenido de una no se añade a la otra. En una reunión que puedes cambiar, la opción **Notas**, debajo del formulario, las abre.

Si tienes conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con las etiquetas **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran las dos.

También puedes recibir notas en el evento de calendario de la propia reunión, añadidas después de que empiece, o por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine crea tareas a partir de ellas solo si indican claramente los siguientes pasos. Si llegan las mismas notas por dos vías, se crea una sola tarea y la reunión figura como origen: «Origen: notas de» la reunión.

Las promesas que se hacen por ti en una reunión también cuentan, incluso en las notas que te reenvía un compañero. Hay dos cosas que se revisan primero: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar un precio o hacer un pago; y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas, marcadas **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, decisiones y tareas con la persona responsable, en el idioma de la reunión, además de una o dos secciones que dependen del tipo de reunión, como objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no la hay, las notas de la aplicación, quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya interpretado mal aparecen tal como están en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a los hablantes sin identificar cuando está claro quiénes son. El cargo o la organización de alguien, si se mencionan en la reunión, aparecen en **Personas** y se añaden a tu Graph.

**Contrastado con la presentación** muestra números, nombres o datos mencionados en la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de segundo plano más económico y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no lo consigue, aparece **Reintentar**.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de equipo de hoy». Una transcripción se añade a Transcripción y un resumen, a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas para preparar los seguimientos de la reunión. Son de trabajo o personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla aparte: toca **Atrás** en la parte superior izquierda o usa el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** añade uno (en el móvil está en **+**, en la barra superior): elige el calendario, un título y la hora. Selecciona un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar** (tócalo dos veces).

**Dónde** sugiere lugares mientras escribes: primero, los que has usado antes y tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige una sugerencia o conserva el texto que has escrito.

Si tienes una Machine autoalojada, también puedes elegir tu propio servicio de búsqueda de direcciones Photon o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Los invitados aparecen encima del botón, que indica cuántos son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué va a cambiar. Solo se aplica si eliges **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no tienes un calendario conectado, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con el otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si hay otro conflicto mientras la tarea está pendiente, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si después se crea o se cambia una reunión.

Los eventos de todo el día, los que indican que estás libre y los provisionales nunca cuentan. Cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Lo mismo ocurre con un bloqueo creado por ti que incluya otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que contiene. En cambio, un bloqueo sin otras personas ni reuniones, como un vuelo, sí entra en conflicto con un evento que tenga otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué coincide: primero los dos primeros y luego cuántos más hay. Una tarea sobre la que no hayas hecho nada se cierra automáticamente si su conflicto también está en otra tarea o si resulta que no había conflicto.

## Prepárate para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Prepárate para** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, e información sobre sus antecedentes, si se conoce.
- **Organización:** a qué se dedica su empresa, a quién presta servicios y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas. Cada línea incluye la reunión o el mensaje de donde procede.
- **Promesas pendientes:** lo que aún os debéis mutuamente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decisiones o cosas que llevar:** qué hay que decidir o llevar, y qué les puede interesar.

Aparece por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está pensada para consultarla: márcala como **Hecho** cuando la hayas leído. Si incluye una promesa o pregunta que requiere una acción, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes: The Machine te responderá o incorporará tu nota al resumen, por ejemplo, en **Decisiones o cosas que llevar**, y aprenderá de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una vista previa inicial, desactivada hasta que `meeting_practice` la active en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando está activada, si un resumen de trabajo incluye antecedentes y algo que decidir, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, comprueba el texto y toca **Responder**. Una simulación te hará hasta tres preguntas basadas en el resumen y tus respuestas. No sabe lo que piensa nadie. Si tienes disponible una voz local, puede leer las preguntas en voz alta después de que uses el micrófono.

Si has configurado [Hablar en directo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. La otra parte de la simulación habla primero y reacciona a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. Lo que digas no se guarda en el chat de la tarea.

Después de responder, elige **Recibir comentarios** para obtener una oportunidad que no aprovechaste y una respuesta mejor, siempre que el resumen permita hacerlo. La práctica usa la configuración de tu modelo y de la entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat habitual para los cambios que quieras conservar.

Las reuniones anteriores cuentan si hay alguien de fuera en ambas, sin importar cómo se llamaran ni qué dirección usara esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te enviaron por correo; si no hay, lee la transcripción o las notas del evento de calendario. Las más recientes cuentan más y no muestra como pendiente un asunto que se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones de antes de que empezaras a usar The Machine.

Un resumen de trabajo no lee notas personales ni información de la Machine de otra persona. El texto es solo para ti: no se incluye en un traspaso ni se puede enviar para que otra persona lo revise. Si no hay notas, esas líneas no aparecen.

Usa la información que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página principal de la web de la empresa.

También hace una búsqueda web breve sobre el nombre de la persona y su empresa. Usa tu inicio de sesión de ChatGPT o Claude, lo que consume una pequeña parte del uso de ese plan. Si has configurado un proveedor de búsqueda en OpenClaw, usa ese. Si usas una clave de API de OpenAI u otro modelo y no tienes un proveedor configurado, no se realiza ninguna búsqueda. Para desactivar solo la búsqueda con inicio de sesión, establece `meeting_prep_signin_search` en `false` en `config.json`.

En la búsqueda solo se envían el nombre público, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace y no se comprueba nada: ábrelo antes de fiarte de lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión a la que hayas aceptado asistir puede tener un resumen antes de que hayáis intercambiado una palabra: a qué se dedica la empresa, qué significa para ti y, si se sabe, quién es esa persona. Si solo hay un nombre de pila, solo conserva los resultados de la búsqueda cuando apuntan a una única persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se consulta ni se busca nada.

Las reuniones recurrentes solo reciben un resumen si hay novedades desde la última vez: un mensaje, notas o una promesa. El resumen cuenta lo nuevo, no repite el anterior. Aparece cuando termina la reunión anterior, como máximo para dos reuniones recurrentes al día.

Las reuniones solo con tu equipo reciben un resumen si las notas anteriores de la misma serie, o con el mismo título y alguno de los mismos asistentes, dejan algo pendiente para ti: una tarea tuya, una pregunta para ti, una decisión que aún debes tomar o una promesa que hiciste. Las tareas que solo deben hacer tus compañeros no generan un resumen. No busca información sobre tus compañeros y, si es posible, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan ninguna. Si se cambia la hora de una reunión, su tarea se mantiene y se actualiza. Una tarea descartada no vuelve a aparecer y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de un resumen, los resúmenes de las reuniones que aún no han empezado se redactan de nuevo una sola vez y con la información actualizada. Conservan el título, las fuentes y el lugar que ocupan en la lista. Los que hayas cambiado, pospuesto o cerrado no se modifican. Tampoco se modifican los de reuniones que empiezan en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**. Puedes abrirla con un solo toque desde el chat de la reunión.
