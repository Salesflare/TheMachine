---
title: Calendario
area: calendar
summary: La semana que viene, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7157c7ccb8e64e7f
---
## Qué muestra

Tus días desde hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has traspasado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Si una reunión está en dos calendarios, solo aparece una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de pila de esa persona. Nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día, en cada día que abarcan. En Agenda, un viaje aparece primero cada uno de sus días. En Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas cuenta como una sola promesa, marcada con «Con» y el nombre de la otra persona. Si ese día hay una promesa sobre una reunión con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra: **Preparación lista**, **Preparando** mientras The Machine trabaja en ella o **Tarea**. Si parece que una tarea ya está hecha, porque ya has respondido o porque al ejecutarla se ha detectado que estaba hecha, no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras el calendario y muestra arriba una línea que indica desde qué día. Cuando se cargue el [historial](history.md), podrás retroceder aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil aparecen tres días.
- **Mes** muestra el mes entero. En el ordenador aparecen hasta tres elementos por día. En el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, permiten avanzar o retroceder por las semanas o los meses. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno junto a otro y se pueden leer. El resto se muestran como **+N**. Al pulsarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo, dónde y quién. Las personas que conoce tu Graph, y las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no indica el nombre de alguien, se muestra el nombre que tiene en tu Graph o, si no lo hay, su dirección.

Si una reunión tiene una tarea, al hacer clic en la fila se abre la reunión. Al pulsar su etiqueta (**Tarea**, **Preparación lista**), se abre la tarea. En el móvil, abre la reunión y toca la tarea que aparece debajo de **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**), en el menú **⋮** de la parte superior derecha, abre el evento allí. Consultarlo no cambia nada.

Si se ha reservado una sala para una reunión, aparece en el campo del lugar, nunca como persona ni en tu Graph.

Los enlaces a reuniones aparecen con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza al lugar donde está guardado. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan cuando sus fechas coinciden o cuando una termina justo cuando empieza la siguiente.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con el horario, la dirección, el código de reserva y el asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento por cada ocasión, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces un segundo pedido para el mismo evento, se añade al existente. Los eventos reservados desde tu buzón de trabajo son de trabajo; los demás son personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si todavía falta para el viaje, tu Machine indica lo que falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no tienes ningún transporte reservado del aeropuerto al hotel. Estas líneas aparecen atenuadas y con la etiqueta **Sin reserva**. Si el viaje no tiene alojamiento, no se muestra nada sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha generado una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si cambia una reserva, se actualiza su línea. Si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si no es así, como puede ocurrir con un correo reenviado o una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de pocos en pocos, y espera si estás cerca del límite de uso. Cuando se carga el [historial](history.md), tu Machine también lee en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está plegada y muestra cuánto dura. **Mostrar** la despliega.

Si no se cargan, el sistema vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, pulsa **Reintentar**.

Cada parte tiene sus propias opciones: **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda en ella. En las reuniones que puedes cambiar, pulsa **Notas**, debajo del formulario, para abrirlas.

Si conectas [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con la etiqueta **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido. Si están las dos, se muestran ambas.

También pueden añadirse notas al evento de calendario de la reunión, después de que empiece, o recibirse por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de ellas si hay próximos pasos claros. Si las mismas notas llegan por dos vías, se crea una sola tarea y la reunión aparece como origen: «Origen: notas de» la reunión.

Las promesas que hacen en una reunión en tu nombre también cuentan, incluso si aparecen en notas que te reenvía un compañero. Hay dos casos que requieren confirmación: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar un precio o hacer un pago, y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, con la etiqueta **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas pendientes, con quién se encarga de cada una, en el idioma de la reunión. También pueden incluir una o dos secciones propias de ese tipo de reunión, como las objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no hay, las notas de la aplicación, quiénes estaban invitados según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya reconocido mal se escriben como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a quienes hablan sin identificarse cuando está claro quiénes son. Si en la reunión se menciona el cargo o la organización de alguien, aparece en **Personas** y tu Graph lo aprende.

**Contrastado con la presentación** muestra los números, nombres o datos mencionados en la reunión que no coinciden con un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión con tu modelo en segundo plano más económico y dentro de tus límites de uso. Mientras se redactan las notas, la reunión muestra **Escribiendo notas…**. Si no se han podido crear, aparece **Reintentar**.

También puedes pedírselo a The Machine. Pídeselo en una tarea, por ejemplo: «Añade esta transcripción a la reunión de equipo de hoy». La transcripción se añade a Transcripción y el resumen, a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas para identificar los seguimientos de la reunión. Son de trabajo o personales según la reunión, y solo se comparten con tu equipo si la reunión también se comparte con él.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla propia. Pulsa **Atrás** en la parte superior izquierda o el botón Atrás del móvil para volver a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** añade uno (en el móvil está dentro de **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento sin invitados de ese calendario para cambiarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que has usado antes y tus organizaciones, y después direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envía a la búsqueda el texto que escribas. Elige una sugerencia o conserva tu propio texto.

Con una Machine autoalojada, también puedes elegir tu propio servicio Photon para buscar direcciones o desactivarlo: `place_search` en `config.json`.

**Invitar** permite añadir personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Encima del botón se muestra quién recibirá una invitación y el botón indica cuántas personas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede ofrecerte un cambio, como añadir una recogida. Muestra exactamente qué cambiará y solo se aplica si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes un calendario conectado, **Conecta tu calendario** abre Conexiones, donde puedes conectar [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que des tu visto bueno.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si coincide con algo nuevo mientras la tarea sigue abierta, se añade a ella. Cuando la tarea está hecha o descartada, solo vuelve a aparecer si se crea o cambia una reunión más adelante.

Los eventos de todo el día, marcados como libre o provisionales nunca cuentan, y cada conflicto se muestra una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de ausencia de Google. Un bloque propio que contiene otras reuniones, como un día en la oficina, tampoco cuenta: solo pueden entrar en conflicto las reuniones que haya dentro. En cambio, un bloque sin otras personas ni reuniones, como un vuelo, sí puede entrar en conflicto con un evento que tenga otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué coincide: primero los dos primeros eventos y después cuántos más hay. Una tarea en la que no hayas hecho nada se cierra automáticamente si el conflicto ya aparece en otra tarea o si al final no había ningún conflicto.

## Preparación de tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar la reunión**. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información sobre su trayectoria cuando se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, cuando sea importante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas, con la reunión o el mensaje de origen en cada línea.
- **Promesas pendientes:** lo que tú o esas personas aún tenéis pendiente, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o traer:** qué hay que decidir o llevar, y qué es probable que les interese.

La tarea aparece por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está pensada para leerla y marcarla como **Hecho** cuando la hayas leído. Si alguna promesa o pregunta requiere una acción, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes. The Machine te responderá o incorporará tu nota al resumen, por ejemplo, en **Decidir o traer**, y aprenderá de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una versión preliminar que está desactivada hasta que actives `meeting_practice` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Al activarla, si un resumen de trabajo incluye información anterior y hay algo que decidir, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, revisa el texto y toca **Responder**. Una simulación te hará hasta tres preguntas basadas en el resumen y tus respuestas. No sabe lo que piensa nadie. Si tienes una voz local disponible, puede leer las preguntas en voz alta después de que uses el micrófono.

Si acabas de enviar un correo sobre una reunión, es probable que ya tenga una tarea y no reciba un resumen. En ese caso, **Practica esta reunión** aparece en la tarea hasta que empiece la reunión y utiliza la información de la tarea y sus mensajes.

Si has configurado [Hablar en vivo](talk-live.md), elige **Practicar por voz** para ensayar en voz alta. La parte simulada habla primero y responde a lo que dices durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. No se guarda nada de lo que digas en el chat de la tarea.

Después de una respuesta, elige **Recibir comentarios** para recibir una oportunidad que no aprovechaste y una respuesta mejor, si el resumen contiene información suficiente. La práctica usa la configuración de modelo y entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Cierra la práctica para descartarla. Usa el chat normal para guardar los cambios que quieras conservar.

Las reuniones anteriores cuentan si en ambas participa alguien ajeno a tu empresa, sin importar cómo se llamaran ni qué dirección usara esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no hay, lee la transcripción o las notas del evento del calendario. Las más recientes tienen más peso y no se muestran como pendientes las cosas que ya se resolvieron después.

También cuentan las notas y los mensajes de [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Los resúmenes de trabajo no leen notas personales ni información de la Machine de otra persona. El texto se queda contigo: no se incluye al traspasar una tarea ni se puede enviar para que otra persona lo revise. Si no hay notas, esas líneas no aparecen.

El resumen utiliza la información que ya está en tu Machine. Para la primera reunión con alguien de una empresa, también consulta la página principal de la web de esa empresa.

También busca brevemente en la web el nombre de la persona y su empresa. Para hacerlo, utiliza tu propia cuenta de ChatGPT o Claude y consume una pequeña parte de ese plan. Si has configurado un proveedor de búsqueda en OpenClaw, utiliza ese proveedor. Si tienes una clave de API de OpenAI u otro modelo y no has configurado un proveedor, no se realiza ninguna búsqueda. Para desactivar solo la búsqueda con tu cuenta, cambia `meeting_prep_signin_search` a `false` en `config.json`.

La búsqueda solo recibe el nombre público de la persona, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace, pero nadie verifica la información. Ábrelo antes de confiar en lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una reunión que acabas de aceptar puede tener un resumen antes de que hayas intercambiado una sola palabra: a qué se dedica su empresa, qué significa para ti y, si se sabe, quién es la persona. Si solo se conoce su nombre de pila, solo conserva los resultados de búsqueda si apuntan a una única persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se consulta ni se busca nada.

Las reuniones recurrentes solo reciben un resumen cuando hay algo nuevo desde la última vez: un mensaje, notas o una promesa. El resumen indica lo nuevo, no lo que decía el resumen anterior. Aparece cuando termina la reunión anterior y se generan resúmenes para un máximo de dos reuniones recurrentes al día.

Las reuniones solo con tu equipo reciben un resumen si las notas anteriores de la misma serie, o del mismo título cuando aparezca alguien del equipo, dejan algo pendiente para ti: una tarea tuya, una pregunta para ti, una decisión por tomar o una promesa que hayas hecho. Las tareas que solo deban hacer tus compañeros no generan un resumen. No se buscan datos sobre tus compañeros y el resumen aparece, cuando es posible, la misma mañana de la reunión.

Si no hay nada útil que añadir, no se crea ninguna tarea. Las reuniones personales o rechazadas no generan tareas. Si se cambia la hora de una reunión, se conserva la tarea y se actualiza su hora. Una tarea descartada no vuelve a aparecer y la tarea de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido del resumen, los resúmenes de las reuniones futuras que sigan abiertos se redactan de nuevo, una sola vez, con la información actualizada. El título, las fuentes y el lugar que ocupan en la lista no cambian. Los resúmenes que hayas modificado, pospuesto o cerrado se mantienen como están. También se mantiene sin cambios el de una reunión que empiece en los próximos minutos.

Los detalles de la reunión muestran su tarea debajo de **Tarea**. Tócala para abrir su chat.
