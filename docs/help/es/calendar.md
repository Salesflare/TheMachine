---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 907fe573ce632e69
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas el día que vuelven,
- seguimientos del trabajo que has pasado a otras personas,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de los correos de reservas y entradas.

Una reunión que aparece en dos calendarios solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados, con el nombre de pila de esa persona. Nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que ocupan. En Agenda, un viaje aparece primero cada uno de sus días; en Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada con «Con» y el nombre de la otra persona. Si hay una promesa sobre una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, muestra su estado: **Preparación lista**, **Preparando** o **Tarea**. Una tarea que parece hecha, porque ya has respondido o porque la ejecución la encontró hecha, no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra arriba una línea que indica desde qué día. Cuando se haya cargado tu [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos al día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten avanzar y retroceder por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se pueden leer. El resto se muestra como **+N**. Al pulsarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo, dónde y quiénes asisten. Las personas que conoce tu Graph, y las organizaciones y los proyectos de la reunión, enlazan a sus páginas. **Abrir en Google Calendar** (o **Abrir en Outlook**) aparece debajo y abre la reunión en ese servicio. Consultarla no cambia nada.

Si hay una sala reservada para la reunión, aparece debajo de dónde, nunca como persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes en el correo una reserva de vuelo, hotel, alojamiento vacacional, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, sin importar en cuál de tus buzones las recibas: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan cuando coinciden en fechas o cuando una empieza justo al terminar la otra.

El viaje aparece como una sola franja que abarca sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, partido, festival o congreso crean un evento, uno por cada evento, con el lugar, el código de reserva, los asientos y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Si reservas las entradas con tu correo de trabajo, el evento es de Trabajo; si no, es Personal. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún falta para el viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay nada reservado para ir del aeropuerto al hotel. Esas líneas aparecen atenuadas y con la etiqueta **Sin reserva**. Si no hay ningún alojamiento, el viaje no indica nada sobre las noches.

- Cada línea indica de dónde procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambias una reserva, se actualiza su línea; si la cancelas, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero de trabajo que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluye los detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si es un correo reenviado o de una web pequeña de reservas, tu [modelo](model.md) lee el correo en segundo plano, unos pocos cada vez, y espera si estás cerca del límite de uso. Una vez cargado el [historial](history.md), los correos de reservas del año que conserva tu Machine se leen en segundo plano.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está plegada y se indica cuánto dura; **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, pulsa **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (pulsa dos veces). Lo que añadas a una parte se queda ahí. En las reuniones que puedes cambiar, la opción **Notas**, debajo del formulario, las abre.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md) o [Granola](granola.md), sus notas aparecen en Notas y su transcripción en Transcripción, con la etiqueta **De Zoom**, **De Google Meet** o **De Granola**. Nunca reemplazan lo que has añadido: si están las dos, se muestran las dos.

También pueden aparecer notas en el evento de calendario de la propia reunión, añadirse después de que empiece o llegar por correo de Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si contienen pasos siguientes claros. Si llegan las mismas notas por dos vías, se crea una sola tarea, cuya fuente es la reunión: «Fuente: notas de» la reunión.

Si una reunión tiene transcripción, pero no notas, aparece la opción **Generar notas**. The Machine las redacta a partir de la transcripción: un breve resumen, las decisiones y las tareas pendientes, con sus responsables, en el idioma de la reunión.

Aparece **Escribiendo notas…** y el proceso continúa aunque cierres la reunión. Si la reunión es larga, puede tardar unos minutos y usa tu propio modelo. Las notas indican **Escrito por The Machine** y nunca reemplazan las que hayas añadido.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy del equipo». La transcripción se añade a Transcripción y el resumen, a Notas. Si una reunión tiene notas o transcripción, en Calendario aparece **Notas** o **Transcripción**.

The Machine lee ambas para buscar tareas pendientes de la reunión. Son de Trabajo o Personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una cronología, en una búsqueda de mensajes o como fuente de una tarea. **Invitación original**, al final, muestra la invitación tal como llegó.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tus propios calendarios de Google. Outlook y los demás calendarios son solo de consulta. **Nuevo evento** añade un evento (en el móvil, está debajo de **+** en la barra superior): elige el calendario, el título y la hora. Haz clic en un evento sin invitados de ese calendario para cambiarlo o **Eliminar** (pulsa dos veces).

Al escribir en **Dónde**, aparecen sugerencias de lugares: primero los que has usado antes y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige una sugerencia o deja tu propio texto.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Encima del botón se indica quién recibirá una invitación y el botón muestra cuántas personas son: **Añadir e invitar a 2**. Google envía las invitaciones al pulsarlo, no antes. Si no añades invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede sugerir un cambio, por ejemplo, añadir una recogida. Se muestra exactamente qué cambiará y solo se hace si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no tienes ningún calendario conectado, **Conecta tu calendario** abre Conexiones, donde puedes conectar [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Cuando una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una sola tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o sugerir que lo rechaces. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece otro conflicto mientras la tarea sigue pendiente, se añade a ella. Una vez hecha o descartada, solo vuelve a aparecer si se crea o se cambia una reunión más adelante.

Los eventos de todo el día, los que aparecen como libre y los provisionales no cuentan. Cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado «fuera de la oficina» de Google. Tampoco cuenta un bloque tuyo que incluya otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que contiene. Un bloque sin otras personas ni reuniones, como un vuelo, sí entra en conflicto con un evento en el que haya otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué entra en conflicto: primero los dos primeros y después cuántos más hay. Una tarea en la que no hayas hecho nada se cierra automáticamente si el conflicto está en otra tarea o si resulta que no había ningún conflicto.

## Preparativos para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar** la reunión. Es un informe breve:

- **Quién:** quiénes son, según tu Graph, y algunos datos de su trayectoria cuando se conocen.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** qué surgió en reuniones anteriores con las mismas personas, con un enlace a la reunión o el mensaje de origen en cada línea.
- **Promesas pendientes:** lo que tú o esas personas aún tenéis pendiente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que resolver o llevar, y qué les interesará probablemente.

La tarea aparece la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está para que la leas: cuando la hayas leído, pulsa **Hecho**. Si incluye una promesa o una pregunta que requiere una acción, esa acción tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine te responde o incorpora la nota al informe, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde un informe.

Las reuniones anteriores cuentan si incluyen a alguien de fuera, sin importar cómo se llamaran ni qué dirección de correo usara esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te enviaron por correo. Si no hay, lee la transcripción o las notas del evento de calendario. Da más importancia a las más recientes y no muestra como pendiente un asunto que se haya resuelto después.

También cuentan las notas y los mensajes de [Historial](history.md), así que el informe puede incluir reuniones anteriores a tu incorporación.

Un informe de Trabajo no lee notas personales ni nada de la Machine de otra persona. El texto se queda contigo: no se incluye al hacer un traspaso ni se puede enviar para revisión. Si no hay notas, esas líneas no aparecen.

Usa lo que ya hay en tu Machine. Si es tu primera reunión con alguien de una empresa, también consulta la página de inicio de la web de esa empresa.

Además, hace una búsqueda breve en la web sobre su nombre y empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu cuenta de ChatGPT o Claude, lo que consume parte de ese plan. Si tienes una clave de API de OpenAI o usas otro modelo y no hay ningún proveedor, no se hace ninguna búsqueda. Para desactivar solo las búsquedas con tu cuenta, cambia `meeting_prep_signin_search` a `false` en `config.json`.

En la búsqueda solo se envían el nombre público de esa persona, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y nadie lo verifica: ábrelo antes de fiarte de lo que dice. En el chat de la tarea aparece **Buscó en la web**.

Así, si aceptas una primera reunión, puedes recibir un informe antes de haber intercambiado una palabra: a qué se dedica su empresa, qué significa eso para ti y, si se sabe, quién es esa persona. Si solo tienes un nombre de pila, solo se conserva lo que encuentre la búsqueda si apunta a una única persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se consulta información ni se hacen búsquedas.

Una reunión periódica solo genera un informe si hay novedades desde la última vez: un mensaje, notas o una promesa. El informe indica qué hay de nuevo, no repite el anterior. Aparece cuando termina la reunión anterior, con un máximo de dos reuniones periódicas al día.

Una reunión solo con tu equipo tiene un informe únicamente si las notas anteriores de la misma serie, o del mismo título y con alguna de las mismas personas, dejan algo pendiente para ti: un paso que te corresponde, una pregunta dirigida a ti, una decisión pendiente o una promesa que hayas hecho. Los pasos que solo corresponden a tus compañeros no generan un informe. No busca información sobre tus compañeros y, si es posible, el informe llega la mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si cambias la hora de una reunión, conserva su tarea en la nueva hora. Una tarea descartada no vuelve a aparecer, y la de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de un informe, se vuelven a redactar una sola vez los informes de las reuniones que aún no han tenido lugar. Conservan el título, las fuentes y el lugar que ocupan en tu lista. Los informes que hayas cambiado, pospuesto o cerrado no se actualizan. Tampoco se actualizan los de reuniones que empiezan en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**, a un toque de su chat.
