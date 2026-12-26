---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 0b2ec3feb5d3bd0e
---
## Qué muestra

Tus días desde hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas que vuelven ese día,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Una reunión que aparece en dos calendarios solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con su nombre de pila; nunca generan una tarea. Los eventos de todo el día y de varios días aparecen como eventos de todo el día en cada día que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada como «Con» y el nombre de la otra persona. Si hay una promesa sobre una reunión de ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, la fila la muestra como **Preparación lista**, **Preparando** mientras The Machine trabaja en ella, o **Tarea**. Las tareas que parecen terminadas, porque ya has respondido o porque la última ejecución las encontró hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes, o hacia arriba para ver los anteriores. También puedes usar **Mostrar días anteriores**. Se remonta hasta una semana antes de que conectaras el calendario e indica arriba desde qué día. Cuando se haya cargado el [historial](history.md), se remontará aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil aparecen tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestran los elementos de ese día.

**Hoy**, ‹ y ›, en la parte superior, te permiten avanzar o retroceder por las semanas o los meses. La vista que elijas se guarda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en el horario aparecen uno al lado del otro y siguen siendo legibles. El resto se agrupa como **+N**. Al seleccionarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, verás sus detalles: cuándo, dónde y quién. Las personas que conoce tu Graph, y las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si en la invitación no aparece el nombre de alguien, se muestra el nombre que tiene esa persona en tu Graph o, si no lo hay, su dirección.

En una reunión con una tarea, la fila abre la reunión y la etiqueta (**Tarea**, **Preparación lista**) abre la tarea. En el móvil, abre la reunión y toca su tarea debajo de **Tarea**.

La opción **Abrir en Google Calendar** (o **Abrir en Outlook**) del menú **⋮**, arriba a la derecha, abre el evento en ese servicio. Consultarlo no cambia nada.

Si se ha reservado una sala para una reunión, aparece debajo de «Dónde», nunca como persona ni en tu Graph.

El enlace a una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen debajo de **Archivos** y enlazan a su ubicación. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque procedan de distintos buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan cuando sus fechas se solapan o una empieza cuando termina la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados desde tu buzón de trabajo se marcan como Trabajo; los demás, como Personal. Las entradas para algo que tiene lugar durante un viaje se añaden al viaje.

Si aún queda tiempo para un viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches**, o que no hay nada reservado para ir del aeropuerto al hotel. Esos avisos aparecen atenuados y marcados como **Sin reserva**. Si el viaje no tiene ningún alojamiento, no se muestra ningún aviso sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza su línea. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otras personas, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los datos en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si es un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca del límite de uso. Cuando se haya cargado el [historial](history.md), tu Machine leerá en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión se dividen en dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge lo que se dijo, palabra por palabra. Aparece plegada, junto con su duración. Toca **Mostrar** para abrirla.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene su propia opción **Añadir notas** o **Añadir transcripción**, **Subir archivo** para cargar un archivo Markdown o de texto, **Editar** y **Quitar**. Toca dos veces para quitarlo. El contenido de una parte no se mezcla con la otra. En una reunión que puedas cambiar, la opción **Notas**, debajo del formulario, las abre.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, marcadas como **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. No sustituyen nunca lo que hayas añadido: si están las dos, se muestran ambas.

También puedes añadir notas en el evento de calendario de la propia reunión, después de que empiece, o enviarlas por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si hay próximos pasos claros. Si llegan las mismas notas por dos vías, se crea una sola tarea y la reunión figura como origen: «Origen: notas de» la reunión.

Las promesas que hacen por ti en una reunión también cuentan, incluso si aparecen en notas que te reenvía un compañero. Primero se comprueban dos cosas: si alguien con quien nunca has tratado dice que aceptaste trabajar gratis, un precio más bajo o un pago; y si te piden que envíes algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine escribe sus propias notas automáticamente, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, decisiones y tareas pendientes con la persona responsable, en el idioma de la reunión, además de uno o dos apartados que dependen del tipo de reunión, como las objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no está disponible, las notas de la aplicación; también consulta quiénes recibieron la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya reconocido mal se escriben como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a quienes no lo tengan cuando está claro quiénes son. Los cargos u organizaciones que se mencionan durante la reunión aparecen en **Personas** y se añaden a tu Graph.

**Contrastado con la presentación** enumera cifras, nombres o datos que se mencionaron en la reunión y que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y los documentos tuyos que encajen, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de fondo más económico y dentro de tus límites de uso. Mientras escribe, la reunión muestra **Escribiendo notas…**. Si no ha podido hacerlo, aparece **Reintentar**.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «Añade esta transcripción a la reunión de hoy sobre planificación». La transcripción se añade a Transcripción y el resumen, a Notas. Las reuniones con notas añadidas por The Machine muestran **Notas** o **Transcripción** en el Calendario.

The Machine lee ambas para encontrar las tareas de seguimiento de la reunión. Son de Trabajo o Personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles dondequiera que la encuentres: en una cronología, en los resultados de una búsqueda de mensajes o como origen de una tarea. La opción **Invitación original**, en el menú **⋮** de arriba a la derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla aparte: toca **Atrás** arriba a la izquierda o usa el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu calendario de Google. Outlook y otros calendarios solo se pueden consultar. **Nuevo evento** añade uno. En el móvil, está en **+**, en la barra superior. Elige el calendario, un título y la hora. Haz clic en un evento de ese calendario sin invitados para cambiarlo o **Eliminar**. Toca dos veces para eliminarlo.

Al escribir en «Dónde», se sugieren lugares que has usado antes y tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscar direcciones. Elige una sugerencia o conserva el texto que has escrito.

Si tienes una Machine autoalojada, también puedes elegir tu propio servicio Photon para buscar direcciones o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Encima del botón aparece quién recibirá una invitación y el botón indica cuántas personas son: **Añadir e invitar a 2**. Google envía las invitaciones al tocarlo, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede ofrecerte cambiar algo, como añadir una recogida. Muestra exactamente qué cambiaría y solo lo hace si tocas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no has conectado un calendario, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar un mensaje breve para cambiarlo u ofrecerse a rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece otra coincidencia mientras la tarea sigue abierta, se añade a ella. Cuando la tarea se completa o se descarta, solo vuelve a aparecer si más adelante se crea o modifica una reunión.

Los eventos de todo el día, los eventos con disponibilidad libre y los provisionales no cuentan, y cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Un bloque creado por ti que incluye otras reuniones, como un día de oficina, tampoco cuenta: solo las reuniones que contiene pueden entrar en conflicto. En cambio, un bloque sin otras personas ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que incluya a otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, para que tu equipo nunca vea el evento personal. Solo tú ves con qué coincide: primero las dos coincidencias y luego cuántas más hay. Una tarea en la que no hayas hecho nada se cierra automáticamente si su conflicto ya está incluido en otra tarea o si resulta que no había conflicto.

## Prepárate para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información de su trayectoria cuando se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, cuando sea relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas, con un enlace a la reunión o el mensaje de donde procede cada punto.
- **Promesas pendientes:** lo que aún os debéis, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que resolver o llevar, y qué les interesará probablemente.

Si más adelante llegan mensajes nuevos sobre la reunión, lo que dicen aparece arriba como **Cambios desde entonces:** y el resto del resumen se mantiene.

La tarea llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está ahí para que la leas. Cuando lo hagas, marca **Hecho**. Las promesas o preguntas que requieran una acción tienen su propia tarea.

Pregúntale sobre la reunión en su chat o añade lo que sabes. The Machine te responde o incorpora tu nota al resumen, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una vista previa inicial, desactivada hasta que `meeting_practice` la active en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando esté activada, elige **Practica esta reunión** si un resumen de Trabajo incluye historial y algo que debas resolver. Si quieres, añade un objetivo. Escribe o usa el micrófono, revisa el texto y toca **Responder**. Una simulación te hace hasta tres preguntas basadas en el resumen y tus respuestas. No sabe lo que piensa nadie. Si tienes una voz local disponible, puede leer las preguntas en voz alta después de que uses el micrófono.

Si acabas de enviar un correo sobre una reunión, es posible que ya haya una tarea y que no se cree ningún resumen. En ese caso, **Practica esta reunión** aparece en la tarea hasta que empiece la reunión y utiliza la información de la tarea y sus mensajes.

Cuando hayas configurado [Hablar en vivo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. La otra parte de la simulación habla primero y responde a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. No se guarda nada de lo que digas en el chat de la tarea.

Después de una respuesta, elige **Recibir comentarios** para ver una oportunidad que se te haya escapado y una respuesta mejor, si el resumen permite sugerirla. La práctica utiliza tu modelo y los ajustes de entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat normal para guardar los cambios que quieras conservar.

Las reuniones anteriores cuentan si hay alguien externo en ambas, sin importar el nombre de la reunión ni la dirección que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te ha enviado por correo; si no hay, consulta la transcripción o las notas del evento de calendario. Las más recientes tienen más peso y los puntos que se resolvieron después no aparecen como pendientes.

También cuentan las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Un resumen de Trabajo no lee notas personales ni información de la Machine de otra persona. El texto es solo para ti: no se comparte al delegar una tarea ni se puede enviar para revisión. Si no hay notas, esos apartados no aparecen.

Utiliza la información que ya hay en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio de su sitio web.

Además, hace una búsqueda breve en la web sobre su nombre y su empresa. Utiliza tu inicio de sesión de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si has configurado un proveedor de búsqueda en OpenClaw, utiliza ese proveedor. Si usas una clave de la API de OpenAI u otro modelo y no has configurado un proveedor, no se realiza ninguna búsqueda. Para desactivar solo la búsqueda con inicio de sesión, configura `meeting_prep_signin_search` como `false` en `config.json`.

En la búsqueda solo se envían su nombre público, el nombre de la empresa y el sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y nadie lo comprueba: ábrelo antes de confiar en la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayáis hablado: a qué se dedica su empresa, qué significa para ti y, cuando se sepa, quién es esa persona. Si solo tienes su nombre de pila, solo conserva los resultados de la búsqueda si apuntan a una única persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se busca ninguna información.

Las reuniones periódicas solo reciben un resumen si hay novedades desde la última vez: un mensaje, notas o una promesa. El resumen indica qué hay de nuevo, no repite el anterior. Llega después de que termine la reunión anterior, con un máximo de dos reuniones periódicas al día.

Las reuniones solo con tu equipo reciben un resumen únicamente si las notas anteriores de la misma serie, o del mismo título con alguien en común, dejan algo pendiente para ti: una tarea tuya, una pregunta para ti, una decisión que aún debas tomar o una promesa que hayas hecho. Las tareas que solo deban hacer tus compañeros no generan un resumen. No busca información sobre tus compañeros y, cuando puede, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si una reunión cambia de horario, conserva su tarea. Una tarea descartada no vuelve a aparecer y la de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de un resumen, los resúmenes de las reuniones futuras que sigan abiertos se vuelven a redactar una vez con la información nueva. Conservan el título, las fuentes y el lugar en la lista. Los que hayas modificado, pospuesto o cerrado no cambian. Tampoco cambia el de una reunión que empiece dentro de unos minutos.

Los detalles de la reunión muestran su tarea debajo de **Tarea**, a un toque de su chat.
