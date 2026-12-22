---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 77b3a5bd165b1311
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas que vuelven ese día,
- seguimientos del trabajo que has pasado a otra persona,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión aparece en dos calendarios, solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de esa persona. Nunca crean una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que ocupan. En Agenda, un viaje aparece al principio de cada uno de sus días. En Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan que habéis hecho juntos cuenta como una sola promesa, marcada con «Con» y el nombre de la otra persona. Si una promesa trata de una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Las tareas que parecen hechas, porque ya has respondido o porque la ejecución ha determinado que ya están hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Se remonta hasta una semana antes de que conectaras tu calendario y una línea en la parte superior indica desde qué día. Cuando se carga el [historial](history.md), se remonta aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos al día. En el móvil aparecen puntos; tócalos para ver la lista de ese día.

**Hoy**, ‹ y › en la parte superior te permiten cambiar de semana o de mes. La vista que elijas se guarda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en hora aparecen uno al lado del otro y se pueden leer. El resto aparecen como **+N**. Al pulsarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de su tarea, la promesa, el viaje o evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo, dónde y quién. Las personas que conoce tu Graph, y las organizaciones y los proyectos de la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, aparece el nombre que tiene esa persona en tu Graph o, si no lo hay, su dirección.

Si una reunión tiene una tarea, al hacer clic en la fila se abre la reunión y al hacer clic en su etiqueta (**Tarea**, **Preparación lista**) se abre la tarea. En el móvil, abre la reunión y toca la tarea debajo de **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la esquina superior derecha la abre allí. Solo abrirla no cambia nada.

Si se ha reservado una sala para una reunión, aparece debajo de dónde, nunca como persona ni en tu Graph.

El enlace de una reunión aparece como el servicio correspondiente, por ejemplo, Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen debajo de **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan si coinciden en fechas o si una empieza justo cuando termina la otra.

El viaje aparece como una sola franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados desde el buzón del trabajo son Trabajo; los demás son Personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si todavía no has hecho un viaje, tu Machine te indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no has reservado ningún transporte del aeropuerto al hotel. Esas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si no tienes ningún alojamiento reservado, el viaje no indica nada sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha creado una tarea, por ejemplo, para pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluye sus detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, porque es un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca del límite de uso. Cuando se carga el [historial](history.md), tu Machine lee en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está plegada y muestra su duración. **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). El contenido de una parte no pasa a la otra. Si puedes cambiar una reunión, puedes abrir las notas con **Notas**, debajo del formulario.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, marcadas como **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido tú. Si están las dos versiones, se muestran ambas.

También puedes recibir notas en el evento de calendario de la propia reunión, añadidas después de que empiece, o por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si contienen pasos siguientes claros. Si llegan las mismas notas por dos vías, se crea una sola tarea y se indica la reunión como origen: «Origen: notas de» la reunión.

También cuentan las promesas que se hacen por ti en una reunión, incluso en las notas que te reenvía un compañero. Primero se comprueban dos cosas: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar un precio o hacer un pago, y que alguien pida enviar cosas a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un breve resumen, decisiones y tareas con la persona responsable, en el idioma de la reunión, además de uno o dos apartados que dependen del tipo de reunión, como las objeciones en una llamada de ventas. Para identificar correctamente los nombres y los cargos, lee la transcripción (o, si no hay, las notas de la aplicación), quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya reconocido mal aparecen escritos como figuran en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a quienes no se hayan identificado cuando está claro quiénes son. El cargo o la organización de alguien, si se mencionan en la reunión, aparecen debajo de **Personas**, y tu Graph los aprende.

**Contrastado con la presentación** señala números, nombres o datos que se mencionaron en la reunión y que no coinciden con un archivo compartido. Comprueba los archivos que se enviaron por correo a los invitados durante las fechas cercanas a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión con tu modelo de bajo coste para tareas en segundo plano, dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no lo consigue, aparece **Reintentar**.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de equipo de hoy». La transcripción se añade a Transcripción y el resumen a Notas. Las reuniones que las tienen muestran **Notas** o **Transcripción** en el Calendario.

The Machine usa ambas para detectar las tareas de seguimiento de la reunión. Son de Trabajo o Personales, como la reunión, y solo se comparten con tu equipo si también se comparte la reunión.

La reunión se abre con estos detalles desde cualquier lugar: una cronología, una búsqueda de mensajes o el origen de una tarea. **Invitación original**, en el menú **⋮** de la esquina superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: pulsa **Atrás** en la esquina superior izquierda o el botón de volver del móvil para regresar a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** añade uno (en el móvil está en **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían a la búsqueda las palabras que escribes. Elige un lugar de la lista o conserva tu propio texto.

**Invitar** añade a personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Encima del botón se muestran las personas que recibirán una invitación, y el botón indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones al tocarlo, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir un lugar de recogida. Muestra exactamente qué cambiaría y solo se modifica al pulsar **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes un calendario conectado, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una sola tarea sobre la más reciente. Puede redactar una nota breve para cambiarla o proponerte rechazarla. No se envía nada hasta que des tu visto bueno.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si coincide con algo más mientras la tarea sigue abierta, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si más adelante se crea o cambia una reunión que genere otro conflicto.

Los eventos de todo el día, los que figuran como libre y los provisionales nunca cuentan, y cada conflicto se detecta una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de ausencia de Google. Lo mismo ocurre con un bloque tuyo que incluya otras reuniones, como un día en la oficina: solo pueden generar conflictos las reuniones que haya dentro. Un bloque sin nadie más ni reuniones, como un vuelo, sí genera un conflicto con un evento que incluya a otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué coincide: primero los dos primeros y después cuántos más hay. Una tarea en la que no hayas hecho nada se cierra automáticamente si el conflicto está en otra tarea o si resulta que no había ninguno.

## Preparación para tus reuniones

Antes de una reunión con personas de fuera de tu empresa, The Machine crea una tarea: **Prepararse para** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, y algún dato de su trayectoria si se conoce.
- **Organización:** qué hace su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Esos mensajes aparecen como fuentes de la tarea después de la reunión.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas, con la reunión o el mensaje de origen en cada línea.
- **Promesas pendientes:** lo que todavía os debéis mutuamente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** lo que hay que decidir o llevar, y lo que probablemente les interese.

La tarea llega la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está para que la leas: cuando la hayas leído, márcala como **Hecho**. Las promesas o preguntas que requieran alguna acción tienen su propia tarea.

Pregúntale sobre la reunión en su chat o añade lo que sabes. The Machine te responderá o incorporará la información a la preparación, por ejemplo, en **Decidir o llevar**, y la tendrá en cuenta. No se envía nada desde una preparación.

**Practica esta reunión** es una vista previa anticipada, desactivada hasta que `meeting_practice` la active en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando esté activada, si una preparación de Trabajo tiene historial y hay algo que decidir, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, comprueba el texto y toca **Responder**. Una simulación te hará hasta tres preguntas basadas en la preparación y tus respuestas. No sabe qué piensa nadie. Si hay una voz local disponible, puede leer las preguntas en voz alta después de que uses el micrófono.

Cuando [Hablar en directo](talk-live.md) esté configurado, elige **Practicar por voz** para ensayar en voz alta. La otra parte simulada habla primero y reacciona a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. No se guarda nada de lo que digas en el chat de la tarea.

Después de una respuesta, elige **Recibir comentarios** para recibir una oportunidad que no has aprovechado y una respuesta mejor, si la preparación ofrece suficiente información. La práctica usa la configuración de tu modelo y de la entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra para descartarla. Usa el chat habitual para guardar los cambios que quieras conservar.

Las reuniones anteriores cuentan si hay alguien de fuera en ambas, independientemente del nombre de la reunión y de la dirección que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de tu aplicación de reuniones o las que te hayan enviado por correo. Si no hay, consulta la transcripción o las notas del evento del calendario. Las más recientes tienen más peso y los temas que se hayan resuelto después no aparecen como pendientes.

También cuentan las notas y los mensajes de [Historial](history.md), así que la preparación puede tener en cuenta reuniones anteriores a tu inicio.

Una preparación de Trabajo no lee notas personales ni contenido de la Machine de otra persona. El texto es solo para ti: no se incluye al hacer un traspaso ni se puede enviar para que lo revisen. Si no hay notas, esos apartados no aparecen.

Usa la información que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio del sitio web de la empresa.

También hace una búsqueda breve en la web sobre el nombre de la otra persona y su empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia sesión de ChatGPT o Claude, que consume una pequeña parte de tu plan. Si tienes una clave de API de OpenAI u otro modelo y no has configurado ningún proveedor, no se hace ninguna búsqueda. Para desactivar solo la búsqueda con tu sesión, cambia `meeting_prep_signin_search` por `false` en `config.json`.

Solo se envían a la búsqueda el nombre público de la otra persona, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo es quien indica el enlace y no se verifica nada: ábrelo antes de fiarte de la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayas intercambiado una palabra: qué hace su empresa, qué significa para ti y, si se sabe, quiénes son. Si solo tienes un nombre, conserva los resultados de la búsqueda únicamente si apuntan a una sola persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se busca ni se consulta nada.

Las reuniones periódicas solo reciben una preparación cuando hay novedades desde la última: un mensaje, notas o una promesa. La preparación indica qué ha cambiado, no lo que decía la anterior. Llega una vez que ha terminado la reunión previa y, como máximo, para dos reuniones periódicas al día.

Las reuniones solo con tu equipo reciben una preparación si las notas anteriores de la misma serie, o del mismo título si incluyen a alguien que va a asistir, dejan algo pendiente para ti: un paso que te corresponde, una pregunta dirigida a ti, una decisión que aún debes tomar o una promesa que has hecho. Los pasos que solo deben hacer tus compañeros no generan ninguna preparación. No busca información sobre tus compañeros y la preparación llega la misma mañana de la reunión si es posible.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si una reunión cambia de hora, conserva su tarea en el nuevo horario. Una reunión cuya tarea hayas descartado no vuelve a aparecer, y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de una preparación, se vuelve a redactar una vez en su nuevo formato si la reunión todavía no ha ocurrido. Se mantienen el título, las fuentes y el lugar en la lista. Las preparaciones que hayas cambiado, pospuesto o cerrado no se modifican. Tampoco se modifica la de una reunión que empiece en los próximos minutos.

Los detalles de la reunión muestran su tarea debajo de **Tarea**, a un toque de su chat.
