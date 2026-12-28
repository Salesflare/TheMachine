---
title: Calendario
area: calendar
summary: La semana que tienes por delante en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7f64182a89928d0b
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Una reunión que aparece en dos calendarios solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona. Nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que abarcan. En Agenda, un viaje aparece primero en cada uno de sus días. En Semana y Mes, aparece como una franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada «Con» y el nombre de la otra persona. Si una promesa es sobre una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, la fila muestra **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Una tarea que parece hecha (porque ya has respondido o porque al ejecutarse se ha completado) no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba (o toca **Mostrar días anteriores**) para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra arriba desde qué día. Cuando se haya incorporado el [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, permiten cambiar de semana o de mes. La vista que elijas se recuerda en ese dispositivo.

En la vista semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se pueden leer. El resto se muestran como **+N**. Tócalo para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de su tarea, la promesa, el viaje o evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo y dónde es, y quién asiste. Las personas que conoce tu Graph y las organizaciones y proyectos asociados a la reunión enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tiene en tu Graph o, si no lo hay, su dirección.

En una reunión con una tarea, la fila abre la reunión y su etiqueta (**Tarea**, **Preparación lista**) abre la tarea. En el móvil, abre la reunión y toca la tarea debajo de **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**), en el menú **⋮** de la parte superior derecha, abre el evento en ese servicio. Verlo no cambia nada.

Si se ha reservado una sala para una reunión, aparece debajo de dónde, nunca como persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a buzones distintos: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan cuando sus fechas coinciden o cuando una empieza justo al terminar la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces un segundo pedido para el mismo evento, se añade al mismo evento. Si reservas las entradas desde tu buzón de trabajo, el evento es de trabajo. De lo contrario, es personal. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún no ha llegado la fecha del viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ninguna reserva para ir del aeropuerto al hotel. Esos mensajes aparecen atenuados y con la etiqueta **Sin reserva**. Si un viaje no tiene ningún alojamiento, en su página solo aparece **No se encontró alojamiento en tu correo**, porque quizá te alojes en casa de amigos.

- Cada reserva indica de quién procede, por ejemplo, **De Example Tickets**, y abre el correo correspondiente.
- Si el correo generó una tarea, por ejemplo, para pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza la fila. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Si un reembolso se retrasa, tiene su propia tarea. Cuando incluye el código de reserva de algo del viaje, **Abrir la tarea** aparece en esa fila.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

### Tu próximo viaje, encima de tus tareas

Desde una semana antes del viaje hasta que termina, aparece una fila encima de tus tareas con las fechas y, después, el vuelo, tren, autobús o ferry de hoy o de mañana, con el horario y el asiento. Si un correo cambia el horario, durante dos días la fila muestra el horario nuevo y el anterior.

Si tienes alojamiento algunas noches y otras no, la fila aparece con dos semanas de antelación e indica cuántas noches faltan, por ejemplo, **1 noche sin alojamiento**. La franja del Calendario también muestra ese número.

Toca la fila para abrir el viaje. **×** la oculta en ese viaje en todos tus dispositivos. No es una tarea y nunca envía una notificación. Si ejecutas tu propia Machine, `trip_line` en `config.json` la activa.

### Cómo se leen las reservas

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si no es así, como en un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de pocos en pocos, y espera si estás cerca de tu límite de uso. Los correos de reserva del año que conserva el [historial](history.md) de tu Machine se leen en segundo plano cuando se incorpora ese historial.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** es lo que se dijo, palabra por palabra. Al principio está plegada y muestra cuánto dura. Toca **Mostrar** para abrirla.

Si no se cargan, se vuelve a intentar automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda ahí. En una reunión que puedas cambiar, **Notas**, debajo del formulario, las abre.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con la etiqueta **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que hayas añadido. Si están las dos, se muestran las dos.

También puedes añadir notas al evento de calendario de la propia reunión después de que empiece, o recibirlas por correo de Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de notas que indiquen claramente los siguientes pasos. Si las mismas notas llegan por dos vías, se crea una sola tarea y la reunión aparece como origen: «Origen: notas de» la reunión.

Las promesas que otras personas hacen por ti en una reunión también cuentan, incluidas las que aparecen en notas que te reenvía un compañero. Primero se comprueban dos cosas: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar el precio o hacer un pago; y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, con la etiqueta **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas pendientes con la persona responsable, en el idioma de la reunión, además de una o dos secciones que dependan del tipo de reunión, como las objeciones en una llamada de ventas. Para acertar con los nombres y los cargos, lee la transcripción o, si no está disponible, las notas de la aplicación; también consulta quiénes estaban invitados según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción ha entendido mal se escriben como aparecen en tu Graph. Cuando no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a quienes no están identificados cuando está claro quiénes son. Si en la reunión se menciona el cargo o la organización de alguien, aparece en **Personas** y tu Graph lo aprende.

**Contrastado con la presentación** enumera cifras, nombres o datos que se mencionan en la reunión y que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados cerca de la fecha de la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de segundo plano más económico y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no pudo hacerlo, aparece **Reintentar**.

También puedes pedírselo a The Machine. Pídeselo desde una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy sobre el tablero». La transcripción se añade a Transcripción y el resumen, a Notas. En el Calendario, las reuniones que tienen notas o transcripción muestran **Notas** o **Transcripción**.

The Machine lee ambas para encontrar seguimientos de la reunión. Son de trabajo o personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia: toca **Atrás**, arriba a la izquierda, o el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y otros calendarios solo se pueden consultar. **Nuevo evento** añade uno (en el móvil, está en **+** en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento sin invitados de ese calendario para cambiarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones, y luego direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían a la búsqueda las palabras que escribas. Elige una sugerencia o conserva el texto que has escrito.

Con una Machine autoalojada, también puedes elegir tu propia búsqueda de direcciones de Photon o desactivarla: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Solo está disponible en tu propio calendario. Encima del botón se muestra quién recibirá una invitación, y el botón indica cuántas personas son: **Añadir e invitar a 2 personas**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede sugerir un cambio, como añadir una recogida. Muestra exactamente qué va a cambiar y solo lo hace si tocas **Añadir**, **Guardar** o **Eliminar**. En tu propio calendario de Google también puedes [invitar a personas](google-calendar.md#invite-people-from-a-to-do) desde una tarea.

¿Aún no tienes reuniones? Si no has conectado ningún calendario, **Conecta tu calendario** abre Conexiones: conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponer que lo rechaces. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece un nuevo conflicto mientras la tarea sigue abierta, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si se crea o cambia una reunión más adelante.

Los eventos de todo el día, los marcados como libre y los provisionales no cuentan. Cada conflicto se detecta una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni la opción de Google para indicar que estás fuera de la oficina. Tampoco cuentan los bloques que creas tú y que contienen otras reuniones, como un día en la oficina: solo pueden tener conflictos las reuniones incluidas en el bloque. Un bloque sin otras personas ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que tenga otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué coincide: primero los dos primeros eventos y luego cuántos más hay. Una tarea sobre la que no hayas hecho nada se cierra sola si el conflicto ya está en otra tarea o si no había ningún conflicto.

## Prepárate para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Prepararse para** la reunión. Es un informe breve:

- **Quién:** quiénes son, según tu Graph, y algún dato de su trayectoria cuando se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, cuando sea relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto está. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Ha cambiado desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas, con un enlace a la reunión o el mensaje de origen en cada línea.
- **Promesas pendientes:** lo que tú o esas personas aún tenéis pendiente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que resolver o llevar, y qué es probable que les interese.

Si después llegan mensajes nuevos sobre la reunión, sus novedades aparecen arriba como **Ha cambiado desde entonces:** y el resto del informe se mantiene.

El informe llega la mañana de un día laborable: el mismo día si la reunión es por la tarde; si no, el día laborable anterior. Está para leerlo: cuando lo hayas leído, toca **Hecho**. Si incluye una promesa o pregunta que requiere acción, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine te responde o incorpora tu nota al informe, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde el informe.

Las reuniones anteriores cuentan si en ambas participa alguien ajeno a tu empresa, independientemente del nombre de la reunión o de la dirección que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de tu aplicación de reuniones o las que te hayan enviado por correo. Si no hay, lee la transcripción o las notas del evento de calendario. Las más recientes tienen más peso y los puntos resueltos más adelante no aparecen como pendientes.

También cuentan las notas y los mensajes del [Historial](history.md), para que el informe tenga en cuenta las reuniones anteriores a tu incorporación.

Un informe de trabajo no lee notas personales ni nada de la Machine de otra persona. Puede que lo leas en una pantalla compartida, así que tampoco incluye los correos de tu buzón de trabajo que solo dieron lugar a tareas personales, como una pregunta sobre las fotos de una fiesta. El texto se queda contigo: no se incluye al delegar una tarea ni se puede enviar para revisión. Si no hay notas, esas líneas no aparecen.

Usa lo que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio de la web de esa empresa.

También hace una búsqueda rápida en la web sobre su nombre y empresa. Usa tu inicio de sesión de ChatGPT o Claude, que consume una pequeña parte de tu plan. Si has configurado un proveedor de búsqueda en OpenClaw, usa ese. Si no tienes proveedor y usas una clave de API de OpenAI u otro modelo, no se busca nada. Para desactivar solo la búsqueda con inicio de sesión, configura `meeting_prep_signin_search` como `false` en `config.json`.

La búsqueda solo recibe el nombre público de la persona, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y no se comprueba la información. Ábrelo antes de fiarte de lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un informe antes de que hayáis hablado: a qué se dedica su empresa, qué supone eso para ti y, cuando se sabe, quiénes son. Si solo tienes su nombre de pila, conserva los resultados de la búsqueda únicamente cuando apuntan a una sola persona. Si desactivas **Buscar contactos de trabajo** (Ajustes, Seguridad), no se consulta ni se busca nada.

Una reunión recurrente solo genera un informe si hay novedades desde la última vez: un mensaje, notas o una promesa. El informe indica qué ha cambiado, no repite el contenido del anterior. Llega cuando termina la reunión anterior, como máximo para dos reuniones recurrentes al día.

Una reunión solo con tu equipo tiene un informe únicamente si las notas anteriores de la misma serie (o del mismo título, si participaste en alguna) dejan algo pendiente para ti: una acción tuya, una pregunta dirigida a ti, una decisión por tomar o una promesa que hiciste. Las acciones que solo deben hacer tus compañeros no generan un informe. No busca información sobre tus compañeros y el informe llega, si es posible, la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si se cambia la hora de una reunión, se conserva la misma tarea con la nueva hora. Una tarea descartada no vuelve a aparecer y la de una reunión cancelada se cierra sola.

Si una actualización cambia el contenido del informe, los informes abiertos de reuniones futuras se redactan de nuevo una sola vez con los cambios. Conservan el título, las fuentes y su lugar en la lista. Los informes que hayas cambiado, pospuesto o cerrado no cambian. Tampoco cambia el de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea debajo de **Tarea**. Puedes abrirla con un toque desde el chat de la reunión.
