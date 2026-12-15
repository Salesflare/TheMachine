---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a3896a015dc23327
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de los correos de reservas y entradas.

Si una reunión aparece en dos calendarios, solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días. En Semana y Mes, se muestra como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas cuenta como una sola promesa, marcada como «Con» y el nombre de la otra persona. Si una promesa trata sobre una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. En una reunión con una tarea pendiente, se muestra su estado: **Preparación lista**, **Preparando** o **Tarea**. Las tareas que parecen estar hechas, porque ya has respondido o porque al ejecutarse se han marcado como hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes, o hacia arriba (o toca **Mostrar días anteriores**) para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario, e indica arriba desde qué día. Cuando se haya cargado tu [historial](history.md), podrás retroceder aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos por día. En el móvil aparecen puntos; tócalos para ver la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten avanzar o retroceder por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se pueden leer. El resto se muestra como **+N**. Tócalo para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes modificar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, verás sus detalles: cuándo, dónde y quién participa. Las personas que conoce tu Graph, así como las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tiene esa persona en tu Graph; si no, su dirección.

**Abrir en Google Calendar** (o **Abrir en Outlook**), en el menú **⋮** de la parte superior derecha, abre el evento en ese servicio. Consultarlo no cambia nada.

Si se ha reservado una sala para la reunión, aparece en el campo del lugar, nunca como una persona ni en tu Graph.

El enlace de la reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, alojamiento vacacional, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan si sus fechas coinciden o si una empieza cuando termina la otra.

El viaje aparece como una sola franja que abarca sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados desde tu buzón de trabajo son de trabajo; los demás son personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si todavía falta para el viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay nada reservado para ir del aeropuerto al hotel. Esas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si el viaje no incluye ninguna estancia, no se indica nada sobre las noches.

- Cada línea indica quién envió la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza su línea. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los datos en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, porque es un correo reenviado o de un sitio de reservas pequeño, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca del límite de uso. Una vez cargado el [historial](history.md), tu Machine también lee en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** es lo que se dijo, palabra por palabra. Al principio aparece plegada y muestra su duración. Toca **Mostrar** para abrirla.

Si no se cargan, se vuelven a intentar cargar automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda ahí. En las reuniones que puedes modificar, **Notas**, debajo del formulario, las abre.

Si tienes conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción, en Transcripción. Se indican como **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran ambas.

También se pueden añadir notas en el propio evento de calendario de la reunión, una vez empezada, o recibirlas por correo de Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si incluyen pasos siguientes claros. Si las mismas notas llegan por dos vías, se crea una sola tarea y la reunión aparece como origen: «Origen: notas de» la reunión.

Las promesas que haces en una reunión cuentan, también si están en notas que te reenvía un compañero. Primero se comprueban dos tipos de situaciones: que alguien con quien nunca has tratado diga que aceptaste trabajo gratis, un precio más bajo o un pago, y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente y las marca como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas pendientes con la persona responsable, en el idioma de la reunión, además de una o dos secciones que dependen del tipo de reunión, como las objeciones en una llamada de ventas. Para identificar correctamente los nombres y los cargos, lee la transcripción o, si no hay, las notas de la aplicación, quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya transcrito mal se escriben como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a las personas sin identificar cuando está claro quiénes son. Los cargos o las organizaciones que alguien menciona durante la reunión aparecen en **Personas**, y tu Graph los aprende.

**Contrastado con la presentación** enumera cifras, nombres o datos mencionados en la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión con tu modelo de fondo más económico, dentro de tus límites de uso. Mientras redacta las notas, la reunión muestra **Escribiendo notas…**. Si no lo consigue, puedes tocar **Reintentar**.

También puedes pedírselo a The Machine. Pídeselo en una tarea, por ejemplo: «Añade esta transcripción a la reunión de hoy sobre el tablero». La transcripción se añade a Transcripción y el resumen, a Notas. Si una reunión incluye estos elementos, muestra **Notas** o **Transcripción** en Calendario.

The Machine lee ambos para identificar los seguimientos de la reunión. Son de trabajo o personales, según la reunión, y solo se comparten con tu equipo si la reunión también se comparte con él.

La reunión muestra estos detalles desde cualquier lugar donde la encuentres: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal y como llegó. En el móvil se abre en una pantalla propia: toca **Atrás** en la esquina superior izquierda o el botón de volver del móvil para regresar a donde estabas.

## Añadir o modificar un evento

Puedes modificar desde aquí tu propio calendario de Google. Outlook y otros calendarios solo se muestran. **Nuevo evento** añade uno (en el móvil está en **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario sin invitados para modificarlo o para **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero, los que has usado antes y los de tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían para la búsqueda las palabras que escribas. Elige una sugerencia o conserva tu propio texto.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Encima del botón se muestra quién recibirá la invitación, y el botón indica cuántas personas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede ofrecerte un cambio, como añadir una recogida. Te muestra exactamente qué va a cambiar; el cambio solo se hace si tocas **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes ningún calendario conectado, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Cuando una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo u ofrecerte rechazarlo. No se envía nada hasta que des tu visto bueno.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si hay un nuevo conflicto mientras la tarea sigue pendiente, se añade a ella. Cuando se marca como hecha o se descarta, solo vuelve a aparecer si más adelante se crea o modifica una reunión.

Los eventos de todo el día, los que indican que estás disponible y los provisionales no cuentan, y cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Lo mismo ocurre con un bloque que hayas creado tú para agrupar otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que contiene. Un bloque sin otras personas ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que incluya a otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué coincide: los dos primeros eventos y cuántos más hay. Si no haces nada con una tarea, se cierra automáticamente cuando el conflicto corresponde a otra tarea o resulta que no había ningún conflicto.

## Reuniones preparadas

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar** la reunión. Es un informe breve:

- **Quién:** quiénes son, según tu Graph, y datos sobre sus antecedentes cuando se conocen.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, cuando sea relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** qué surgió en reuniones anteriores con las mismas personas. Cada línea indica la reunión o el mensaje del que procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis, según las promesas de tu Machine.
- **Preguntas abiertas:** lo que aún no tiene respuesta.
- **Decisiones o cosas que llevar:** qué hay que decidir o llevar, y qué es probable que les interese.

El informe llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Es para leerlo: toca **Hecho** cuando lo hayas leído. Si incluye una promesa o pregunta que requiere una acción, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes: The Machine te responde o incorpora tu nota al informe, por ejemplo, en **Decisiones o cosas que llevar**, y aprende de ella. No se envía nada desde el informe.

También se tienen en cuenta las reuniones anteriores en las que haya participado alguien ajeno a la empresa, independientemente del nombre de la reunión y de la dirección de correo que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no hay, lee la transcripción o las notas del evento del calendario. Las más recientes tienen más peso, y no muestra como pendiente un asunto que ya se resolvió más adelante.

También cuentan las notas y los mensajes de [Historial](history.md), así que el informe puede incluir reuniones anteriores a tu incorporación.

Un informe de trabajo no lee notas personales ni nada de la Machine de otra persona. El texto solo se comparte contigo: no se incluye al delegar una tarea ni se puede enviar para revisión. Si no hay notas, esas líneas no aparecen.

Usa la información que ya hay en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio del sitio web de la empresa.

También hace una breve búsqueda en la web por el nombre de la persona y el de la empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no lo has configurado, tu propia cuenta de ChatGPT o Claude, lo que consume un poco del plan correspondiente. Si no hay proveedor y tienes una clave de la API de OpenAI o usas otro modelo, no se busca nada. Para desactivar solo la búsqueda con tu cuenta, cambia `meeting_prep_signin_search` por `false` en `config.json`.

En la búsqueda solo se incluyen el nombre público de la persona, el nombre de la empresa y el sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace y no se comprueba la información: ábrelo antes de confiar en lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un informe antes de que hayáis intercambiado una palabra: a qué se dedica la empresa, qué significa para ti y, si se sabe, quién es la persona. Si solo se conoce su nombre de pila, solo conserva lo que encuentra en la búsqueda si apunta a una única persona. Si **Buscar contactos de trabajo** está desactivado (Ajustes, Seguridad), no se consulta ni se busca nada.

Las reuniones recurrentes solo generan un informe cuando hay novedades desde la última vez: un mensaje, notas o una promesa. El informe indica qué hay de nuevo, no lo que decía el anterior. Llega después de que termine la reunión anterior, como máximo para dos reuniones recurrentes al día.

Una reunión solo con tu equipo tiene un informe únicamente si las notas anteriores de la misma serie, o del mismo título y con alguien en común, dejan algún asunto pendiente para ti: una tarea tuya, una pregunta dirigida a ti, una decisión que aún tienes que tomar o una promesa que hiciste. Las tareas que solo deben hacer tus compañeros no generan un informe. No busca información sobre tus compañeros y, si es posible, llega la mañana de la propia reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que has rechazado no generan tareas. Si se cambia la hora de una reunión, se conserva su tarea y se actualiza la hora. Una tarea descartada no vuelve a aparecer, y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido del informe, los informes de las reuniones pendientes se vuelven a redactar una vez con la nueva información. Conservan el título, las fuentes y el lugar que ocupan en la lista. Los informes que hayas modificado, pospuesto o cerrado no cambian. Tampoco se actualiza el de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**, a un toque de su chat.
