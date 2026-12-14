---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 20ceba23bd9a451f
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos de tareas que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión está en dos calendarios, solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona; nunca generan una tarea. Los eventos que duran todo el día o varios días aparecen como eventos de todo el día en cada día que ocupan. En Agenda, cada día el viaje aparece en primer lugar. En Semana y Mes, aparece como una franja que abarca todos los días del viaje, como «Viaje a Lisboa».

Un plan acordado entre varias personas cuenta como una promesa, marcada como «Con» y el nombre de la otra persona. Si una promesa trata de una reunión que tienes ese día con la misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra su estado: **Preparación lista**, **Preparando** o **Tarea**. Una tarea que parece estar hecha (porque ya has respondido o porque la ejecución ha comprobado que está hecha) no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras el calendario y muestra arriba una línea que indica desde qué día. Cuando se haya cargado el [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten moverte por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se mantienen legibles. El resto se muestra como **+N**. Al pulsarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, verás sus detalles: cuándo es, dónde y quiénes participan. Las personas que conoce tu Graph, así como las organizaciones y los proyectos relacionados con la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tu Graph tiene para esa persona o, si no lo conoce, su dirección.

La opción **Abrir en Google Calendar** (o **Abrir en Outlook**) del menú **⋮**, arriba a la derecha, abre la reunión en ese servicio. Consultarla no cambia nada.

Si la reunión tiene reservada una sala, esta aparece debajo de la ubicación, nunca como una persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, la estancia y el viaje de vuelta. Las reservas se agrupan cuando sus fechas coinciden o cuando una empieza donde termina la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver las reservas en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con la ubicación, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo evento. Un evento reservado desde tu buzón de trabajo se marca como Trabajo; en caso contrario, como Personal. Las entradas para algo que tiene lugar durante un viaje se añaden al viaje.

Si un viaje aún no ha empezado, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ningún transporte reservado del aeropuerto al hotel. Esos avisos aparecen atenuados y con la etiqueta **Sin reserva**. Si el viaje no incluye ninguna estancia, no se muestra ningún aviso sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre el correo correspondiente.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no se añaden a tus viajes.

La mayoría de las confirmaciones incluyen los datos en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si se trata de un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca del límite de uso. Cuando se carga el [historial](history.md), tu Machine también lee en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio aparece plegada y se indica cuánto dura. Pulsa **Mostrar** para abrirla.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, pulsa **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para cargar un archivo Markdown o de texto, **Editar** y **Quitar** (pulsa dos veces). El contenido de una parte se mantiene en ella. Si puedes cambiar una reunión, la opción **Notas** debajo de su formulario las abre.

Si conectas [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con las etiquetas **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran las dos.

También pueden añadirse notas al evento de calendario de la propia reunión, después de que empiece, o enviarse por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de las notas si hay próximos pasos claros. Si las mismas notas llegan por dos vías, se crea una sola tarea, con la reunión como origen: «Origen: notas de» la reunión.

Las promesas que otras personas hacen por ti en una reunión cuentan, también si aparecen en notas que te reenvía un compañero. Hay dos casos que primero se revisan: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, ofrecer un descuento o hacer un pago; y que se pida enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y a las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas pendientes con la persona responsable, en el idioma de la reunión. También pueden incluir una o dos secciones propias de ese tipo de reunión, como las objeciones en una llamada de ventas. Para identificar correctamente los nombres y los cargos, lee la transcripción o, si no hay, las notas de la aplicación; quiénes estaban invitados según tu Graph; reuniones anteriores con esas personas; y las promesas pendientes.

Los nombres que la transcripción haya entendido mal se escriben tal como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a una persona sin identificar cuando está claro quién es. El cargo o la organización de alguien, si se menciona en la reunión, aparece en **Personas** y tu Graph lo aprende.

**Contrastado con la presentación** enumera los números, nombres o datos mencionados en la reunión que contradicen lo que dice un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Documentos](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo económico de segundo plano y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no ha podido hacerlo, aparece la opción **Reintentar**.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «Añade esta transcripción a la reunión de hoy del tablero». La transcripción se añade a Transcripción y el resumen, a Notas. En el Calendario, las reuniones con notas o transcripciones de The Machine muestran **Notas** o **Transcripción**.

The Machine usa ambas partes para detectar los seguimientos de la reunión. Se marcan como Trabajo o Personal, igual que la reunión, y solo se envían a tu equipo si la reunión también es de trabajo.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: una cronología, una búsqueda de mensajes o el origen de una tarea. La opción **Invitación original** del menú **⋮**, arriba a la derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: pulsa **Atrás** arriba a la izquierda o el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** añade uno (en el móvil está dentro de **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar** (pulsa dos veces).

**Dónde** te sugiere lugares mientras escribes: primero los que has usado antes y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscar. Elige una opción o conserva el texto que has escrito.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Encima del botón se muestran las personas que recibirán una invitación y el botón indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando pulsas el botón, no antes. Si no añades invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué cambiaría. El cambio solo se hace si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no tienes un calendario conectado, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo u ofrecerte la opción de rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si hay otro conflicto mientras sigue pendiente, se añade a la misma tarea. Cuando se completa o se descarta, solo vuelve a aparecer si después se crea o se cambia una reunión.

Los eventos de todo el día, libres y provisionales nunca cuentan, y cada conflicto aparece una sola vez. La ubicación de trabajo, el tiempo de concentración y el estado «Fuera de la oficina» de Google tampoco cuentan. Tampoco cuenta un bloque tuyo que incluya otras reuniones, como un día en la oficina: solo pueden entrar en conflicto las reuniones que contiene. Un bloque sin otras personas ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que incluya a otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué entra en conflicto: los dos primeros y, después, cuántos más hay. Una tarea en la que no has hecho nada se cierra automáticamente cuando su conflicto forma parte de otra tarea o resulta que no era un conflicto.

## Prepárate para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Prepárate para** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información sobre su trayectoria si está disponible.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas. Cada línea incluye la reunión o el mensaje de donde procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis cumplir, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que resolver o llevar, y qué probablemente les interese.

La tarea llega la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está pensada para leerla: cuando la hayas leído, pulsa **Hecho**. Si contiene una promesa o una pregunta que requiere una acción, tendrá su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine te responderá o incorporará tu nota al resumen, por ejemplo, en **Decidir o llevar**, y aprenderá de ella. No se envía nada desde un resumen.

Las reuniones anteriores cuentan si participó alguien ajeno a la empresa que también estará en la nueva, sea cual sea el título de la reunión y la dirección que haya usado esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo; si no hay, lee la transcripción o las notas del evento del calendario. Las más recientes tienen más peso y no muestra como pendiente algo que se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu llegada.

Un resumen de trabajo no lee notas personales ni información de la Machine de otra persona. El texto es solo para ti: no se incluye al delegar una tarea y no se puede enviar para revisión. Si no hay notas, esas líneas no aparecen.

Usa la información que ya hay en tu Machine. Si es tu primera reunión con alguien de una empresa, también lee la página de inicio de la web de esa empresa.

También hace una búsqueda breve en la web sobre el nombre de esa persona y su empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia cuenta de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si tienes una clave de API de OpenAI o usas otro modelo y no has configurado un proveedor, no se hace ninguna búsqueda. Para desactivar solo la búsqueda con tu cuenta, cambia `meeting_prep_signin_search` a `false` en `config.json`.

En la búsqueda solo se envían el nombre público de la persona, el de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace, pero nadie lo comprueba: ábrelo antes de fiarte de la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión a la que hayas aceptado asistir puede tener un resumen antes de que hayáis intercambiado una palabra: a qué se dedica su empresa, qué supone eso para ti y, si se sabe, quiénes son. Si solo tienes el nombre de pila, solo conserva lo que encuentre en la búsqueda si apunta a una única persona. Si desactivas **Buscar contactos de trabajo** (Ajustes, Seguridad), no se busca ni se consulta ninguna información.

Las reuniones periódicas solo tienen un resumen si hay novedades desde la última vez: un mensaje, notas o una promesa. El resumen indica qué hay de nuevo, no repite lo del resumen anterior. Llega una vez que ha terminado la reunión anterior, como máximo para dos reuniones periódicas al día.

Una reunión solo con tu equipo tiene un resumen únicamente si las notas anteriores de la misma serie (o del mismo título, si coincide una persona) contienen algo pendiente para ti: una tarea tuya sin completar, una pregunta para ti, una decisión por tomar o una promesa que hiciste. Las tareas pendientes de tus compañeros no generan ningún resumen. No busca información sobre tus compañeros y, si puede, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que has rechazado no generan tareas. Si cambia la hora de una reunión, su tarea se conserva y se actualiza. Una tarea descartada no vuelve a aparecer y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido del resumen, se vuelven a redactar una vez los resúmenes de las reuniones que aún no han empezado. Conservan el título, las fuentes y el lugar que ocupan en la lista. Los que hayas cambiado, pospuesto o cerrado no se modifican. Tampoco se modifica el de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**. Tócala una vez para abrir su chat.
