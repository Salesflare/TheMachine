---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 18e2b2c51bcdccd9
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Una reunión que está en dos calendarios aparece una sola vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que abarcan. En Agenda, un viaje aparece primero en cada uno de sus días. En Semana y Mes, aparece como una sola franja a lo largo de esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada como «Con» y el nombre de la otra persona. Si una promesa trata de una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Una reunión con una tarea pendiente muestra **Preparación lista**, **Preparando** mientras The Machine trabaja en ella o **Tarea**. Una tarea que parece hecha, porque ya has respondido o porque su ejecución la encontró hecha, no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o selecciona **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras el calendario, y una línea en la parte superior indica desde qué día. Cuando se haya cargado su [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra todo el mes. En un ordenador aparecen hasta tres eventos al día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de eventos de ese día.

**Hoy**, ‹ y › en la parte superior sirven para cambiar de semana o de mes. La vista que elijas se recordará en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en el horario aparecen uno al lado del otro y se pueden leer. El resto aparece como **+N**; al seleccionarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo y dónde es, y quién participa. Las personas que conoce tu Graph, así como las organizaciones y los proyectos asociados a la reunión, enlazan a su página. Si la invitación no incluye el nombre de alguien, aparece el nombre que tu Graph tiene para esa persona o, si no lo tiene, su dirección.

En una reunión con una tarea, la fila abre la reunión y su etiqueta (**Tarea**, **Preparación lista**) abre la tarea. En el móvil, abre la reunión y toca la tarea debajo de **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha la abre allí. Consultarla no cambia nada.

Una sala reservada para una reunión aparece debajo del lugar, nunca como persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen debajo de **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, alojamiento vacacional, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan si sus fechas coinciden o si una empieza cuando termina la otra.

El viaje aparece como una sola franja a lo largo de sus días. Ábrelo para ver cada reserva por orden, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Un evento reservado desde tu buzón de trabajo es Trabajo; si no, es Personal. Las entradas para algo que tenga lugar durante un viaje se añaden al viaje.

Si aún falta para el viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ninguna reserva para ir del aeropuerto al hotel. Estas líneas aparecen atenuadas y con la etiqueta **Sin reserva**. Si un viaje no tiene ningún alojamiento, no indica nada sobre las noches.

- Cada línea indica de dónde procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si se trata de un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca de tu límite de uso. Cuando se haya cargado el [historial](history.md), tu Machine leerá en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está contraída y muestra cuánto dura; **Mostrar** la abre.

Si no se cargan, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para añadir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). El contenido de una parte se mantiene ahí. En una reunión que puedas cambiar, abre las notas desde **Notas**, debajo del formulario.

Si tienes conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con la etiqueta **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran las dos.

También pueden llegar notas en el evento de calendario de la propia reunión, añadirse después de que empiece o recibirse por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si los siguientes pasos están claros. Si llegan las mismas notas por dos vías, se crea una sola tarea cuya fuente es la reunión: «Fuente: notas de» la reunión.

También cuentan las promesas hechas en una reunión para ti, incluidas las que aparecen en notas que reenvía un compañero. Hay dos casos que requieren confirmación: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar el precio o hacer un pago, y que te pidan enviar cosas a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, con la etiqueta **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, decisiones y tareas pendientes con la persona responsable, en el idioma de la reunión, además de una o dos secciones que necesite ese tipo de reunión, como las objeciones en una llamada de ventas. Para acertar con los nombres y los cargos, lee la transcripción o, si no hay, las notas de la aplicación; también consulta quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya oído mal se escriben como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a quienes hablan sin identificarse cuando está claro quiénes son. Los cargos o las organizaciones que se mencionan en la reunión aparecen debajo de **Personas**, y tu Graph los aprende.

**Contrastado con la presentación** enumera cifras, nombres o datos que se mencionaron en la reunión y que contradice algún archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo en segundo plano de menor coste y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no pudo hacerlo, aparece **Reintentar**.

También puedes pedírselo a The Machine. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy del equipo». La transcripción se añade a Transcripción y el resumen, a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas para buscar tareas de seguimiento de la reunión. Son de Trabajo o Personal, igual que la reunión, y solo llegan a tu equipo si la reunión también es de equipo.

La reunión se abre con estos detalles estés donde estés: en una cronología, en una búsqueda de mensajes o como fuente de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: **Atrás**, arriba a la izquierda, o el botón Atrás del móvil, te devuelve a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** añade un evento (en el móvil está debajo de **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar** para borrarlo (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige un lugar o deja el texto que has escrito.

Si tienes una instalación propia de Machine, también puedes elegir tu propio servicio de búsqueda de direcciones de Photon o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Las personas que recibirán la invitación aparecen encima del botón, y el botón indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué va a cambiar, y solo lo hace cuando seleccionas **Añadir**, **Guardar** o **Eliminar**. En tu propio calendario de Google también puedes [invitar a personas](google-calendar.md#invite-people-from-a-to-do) desde una tarea.

¿Aún no tienes reuniones? Si no has conectado ningún calendario, **Conecta tu calendario** abre Conexiones: conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar un mensaje breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece otro conflicto mientras la tarea sigue pendiente, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si más adelante se crea o cambia una reunión.

Los eventos de todo el día, los que figuran como libres y los provisionales no cuentan, y cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni la ausencia de la oficina de Google. Lo mismo ocurre con un bloque tuyo que incluya otras reuniones, como un día de oficina: solo las reuniones que contiene pueden entrar en conflicto. En cambio, un bloque sin más participantes ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que tenga otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué coincide: primero los dos primeros y, después, cuántos más hay. Si no has hecho nada con una tarea y su conflicto se añade a otra tarea o resulta que no era un conflicto, se cierra automáticamente.

## Preparación para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Prepárate para** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información sobre su trayectoria si se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto está todo. Después de la reunión, esos mensajes serán las fuentes de la tarea.
- **Acordado anteriormente**, **Cambios desde entonces** y **Aún pendiente:** qué surgió en reuniones anteriores con esas mismas personas, con la reunión o el mensaje de origen en cada línea.
- **Promesas pendientes:** qué os debéis mutuamente, según las promesas de tu Machine.
- **Preguntas pendientes:** qué sigue sin respuesta.
- **Decidir o llevar:** qué hay que resolver o llevar, y qué es probable que les interese.

Si después llegan mensajes nuevos sobre la reunión, su contenido aparece al principio en **Cambios desde entonces** y el resto del resumen se mantiene.

Llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde y, si no, el día laborable anterior. Es para leerla: aparece como **Hecho** cuando la hayas leído. Si incluye una promesa o una pregunta que requiere que hagas algo, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes: The Machine te responde o incorpora tu nota al resumen, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde el resumen.

También cuentan las reuniones anteriores en las que participó alguna persona ajena a tu empresa, independientemente del título de la reunión o de la dirección que usara. The Machine lee las notas guardadas en tu Machine: las tuyas, las de tu aplicación de reuniones o las que te haya enviado por correo. Si no hay, lee la transcripción o las notas del evento del calendario. Da más peso a las más recientes y no muestra como pendiente un asunto que ya se resolvió después.

También cuentan las notas y los mensajes de [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Un resumen de trabajo no lee notas personales ni nada de la Machine de otra persona. Puede que lo leas en una pantalla compartida, así que también excluye los correos de tu buzón de trabajo que solo hayan generado tareas personales, como una pregunta sobre las fotos de una fiesta. El texto es solo para ti: no se incluye en ningún traspaso ni se puede enviar para revisión. Si no hay notas, esas líneas no aparecen.

Usa la información que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio del sitio web de la empresa.

También hace una búsqueda breve en la web sobre su nombre y su empresa. Usa tu propia sesión de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si has configurado un proveedor de búsqueda en OpenClaw, usa ese. Si no hay proveedor y usas una clave de API de OpenAI u otro modelo, no se busca nada. Para desactivar solo la búsqueda con la sesión iniciada, configura `meeting_prep_signin_search` como `false` en `config.json`.

En la búsqueda solo se usan su nombre público, el nombre de la empresa y el sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y nadie lo verifica: ábrelo antes de confiar en la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión a la que has aceptado asistir puede tener un resumen antes de que hayas hablado con la otra persona: a qué se dedica su empresa, qué implica para ti y, si se sabe, quién es. Si solo tienes un nombre de pila, solo conserva lo que encuentre la búsqueda cuando apunte a una única persona. Si la opción **Buscar contactos de trabajo** está desactivada en Ajustes, Seguridad, no se busca ni se consulta nada.

Una reunión periódica solo genera un resumen si ha habido novedades desde la última vez: un mensaje, notas o una promesa. Indica lo nuevo, no lo que decía el resumen anterior. Llega cuando haya terminado la reunión anterior, como máximo para dos reuniones periódicas al día.

Una reunión solo con tu equipo tiene un resumen únicamente si las notas anteriores de la misma serie, o del mismo título con algún participante en común, dejan algo pendiente para ti: una tarea tuya, una pregunta dirigida a ti, una decisión que aún tengas que tomar o una promesa que hayas hecho. Las tareas que solo deben hacer tus compañeros no generan un resumen. No consulta información sobre tus compañeros y, si puede, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que has rechazado no generan tareas. Si se cambia la hora de una reunión, se conserva su tarea y se actualiza la hora. Si descartas una tarea, no vuelve a aparecer, y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido del resumen, los resúmenes abiertos de reuniones futuras se vuelven a redactar una sola vez con la información nueva. Mantienen el título, las fuentes y el lugar en tu lista. Los que hayas cambiado, pospuesto o cerrado no se modifican. Tampoco se modifica el de una reunión que empieza dentro de unos minutos.

Los detalles de la reunión muestran su tarea debajo de **Tarea**. Tócala para abrir su chat.
