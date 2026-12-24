---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: f5880a11037237d0
---
## Qué muestra

Tus días desde hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Una reunión que aparece en dos calendarios solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados, con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada día que abarcan. En Agenda, un viaje aparece primero en cada uno de sus días. En Semana y Mes aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre dos personas es una sola promesa, marcada como «Con» y el nombre de la otra persona. Si una promesa trata de una reunión de ese día con la misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra con la etiqueta **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Una tarea que parece hecha, porque ya has respondido o porque al ejecutarse se ha marcado como hecha, no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Llega hasta una semana antes de que conectaras el calendario y muestra arriba una línea que indica desde qué día. Cuando se haya incorporado el [historial](history.md), llegará hasta aproximadamente un año atrás.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos al día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten avanzar o retroceder por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se pueden leer. El resto se muestran como **+N**; al pulsarlo, se abre ese día en Agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo, dónde y quiénes asisten. Las personas que conoce tu Graph, así como las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tu Graph tiene para esa persona o, si no lo tiene, su dirección.

En una reunión con una tarea, al hacer clic en la fila se abre la reunión y al pulsar su etiqueta (**Tarea**, **Preparación lista**) se abre la tarea. En el móvil, abre la reunión y toca su tarea en **Tarea**.

**Abrir en Google Calendar** o **Abrir en Outlook**, en el menú **⋮** de la esquina superior derecha, abre la reunión allí. Consultarla no cambia nada.

La sala reservada para una reunión aparece debajo del lugar, nunca como persona ni en tu Graph.

El enlace a una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan si sus fechas se solapan o si una empieza cuando termina la otra.

El viaje aparece como una sola franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados desde tu buzón de trabajo son de trabajo; los demás son personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún no ha llegado la fecha del viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay nada reservado para ir del aeropuerto al hotel. Esos mensajes aparecen atenuados y con la etiqueta **Sin reserva**. Si un viaje no tiene ningún alojamiento, no se indica nada sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza la línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si alguna no lo hace, por ejemplo, un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca del límite de uso. Cuando se incorpore el [historial](history.md), tu Machine leerá en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen, con las decisiones y las tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio aparece contraída y muestra cuánto dura; **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). El contenido de una parte no se mezcla con la otra. En las reuniones que puedes cambiar, la opción **Notas**, debajo del formulario, las abre.

Si tienes [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md) conectado, sus notas aparecen en Notas y su transcripción en Transcripción, con la etiqueta **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que hayas añadido: si están las dos, se muestran las dos.

También puedes añadir notas al evento de calendario de la propia reunión después de que empiece, o recibirlas por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si contienen pasos siguientes claros. Si las mismas notas llegan por dos vías, se crea una sola tarea, con la reunión como origen: «Origen: notas de» la reunión.

Las promesas que hacen por ti en una reunión también cuentan, incluidas las que aparecen en notas que te reenvía un compañero. Hay dos casos que se comprueban primero: que alguien con quien nunca has tratado diga que aceptaste trabajo gratis, un precio más bajo o un pago, y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, con la etiqueta **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas pendientes con la persona responsable, en el idioma de la reunión, además de una o dos secciones que sean útiles para ese tipo de reunión, como las objeciones en una llamada de ventas. Para acertar con los nombres y los cargos, lee la transcripción o, si no la hay, las notas de la aplicación; consulta quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya transcrito mal se escriben tal como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a quienes no se hayan identificado cuando está claro quiénes son. El cargo o la organización de alguien, si se mencionan en la reunión, aparecen en **Personas** y se incorporan a tu Graph.

**Contrastado con la presentación** muestra los números, nombres o datos mencionados en la reunión que contradice algún archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de segundo plano más económico y dentro de tus límites de uso. Mientras se redactan, aparece **Escribiendo notas…** en la reunión. Si no ha podido hacerlo, verás **Reintentar**.

También puedes pedirle a The Machine que las añada. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de equipo de hoy». La transcripción se añade a Transcripción y el resumen a Notas. Si una reunión tiene notas o transcripción, verás **Notas** o **Transcripción** en Calendario.

The Machine lee ambas para encontrar los pasos siguientes de la reunión. Se clasifican como de trabajo o personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

Puedes abrir los detalles de una reunión desde cualquier lugar donde aparezca: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la esquina superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla aparte: **Atrás**, arriba a la izquierda, o el botón Atrás del móvil, te lleva adonde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y otros calendarios son de solo lectura. **Nuevo evento** añade uno (en el móvil, está bajo **+** en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento sin invitados de ese calendario para cambiarlo o **Eliminar** para borrarlo (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Para buscarlos, solo se envían las palabras que escribes. Elige una sugerencia o conserva tu propio texto.

Con una Machine autoalojada, también puedes elegir tu propio servicio de búsqueda de direcciones Photon o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Las personas que recibirán una invitación aparecen encima del botón, que indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir un punto de recogida. Muestra exactamente qué cambiará y solo se aplica si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes ningún calendario conectado, **Conecta tu calendario** abre Conexiones, donde puedes conectar [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece un nuevo conflicto mientras la tarea sigue pendiente, se añade a ella. Cuando se marca como hecha o se descarta, solo vuelve a aparecer si después se crea o modifica una reunión.

Los eventos de todo el día, los que indican disponibilidad y los provisionales nunca cuentan. Cada conflicto solo se muestra una vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de ausencia de Google. Lo mismo ocurre con un bloque propio que incluya otras reuniones, como un día de oficina: solo las reuniones que contiene pueden entrar en conflicto. Un bloque sin otras personas ni reuniones, como un vuelo, sí entra en conflicto con un evento que tenga a otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué entra en conflicto: los dos primeros eventos y cuántos más hay. Si no haces nada con una tarea, se cierra automáticamente cuando el conflicto corresponde a otra tarea o resulta que no existía.

## Preparación para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Prepararse para** la reunión. Incluye un resumen breve:

- **Quién:** quiénes son, según tu Graph, con algún dato de su trayectoria si se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto está. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas. Cada línea incluye la reunión o el mensaje de donde procede.
- **Promesas pendientes:** lo que tú o esas personas aún tenéis pendiente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que todavía no tiene respuesta.
- **Decidir o preparar:** lo que hay que resolver o llevar, y lo que probablemente les interese.

Llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está lista para leer: marca **Hecho** cuando la hayas leído. Si incluye una promesa o una pregunta que requiere hacer algo, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine responde o incorpora tu nota al resumen, por ejemplo, en **Decidir o preparar**, y aprende de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una versión preliminar anticipada, desactivada hasta que `meeting_practice` la active en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando esté activada, si un resumen de trabajo incluye información previa y algo que resolver, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, revisa el texto y toca **Responder**. Una simulación te hace hasta tres preguntas basadas en el resumen y tus respuestas. No sabe lo que piensa nadie. Si tienes una voz local disponible, puede leer las preguntas en voz alta después de que uses el micrófono.

Cuando hayas configurado [Hablar en vivo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. El interlocutor simulado habla primero y reacciona a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. Nada de lo que digas se guarda en el chat de la tarea.

Después de una respuesta, elige **Recibir comentarios** para ver una oportunidad que hayas pasado por alto y una respuesta mejor, si el resumen ofrece suficiente contexto. La práctica usa la configuración de tu modelo y de la entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat habitual para los cambios que quieras conservar.

Las reuniones anteriores cuentan si en ambas participa alguien ajeno a tu empresa, sin importar cómo se llamaran ni qué dirección usara esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no hay, lee la transcripción o las notas del evento del calendario. Da más peso a las más recientes y no muestra como pendiente algo que se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones de antes de que empezaras a usarla.

Un resumen de trabajo no lee notas personales ni contenido de la Machine de otra persona. Su texto solo lo ves tú: no se incluye al delegar una tarea ni se puede enviar para revisión. Si no hay notas, esas secciones no aparecen.

Usa la información que ya está en tu Machine. Si es tu primera reunión con alguien de una empresa, también consulta la página de inicio de la web de la empresa.

Además, hace una búsqueda breve en la web sobre el nombre de la persona y su empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia cuenta de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si usas una clave de API de OpenAI u otro modelo y no hay ningún proveedor configurado, no se realiza ninguna búsqueda. Para desactivar solo las búsquedas con la cuenta, configura `meeting_prep_signin_search` como `false` en `config.json`.

Para buscar, solo se envían el nombre público de la persona, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace y no se comprueba la información: ábrelo antes de fiarte de lo que dice. En el chat de la tarea aparece **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayáis intercambiado una palabra: a qué se dedica su empresa, qué significa para ti y, si se sabe, quién es esa persona. Si solo tienes su nombre de pila, solo conserva los resultados de la búsqueda cuando apuntan a una única persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se busca ni se consulta nada.

Una reunión que se repite solo genera un resumen si hay novedades desde la última vez: un mensaje, notas o una promesa. Indica qué ha cambiado, no lo que decía el resumen anterior. Se genera cuando termina la reunión anterior, para un máximo de dos reuniones recurrentes al día.

Las reuniones solo con tu equipo tienen un resumen únicamente si las notas anteriores de la misma serie, o del mismo título con algún participante en común, dejan algo pendiente para ti: un paso que te corresponde, una pregunta para ti, una decisión que aún debes tomar o una promesa que hiciste. Si solo hay pasos pendientes de compañeros, no se genera ninguno. No busca información sobre tus compañeros y, si es posible, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan ninguna. Si se cambia la hora de una reunión, se conserva su tarea y se actualiza la hora. Si descartas una tarea, no vuelve a aparecer; la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización modifica el contenido de un resumen, se vuelve a redactar una sola vez y con el nuevo contenido si la reunión aún no ha ocurrido. Se conservan el título, las fuentes y el lugar en la lista. Los resúmenes que hayas modificado, pospuesto o cerrado no cambian. Tampoco se modifica el de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**, a un toque de su chat.
