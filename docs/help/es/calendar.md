---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: f652112c343adb18
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- revisiones del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión está en dos calendarios, solo aparece una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados, con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de día completo o de varios días aparecen como eventos de día completo en cada uno de los días que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días. En Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan hecho en conjunto cuenta como una sola promesa, marcada con «Con» y el nombre de la otra persona. Si una promesa trata de una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra su estado: **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Las tareas que parecen estar hechas, porque ya has respondido o porque al ejecutarlas se ha visto que ya estaban hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra arriba una línea que indica desde qué día. Cuando se incorpore el [historial](history.md), retrocederá aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos al día. En el móvil aparecen puntos; tócalos para ver la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten desplazarte por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y siguen siendo legibles. El resto se muestra como **+N**. Tócalo para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de su tarea, la promesa, el viaje o evento, o la reunión. Si no puedes modificar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo y dónde es, y quién asiste. Las personas que conoce tu Graph, las organizaciones y los proyectos relacionados con la reunión enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, aparece el nombre que tiene esa persona en tu Graph o, si no lo tiene, su dirección.

Si una reunión tiene una tarea, haz clic en la fila para abrir la reunión y en la etiqueta (**Tarea**, **Preparación lista**) para abrir la tarea. En el móvil, abre la reunión y toca la tarea que aparece en **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮**, arriba a la derecha, abre la reunión allí. Consultarla no cambia nada.

La sala de reuniones reservada para una reunión aparece debajo de dónde, nunca como persona ni en tu Graph.

El enlace de una reunión aparece como el servicio correspondiente, por ejemplo, Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a distintos buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan cuando sus fechas coinciden o cuando una empieza justo al terminar la otra.

El viaje aparece como una sola franja que abarca sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados en tu buzón de trabajo son de Trabajo; los demás son Personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún no has hecho un viaje, tu Machine te indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches**, o que no has reservado cómo ir del aeropuerto al hotel. Esas líneas aparecen atenuadas y con la etiqueta **Sin reserva**. Si el viaje no incluye ninguna estancia, no se muestra información sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha generado una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambias una reserva, se actualiza su línea; si la cancelas, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen sus detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si es un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca del límite de uso. Los correos de reservas del año que tu Machine conserva en el [historial](history.md) se leen en segundo plano cuando ya se ha incorporado ese historial.

## Notas y transcripción de reuniones

Los detalles de una reunión se dividen en dos partes. **Notas** es el resumen: decisiones y tareas. **Transcripción** recoge literalmente lo que se ha dicho. Al principio aparece plegada, junto con su duración. Pulsa **Mostrar** para abrirla.

Si no se cargan, se vuelven a intentar cargar automáticamente durante aproximadamente medio minuto. Después, pulsa **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (pulsa dos veces). El contenido de una parte no se mezcla con la otra. En las reuniones que puedes modificar, abre las notas con **Notas**, debajo del formulario.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con la etiqueta **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran ambas.

También pueden llegar notas en el evento de calendario de la propia reunión, añadirse después de que empiece o recibirse por correo de Zoom o Gemini. Cuando termina la reunión, The Machine crea tareas a partir de ellas solo si hay próximos pasos claros. Si las mismas notas llegan de dos formas, se crea una sola tarea y la reunión aparece como origen: «Origen: notas de» la reunión.

Las promesas que te hacen en una reunión cuentan, también las que aparecen en notas que te reenvía un compañero. Primero se comprueban dos cosas: si alguien con quien nunca has tratado dice que aceptaste trabajar gratis, bajar el precio o hacer un pago, y si alguien pide que envíes algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, con la etiqueta **The Machine, con contexto**. Aparecen junto a las tuyas y a las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, decisiones y tareas con las personas responsables, en el idioma de la reunión, además de una o dos secciones propias de ese tipo de reunión, como las objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no la hay, las notas de la aplicación; también consulta quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya reconocido mal se escriben como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a las personas que hablan sin identificarse cuando está claro quiénes son. Los cargos o las organizaciones que se mencionan en la reunión aparecen en **Personas**, y tu Graph los incorpora.

**Contrastado con la presentación** enumera cifras, nombres o datos mencionados en la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de segundo plano más económico y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no ha podido hacerlo, aparece **Reintentar**.

También puedes pedirle a The Machine que las añada. Pídeselo desde una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy del consejo». La transcripción se añade a Transcripción y el resumen a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas partes para encontrar los próximos pasos de la reunión. Se clasifican como Trabajo o Personal, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

Puedes abrir los detalles de una reunión desde cualquier lugar donde aparezca: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de arriba a la derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla independiente: pulsa **Atrás**, arriba a la izquierda, o el botón Atrás del móvil para volver a donde estabas.

## Añadir o modificar un evento

Desde aquí puedes modificar tu propio calendario de Google. Outlook y los demás calendarios son solo de consulta. **Nuevo evento** crea uno (en el móvil, está en **+**, en la barra superior): elige el calendario, el título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para modificarlo o **Eliminar** (pulsa dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que has usado y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Para buscarlos solo se envían las palabras que escribes. Elige una sugerencia o conserva el texto que has escrito.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Solo está disponible en tu propio calendario. Encima del botón aparece quién recibirá una invitación, y el botón indica cuántas personas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo pulsas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Te muestra exactamente qué cambiaría, y solo se realiza si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no has conectado ningún calendario, **Conecta tu calendario** abre Conexiones, donde puedes conectar [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente de los dos. Puede redactar una nota breve para cambiarlo o proponerte que lo rechaces. No se envía nada hasta que lo apruebas.

Si un evento coincide con varios, se crea una sola tarea para ese evento. Si se produce otro conflicto mientras la tarea sigue pendiente, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si después se crea o modifica una reunión.

Los eventos de día completo, libres o provisionales no cuentan, y cada conflicto se detecta una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Lo mismo ocurre con un bloque tuyo que incluya otras reuniones, como un día en la oficina: solo pueden entrar en conflicto las reuniones que contiene. En cambio, un bloque sin otras personas ni reuniones, como un vuelo, sí entra en conflicto con un evento que tenga otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú puedes ver con qué entra en conflicto: primero los dos primeros y después cuántos más hay. Una tarea sobre la que no has hecho nada se cierra automáticamente si el conflicto corresponde a otra tarea o si al final no era un conflicto.

## Preparación para tus reuniones

Antes de una reunión con personas de fuera de tu empresa, The Machine crea una tarea: **Prepararse para** la reunión. Es una breve guía con la información necesaria:

- **Quién:** quiénes son, según tu Graph, y algún dato sobre sus antecedentes si se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas, con un enlace a la reunión o el mensaje de donde procede cada punto.
- **Promesas pendientes:** lo que tú o esas personas aún debéis cumplir, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** lo que hay que resolver o llevar, y lo que probablemente les interese.

La tarea llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está lista para leer: marca **Hecho** cuando la hayas leído. Las promesas o preguntas que requieren una acción tienen su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine te responde o incorpora la nota a la guía, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde una guía.

**Practica esta reunión** es una vista previa anticipada que está desactivada hasta que `meeting_practice` la active en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando está activada, si una guía de Trabajo incluye historial y algo que resolver, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, revisa las palabras y pulsa **Responder**. Una simulación te hace hasta tres preguntas basadas en la guía y tus respuestas. No sabe lo que piensa nadie. Si hay una voz local disponible, puede leer las preguntas en voz alta después de que uses el micrófono.

Si has configurado [Hablar en vivo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. La otra parte de la simulación habla primero y responde a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. Nada de lo que digas se guarda en el chat de la tarea.

Después de responder, elige **Recibir comentarios** para ver una oportunidad que no has aprovechado y una respuesta mejor, si la guía aporta suficiente información. La práctica usa tu modelo y la configuración de entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat habitual para los cambios que quieras conservar.

Las reuniones anteriores cuentan si alguien de fuera participó en ambas, sin importar cómo se llamaran ni qué dirección usara. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te envió por correo; si no hay, consulta la transcripción o las notas del evento de calendario. Las más recientes tienen más peso y no muestra como pendiente algo que se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que la guía puede incluir reuniones anteriores a tu incorporación.

Las guías de trabajo no leen notas personales ni información de la Machine de otra persona. El texto solo lo ves tú: no se incluye al delegar una tarea y no se puede enviar para que alguien lo revise. Si no hay notas, no aparecen esas líneas.

La guía utiliza la información que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio de la web de esa empresa.

También hace una búsqueda breve en la web sobre su nombre y empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia sesión de ChatGPT o Claude, que consume parte del uso de ese plan. Si usas una clave de API de OpenAI u otro modelo y no tienes un proveedor configurado, no se busca nada. Para desactivar solo la búsqueda con tu sesión, configura `meeting_prep_signin_search` como `false` en `config.json`.

En la búsqueda solo se comparten su nombre público, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace y nadie comprueba la información: ábrelo antes de fiarte de lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que has aceptado puede tener una guía antes de que hayáis intercambiado una palabra: a qué se dedica su empresa, qué implica para ti y, si se sabe, quiénes son. Si solo tienes un nombre de pila, conserva los resultados de la búsqueda únicamente si apuntan a una sola persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se consulta ni se busca nada.

Las reuniones periódicas solo reciben una guía si ha habido novedades desde la última: un mensaje, notas o una promesa. La guía indica qué ha cambiado, no lo que decía la anterior. Se crea cuando termina la reunión anterior y, como máximo, para dos reuniones periódicas al día.

Las reuniones solo con tu equipo reciben una guía únicamente si las notas anteriores de la misma serie, o del mismo título y con alguien en común, incluyen algo pendiente para ti: un paso que te corresponde, una pregunta para ti, una decisión que aún tienes que tomar o una promesa que hiciste. Los pasos que solo deben hacer tus compañeros no generan una guía. No busca información sobre tus compañeros y, si puede, la guía llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que has rechazado no generan tareas. Si se cambia la hora de una reunión, su tarea se mantiene y pasa a la nueva hora. Si descartas una tarea, no vuelve a aparecer; la de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de una guía, se vuelve a redactar una vez con la nueva información, siempre que la reunión siga pendiente. Se conservan el título, las fuentes y el lugar en la lista. Las guías que hayas modificado, pospuesto o cerrado no cambian. Tampoco se actualiza la de una reunión que empieza en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**. Puedes abrirla con un toque desde el chat de la reunión.
