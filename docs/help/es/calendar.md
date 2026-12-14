---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 1d7cb1717eb3c888
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas que vuelven ese día,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión aparece en dos calendarios, solo se muestra una vez. Los eventos de un calendario que alguien haya compartido contigo aparecen atenuados y con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día, en cada uno de los días que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una sola franja que abarca esos días, como «Viaje a Lisboa».

Un plan acordado con otra persona es una sola promesa, marcada como «Con» y su nombre. Si una promesa trata de una reunión que tienes ese día con esa misma persona, aparece en la fila de la reunión.

Las tareas **Vencida** aparecen primero. Si una reunión tiene una tarea pendiente, se muestra su estado: **Preparación lista**, **Preparando** o **Tarea**. Las tareas que parecen terminadas (porque ya has respondido o porque la revisión las ha marcado como hechas) no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los próximos días o hacia arriba (o pulsa **Mostrar días anteriores**) para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra una línea en la parte superior que indica desde qué día. Cuando se haya cargado el [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y › en la parte superior te permiten avanzar y retroceder por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se pueden leer. Los demás se muestran como **+N**; al pulsarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo y dónde es, y quién asiste. Las personas que conoce tu Graph, y las organizaciones y los proyectos relacionados con la reunión, enlazan a sus páginas. Si la invitación no indica el nombre de alguien, se muestra el nombre que tiene esa persona en tu Graph o, si no lo hay, su dirección.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha la abre allí. Consultar una reunión no la modifica.

Si una reunión tiene reservada una sala, aparece en el campo del lugar, nunca como persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a las invitaciones de Google Calendar aparecen en **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento del aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a distintos buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan si sus fechas coinciden o si una empieza cuando termina la otra.

El viaje aparece como una sola franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Si reservas las entradas desde el buzón de trabajo, el evento se marca como Trabajo; de lo contrario, como Personal. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún no ha empezado el viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ninguna reserva para ir del aeropuerto al hotel. Esas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si el viaje no tiene ningún alojamiento, no se indica nada sobre las noches.

- Cada línea indica de dónde procede la reserva, como **De Example Tickets**, y abre ese correo.
- Si del correo se creó una tarea, por ejemplo, para pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza su línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los datos en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si es un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lo lee en segundo plano, de pocos en pocos, y espera si estás cerca del límite de uso. Cuando ya se haya cargado el [historial](history.md), tu Machine también leerá en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está plegada y muestra cuánto dura; **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, pulsa **Reintentar**.

Cada parte tiene sus propias opciones: **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). El contenido de una parte se queda en ella. Si puedes cambiar la reunión, **Notas** debajo de su formulario las abre.

Si conectas [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con las etiquetas **De Zoom**, **De Google Meet**, **De Teams**, **De Granola** o **Desde Notion**. Nunca sustituyen lo que hayas añadido: si están las dos, se muestran ambas.

También puedes añadir notas al evento de calendario de la propia reunión, después de que haya empezado, o recibirlas por correo de Zoom o Gemini. Cuando termina la reunión, The Machine crea tareas a partir de ellas solo si indican pasos siguientes concretos. Si llegan las mismas notas por dos vías, se crea una sola tarea y se indica la reunión como origen: «Origen: notas de» la reunión.

Las promesas que se hacen en una reunión en tu nombre también se tienen en cuenta, incluso en notas que te reenvía un compañero. Se revisan especialmente dos casos: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, hacer un descuento o realizar un pago, y que te pidan enviar cosas a una dirección que nunca has usado.

Si una reunión tiene transcripción, pero no notas, aparece la opción **Generar notas**. The Machine las redacta a partir de la transcripción: un breve resumen, decisiones y tareas con quién debe hacerlas, en el idioma de la reunión.

Aparece **Escribiendo notas…** y el proceso continúa aunque cierres la reunión. Si es larga, puede tardar unos minutos y usa tu propio modelo. Las notas indican **Escritas por The Machine** y nunca sustituyen las que hayas añadido.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy del consejo». La transcripción se añade a Transcripción y el resumen a Notas. En Calendario, las reuniones que tienen notas o transcripción muestran **Notas** o **Transcripción**.

The Machine lee ambas para encontrar tareas de seguimiento de la reunión. Se marcan como Trabajo o Personal, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión muestra estos detalles dondequiera que la encuentres: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: pulsa **Atrás** en la parte superior izquierda o el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y otros calendarios solo se muestran. **Nuevo evento** añade uno (en el móvil está en **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar**lo (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige una sugerencia o conserva el texto que has escrito.

**Invitar** añade a personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Encima del botón se indican las personas que recibirán la invitación y el botón muestra cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo pulsas, no antes. Si no hay invitados, nadie recibirá una invitación ni una actualización.

Una tarea también puede ofrecerte un cambio, como añadir una recogida. Te muestra exactamente qué cambiará y solo se aplica si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes un calendario conectado, **Conecta tu calendario** abre Conexiones: conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar un mensaje breve para cambiarlo o proponerte que lo rechaces. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si hay un nuevo conflicto mientras la tarea sigue pendiente, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si una reunión creada o modificada más tarde genera otro conflicto.

Los eventos de todo el día, los que indican que estás disponible y los provisionales no cuentan. Cada conflicto solo aparece una vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Tampoco cuentan los bloques que has creado tú y que incluyen otras reuniones, como un día de oficina: solo las reuniones incluidas en ellos pueden generar conflictos. Un bloque sin otras personas ni reuniones, como un vuelo, sí puede generar un conflicto con un evento que tenga otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué coincide: se muestran los dos primeros y, después, cuántos más hay. Si no haces nada con una tarea, se cierra automáticamente cuando el conflicto está en otra tarea o resulta que no existía.

## Prepárate para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar la reunión**. Es un informe breve:

- **Quién:** quiénes son, según tu Graph, con información de su trayectoria si la hay.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas, con un enlace en cada línea a la reunión o el mensaje de donde procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decisiones o cosas que llevar:** qué hay que resolver o llevar, y qué es probable que les interese.

El informe llega la mañana de un día laborable: el mismo día de la reunión si es por la tarde; de lo contrario, el día laborable anterior. Es solo para leer: aparece como **Hecho** cuando lo hayas leído. Si contiene una promesa o una pregunta que requiere una acción, esa acción tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sepas. The Machine te responde o incorpora tu nota al informe, por ejemplo, en **Decisiones o cosas que llevar**, y aprende de ella. No se envía nada desde un informe.

También se tienen en cuenta reuniones anteriores si en ambas participa alguien ajeno a tu empresa, sea cual sea el nombre de la reunión o la dirección que haya usado esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no hay, usa la transcripción o las notas del evento del calendario. Da más peso a las más recientes y no muestra como pendiente algo que ya se haya resuelto después.

También se tienen en cuenta las notas y los mensajes del [Historial](history.md), así que el informe puede incluir reuniones anteriores a tu incorporación.

Un informe de trabajo no lee notas personales ni contenido de la Machine de otra persona. El texto se queda contigo: no se incluye en un traspaso ni se puede enviar para revisión. Si no hay notas, no se muestran esas líneas.

El informe usa lo que ya hay en tu Machine. Si es tu primera reunión con alguien de una empresa, también consulta la página de inicio del sitio web de esa empresa.

También hace una breve búsqueda web sobre el nombre de esa persona y su empresa. Usa el proveedor de búsquedas que hayas configurado en OpenClaw o, si no hay ninguno, tu propia sesión de ChatGPT o Claude, que consume una pequeña parte de ese plan. Si no hay proveedor y usas una clave de API de OpenAI u otro modelo, no se realiza ninguna búsqueda. Para desactivar solo las búsquedas con tu sesión, configura `meeting_prep_signin_search` como `false` en `config.json`.

En la búsqueda solo se incluyen el nombre público de la persona, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo decide qué enlace incluir y no se comprueba su contenido: ábrelo antes de confiar en lo que dice. En el chat de la tarea aparece **Buscó en la web**.

Así, puedes recibir un informe antes de haber intercambiado una palabra con alguien con quien has aceptado reunirte: qué hace su empresa, qué significa para ti y, si se sabe, quién es esa persona. Si solo tienes el nombre de pila, solo se conserva lo que encuentra la búsqueda si apunta a una sola persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se consulta ninguna fuente ni se hace ninguna búsqueda.

Si una reunión se repite, solo se genera un informe si hay novedades desde la última vez: un mensaje, notas o una promesa. El informe indica qué hay de nuevo, no lo que decía el anterior. Se genera cuando ya ha terminado la reunión anterior, como máximo para dos reuniones repetidas al día.

Una reunión solo con tu equipo tiene un informe únicamente si hay notas anteriores de la misma serie (o del mismo título, con alguien que haya asistido a una de ellas) que incluyan algo pendiente para ti: un paso que debas dar, una pregunta para ti, una decisión por tomar o una promesa que hayas hecho. Si solo hay pasos pendientes de compañeros, no se genera ningún informe. No se busca información sobre tus compañeros y, si es posible, el informe llega la mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan informes. Si cambia la hora de una reunión, su tarea se mantiene en la nueva hora. Las tareas descartadas no vuelven a aparecer y las de reuniones canceladas se cierran automáticamente.

Si una actualización cambia el contenido de un informe, los informes abiertos de reuniones futuras se redactan de nuevo una sola vez con los cambios. Mantienen el título, las fuentes y el lugar en la lista. Los que hayas modificado, pospuesto o cerrado no cambian, ni tampoco los de reuniones que empiezan en los próximos minutos.

En los detalles de la reunión, su tarea aparece en **Tarea**. Tócala para abrir su chat.
