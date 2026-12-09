---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: fb0b3b6b5cf171be
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y los billetes que llegan a tu correo.

Una reunión que aparece en dos calendarios se muestra una sola vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados, con el nombre de pila de esa persona; nunca crean una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una sola franja a lo largo de esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas cuenta como una sola promesa, marcada con «Con» y el nombre de la otra persona. Si una promesa trata de una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra: **Preparación lista**, **Preparando** o **Tarea**. Las tareas que parecen hechas, porque ya has respondido o porque al ejecutarse se marcaron como hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra los días uno a uno. Desplázate hacia abajo para ver los días siguientes o hacia arriba para ver los anteriores, o pulsa **Mostrar días anteriores**. Se remonta a una semana antes de que conectaras el calendario y, en la parte superior, indica desde qué día. Cuando se haya cargado el [historial](history.md), se remonta aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra todo el mes. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos. Pulsa un día para ver la lista de eventos.

**Hoy**, ‹ y ›, en la parte superior, te permiten cambiar de semana o de mes. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno junto a otro, sin dejar de ser legibles. El resto se muestra como **+N**; púlsalo para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo y dónde es, y quién asiste. Las personas que conoce tu Graph, así como las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tiene esa persona en tu Graph o, si no aparece, su dirección.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha abre la reunión allí. Consultarla no cambia nada.

La sala reservada para una reunión aparece debajo del lugar, nunca como persona ni en tu Graph.

Los enlaces a reuniones aparecen con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando llega a tu correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque lleguen a distintos buzones: el tren al aeropuerto, los vuelos, el coche, la estancia y el viaje de vuelta. Las reservas se agrupan cuando coinciden en fechas o cuando una empieza justo al terminar la otra.

El viaje aparece como una sola franja a lo largo de los días que ocupa. Ábrelo para ver las reservas en orden cronológico, con sus horarios, direcciones, códigos de reserva y asientos.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada ocasión, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados desde tu buzón de trabajo son de Trabajo; los demás, de Personal. Las entradas para algo que tiene lugar durante un viaje se añaden al viaje.

Si aún no ha llegado la fecha de un viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay nada reservado para ir del aeropuerto al hotel. Esos avisos aparecen atenuados y marcados como **Sin reserva**. Si el viaje no incluye ninguna estancia, no se muestra ningún aviso sobre las noches.

- Cada reserva indica de quién procede, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si del correo se ha creado una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza la información; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si alguna no los incluye, por ejemplo, un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de uno en uno, y espera si estás cerca de tu límite de uso. Cuando se haya cargado el [historial](history.md), tu Machine también leerá en segundo plano los correos de reservas del año incluido en el historial.

## Notas y transcripción de las reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas. **Transcripción** recoge lo que se dijo, palabra por palabra. Al principio está plegada y muestra su duración; pulsa **Mostrar** para abrirla.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, pulsa **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (pulsa dos veces). El contenido de una parte no pasa a la otra. En una reunión que puedas modificar, **Notas**, debajo del formulario, permite abrirlas.

Si tienes conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción. Se indican con **De Zoom**, **De Google Meet**, **De Teams**, **De Granola** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran las dos.

También pueden añadirse notas al propio evento del calendario de la reunión, después de que haya empezado, o llegar por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si indican claramente qué hay que hacer. Si las mismas notas llegan por dos vías, se crea una sola tarea cuya fuente es la reunión: «Fuente: notas de» la reunión.

Si una reunión tiene transcripción pero no notas, aparece **Generar notas**. The Machine las redacta a partir de la transcripción: un resumen breve, las decisiones y las tareas con quién debe hacerlas, en el idioma de la reunión.

Aparece **Escribiendo notas…** y el proceso continúa aunque cierres la reunión. Si es larga, puede tardar unos minutos y usar tu propio modelo. Las notas indican **Redactado por The Machine** y nunca sustituyen las notas que has añadido.

También puedes pedirle a The Machine que las añada. Por ejemplo, en una tarea, puedes pedirle «añade esta transcripción a la reunión de hoy del equipo». La transcripción se añade a Transcripción y el resumen, a Notas. En Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas para preparar los seguimientos de la reunión. Son de Trabajo o Personal, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una línea de tiempo, en una búsqueda de mensajes o como fuente de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: pulsa **Atrás** en la parte superior izquierda o usa el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** crea uno (en el móvil, está en **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para cambiarlo o **Eliminar**lo (pulsa dos veces).

**Dónde** sugiere lugares mientras escribes: primero, los que has usado antes y tus organizaciones; después, las direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige una sugerencia o conserva el texto que has escrito.

**Invitar** permite añadir personas de tu Graph o cualquier dirección de correo. Solo está disponible en tu propio calendario. Encima del botón aparecen las personas que recibirán la invitación y el botón indica cuántas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando pulsas el botón, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede sugerir un cambio, como añadir una recogida. Te muestra exactamente qué cambiará y solo lo hace si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no tienes un calendario, **Conecta tu calendario** abre Conexiones, donde puedes conectar [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo u ofrecerte la opción de rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si hay una nueva coincidencia mientras la tarea sigue pendiente, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si más adelante se crea o modifica una reunión.

Los eventos de todo el día, los marcados como libres y los provisionales nunca cuentan; cada conflicto se muestra una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni la ausencia de la oficina de Google. Lo mismo ocurre con un bloque creado por ti que incluya otras reuniones, como un día en la oficina: solo pueden entrar en conflicto las reuniones que contiene. En cambio, un bloque sin otras personas ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que tenga a otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué coincide: primero los dos primeros eventos y, después, cuántos más hay. Una tarea en la que no has hecho nada se cierra automáticamente si el conflicto corresponde a otra tarea o si resulta que no había conflicto.

## Prepárate para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, y algunos datos de su trayectoria, si se conocen.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto está todo. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Ha cambiado desde entonces:** y **Aún pendiente:** qué ha surgido en reuniones anteriores con las mismas personas. Cada elemento incluye la reunión o el mensaje del que procede.
- **Promesas pendientes:** qué tenéis pendiente tú o la otra persona, según las promesas de tu Machine.
- **Preguntas abiertas:** qué sigue sin respuesta.
- **Decidir o llevar:** qué hay que decidir o llevar, y qué es probable que les interese.

La tarea aparece por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está lista para leer: cuando la hayas leído, pulsa **Hecho**. Si incluye una promesa o pregunta que requiere hacer algo, tendrá su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sepas. The Machine te responderá o incluirá tu nota en el resumen, por ejemplo, en **Decidir o llevar**, y aprenderá de ella. No se envía nada desde el resumen.

Se tienen en cuenta las reuniones anteriores que tengan a alguien externo en común, independientemente del nombre de la reunión y de la dirección que haya usado. Se leen las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no hay, se usa la transcripción o las notas del evento del calendario. Las notas más recientes tienen más peso y no se muestran como pendientes los temas que se hayan resuelto después.

También se tienen en cuenta las notas y los mensajes del [Historial](history.md), para que el resumen incluya reuniones de antes de que empezaras.

Un resumen de trabajo no lee notas personales ni nada de la Machine de otra persona. El texto es solo para ti: no se incluye en un traspaso ni se puede enviar para que lo revisen. Si no hay notas, esas secciones no aparecen.

El resumen usa lo que ya hay en tu Machine. Si es una primera reunión con alguien de una empresa, también consulta la página de inicio de la web de la empresa.

Además, hace una búsqueda breve en la web sobre el nombre de la persona y su empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu sesión de ChatGPT o Claude, que consume una pequeña parte de tu plan. Si usas una clave de API de OpenAI u otro modelo y no tienes un proveedor, no se realiza ninguna búsqueda. Para desactivar solo la búsqueda con tu sesión, cambia `meeting_prep_signin_search` a `false` en `config.json`.

En la búsqueda solo se incluyen el nombre público de la persona, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y no se verifica; ábrelo antes de fiarte de lo que dice. En el chat de la tarea aparece **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayáis intercambiado una palabra: a qué se dedica la empresa, qué significa para ti y, si se sabe, quién es la persona. Si solo se conoce el nombre de pila, solo se incluyen resultados de búsqueda cuando apuntan a una única persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se consulta ni se busca nada.

Las reuniones recurrentes solo reciben un resumen si ha habido novedades desde la última vez: un mensaje, notas o una promesa. El resumen cuenta qué hay de nuevo, no lo que decía el anterior. Se crea cuando termina la reunión anterior y, como máximo, para dos reuniones recurrentes al día.

Las reuniones solo con tu equipo reciben un resumen únicamente si las notas anteriores de esa serie, o del mismo título cuando coincida alguien, dejan algo pendiente para ti: un paso que te corresponde, una pregunta dirigida a ti, una decisión que aún tengas que tomar o una promesa que hayas hecho. Los pasos que solo deben hacer tus compañeros no dan lugar a un resumen. No se busca información sobre tus compañeros y, si es posible, el resumen llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si se cambia la hora de una reunión, se conserva su tarea. Las tareas descartadas no vuelven a aparecer y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia la información del resumen, se vuelve a redactar una vez para las reuniones que aún no han tenido lugar. El título, las fuentes y el lugar en la lista no cambian. Los resúmenes que hayas modificado, pospuesto o cerrado se mantienen igual, al igual que los de las reuniones que empiezan en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**. Pulsa una vez para abrir su chat.
