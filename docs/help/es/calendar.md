---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
translated: e84b8d21f2bf83d6
---
## Qué muestra

Tus días desde hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de tus correos de reservas y entradas.

Una reunión que aparece en dos calendarios solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de esa persona, y nunca generan tareas. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que ocupan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado con otra persona es una sola promesa, marcada con «Con» y su nombre. Si ese día hay una promesa sobre una reunión con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra: **Preparación lista**, **Preparando** mientras The Machine trabaja en ella o **Tarea**. Una tarea que parece hecha (porque ya has respondido o porque la ejecución la marcó como hecha) no aparece como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes y hacia arriba (o pulsa **Mostrar días anteriores**) para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario; una línea en la parte superior indica desde qué día. Cuando se haya cargado su [historial](history.md), llega hasta aproximadamente un año atrás. Tu calendario se lee con 30 días de antelación. Los días posteriores se leen al abrirlos, en cualquier vista. Si entonces no se puede leer un calendario, su nombre aparece junto a **Reintentar**.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos al día; en el móvil, puntos. Toca un día para ver su lista.

**Hoy**, ‹ y › en la parte superior permiten pasar de una semana o un mes a otro. La vista que elijas se recuerda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en hora aparecen uno al lado del otro y se pueden leer. El resto aparecen como **+N**. Pulsa para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes modificar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, verás sus detalles: cuándo y dónde es, y quién asiste. Las personas que conoce tu Graph, así como las organizaciones y los proyectos de la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de una persona, se muestra el nombre que tiene en tu Graph o, si no lo hay, su dirección.

Si una reunión tiene una tarea, al hacer clic en la fila se abre la reunión y al pulsar su etiqueta (**Tarea**, **Preparación lista**) se abre la tarea. En el móvil, abre la reunión y toca la tarea en **Tarea**.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha la abre en ese servicio. Consultarla no cambia nada.

La sala reservada para una reunión aparece debajo de dónde se celebra, nunca como una persona ni en tu Graph.

El enlace de una reunión aparece con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**. Cada uno enlaza a su ubicación. Tu Machine solo conserva el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes en tu correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un viaje, sin importar de cuál de tus buzones procedan: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan si sus fechas coinciden o si una empieza cuando termina la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva por orden, con sus horarios, dirección, código de reserva y asiento.

Las entradas para conciertos, partidos, festivales o conferencias crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces un segundo pedido para el mismo evento, se añade al que ya existe. Si la entrada se reservó desde tu buzón del trabajo, el evento es Trabajo; de lo contrario, es Personal. Las entradas para eventos que tengan lugar durante un viaje se añaden al viaje.

Si aún no ha llegado la fecha de un viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches**, o que no hay ninguna reserva para ir del aeropuerto al hotel. Esos avisos aparecen atenuados y con la etiqueta **Sin reserva**. Si un viaje no tiene ningún alojamiento, en su página solo aparece **No se encontró alojamiento en tu correo**, ya que quizá te alojes en casa de amistades.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo generó una tarea, por ejemplo, para pagar las entradas, **Abrir la tarea** la muestra.
- Si cambias una reserva, se actualiza su línea. Si la cancelas, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otras personas, como el vuelo de un compañero de trabajo que te han reenviado, no aparecen en tus viajes.

### Tu próximo viaje, encima de tus tareas

Esta función sigue en pruebas y está desactivada. En una Machine autoalojada, `trip_line` en `config.json` la activa.

Desde una semana antes del viaje y hasta que termine, aparece una línea encima de tus tareas con las fechas y, después, el vuelo, tren, autobús o ferry de hoy o de mañana, con su horario y asiento. Si un correo cambia un horario, la línea muestra el nuevo y el anterior durante dos días.

Si tienes alojamiento algunas noches, pero otras no, la línea aparece con dos semanas de antelación y cuenta las noches que faltan, por ejemplo, **1 noche sin alojamiento**. La franja del calendario también muestra ese recuento.

Con esta línea activada, la página del viaje también muestra las reservas canceladas:

- Una reserva cancelada permanece en la página, atenuada, como **Cancelado: …**, mientras el resto del viaje sigue adelante.
- El [reembolso](promises.md#refunds) prometido por una reserva aparece en su línea: cuándo se espera, si se ha retrasado o si ha llegado. Si se retrasa, se crea una tarea que indica el viaje. **Abrir la tarea** la abre.

Toca la línea para abrir el viaje. **×** la oculta para ese viaje en todos tus dispositivos. No es una tarea y nunca envía una notificación.

### Cómo se leen las reservas

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si alguna no lo hace, como un correo reenviado o de una página de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en pocos, y espera si estás cerca del límite de uso. Los correos de reservas del año de [historial](history.md) que conserva tu Machine se leen en segundo plano cuando ese historial está listo.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio aparece plegada con su duración. Pulsa **Mostrar** para abrirla.

Si no se cargan, se vuelven a intentar cargar automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para añadir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda en ella. En una reunión que puedas modificar, pulsa **Notas** debajo del formulario para abrirlas.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), las notas aparecerán en Notas y la transcripción, en Transcripción. Verás las etiquetas **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que hayas añadido: si están las dos versiones, se muestran ambas.

También puedes añadir notas al evento de calendario de la propia reunión, una vez empezada, o recibirlas por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de notas que indiquen claramente qué hay que hacer. Si recibe las mismas notas de dos formas, crea una sola tarea y usa la reunión como origen: «Origen: notas de» la reunión.

Las promesas que se hagan en una reunión en tu nombre también cuentan, incluidas las de notas que te reenvíe un compañero. Primero se comprueban dos cosas: que alguien con quien nunca has tratado diga que aceptaste trabajar gratis, bajar un precio o hacer un pago, y que alguien pida enviar cosas a una dirección que nunca has usado.

Cuando recibe las notas o la transcripción de una reunión, The Machine redacta sus propias notas, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas con la persona responsable, en el idioma de la reunión, además de una o dos secciones propias de ese tipo de reunión, como las objeciones en una llamada de ventas. Para identificar bien los nombres y cargos, lee la transcripción (o las notas de la aplicación, si no hay transcripción), quiénes fueron invitados según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya reconocido mal se escriben tal como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo pone nombre a quienes no se identifican cuando está claro quiénes son. Si en la reunión se menciona el cargo o la organización de alguien, aparece en **Personas** y se añade a tu Graph.

**Contrastado con la presentación** muestra cifras, nombres o datos de la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con el modelo económico de segundo plano, dentro de tus límites de uso. Mientras redacta, aparece **Escribiendo notas…** en la reunión. Si no lo ha conseguido, puedes pulsar **Reintentar**.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de hoy sobre el tablero». La transcripción se añade a Transcripción y el resumen, a Notas. En el calendario, las reuniones con notas o transcripciones muestran **Notas** o **Transcripción**.

The Machine usa ambas para identificar las tareas pendientes de la reunión. Son de Trabajo o Personal, igual que la reunión, y solo van a tu equipo si la reunión también es de tu equipo.

Los detalles de una reunión se muestran dondequiera que la encuentres: en una cronología, en una búsqueda de mensajes o como origen de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil, se abre en una pantalla propia: pulsa **Atrás** en la parte superior izquierda o el botón Atrás del móvil para volver a donde estabas.

### Conversaciones fuera de una reunión

Una grabación de tu reloj, móvil u ordenador que no coincida con ninguna reunión aparece el día y a la hora en que empezó, en una línea fina y atenuada con su título. No ocupa espacio ni te marca como ocupado, y no cuenta en el total del día. En la cuadrícula mensual no aparece. Solo tú puedes ver estas grabaciones, también cuando compartes un calendario.

Si hay más de tres en un día, aparecen en una sola línea, como **12 conversaciones**. Tócala para verlas todas.

Toca una para abrir sus notas, con **Transcripción** plegada debajo. **Eliminar**, en el menú **⋮**, borra las notas y la transcripción, además de cualquier contenido que las cite. Te pide confirmación una vez. Si encuentras una grabación en una búsqueda, se abre de la misma forma.

## Añadir o cambiar un evento

Solo puedes modificar desde aquí tu calendario de Google si has iniciado sesión con una cuenta que permita escribir. Las cuentas que configura The Machine solo permiten leer, así que tienes que modificar los eventos directamente en Google Calendar. [Qué permite hacer cada cuenta](google-calendar.md#what-it-can-do). Outlook y los demás calendarios solo se muestran.

Si has iniciado sesión con una cuenta que permite escribir, **Nuevo evento** lo añade (en el móvil, está dentro de **+** en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario que no tenga invitados para modificarlo o **Eliminar** (toca dos veces).

Al escribir en **Dónde**, aparecen sugerencias: primero los sitios que ya has usado y tus organizaciones, y luego direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribas para buscarlas. Elige una sugerencia o deja tu propio texto.

Si usas una Machine autoalojada, también puedes elegir tu propio buscador de direcciones de Photon o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Solo está disponible en tu propio calendario. Los invitados aparecen encima del botón, que indica quiénes son o cuántos hay: **Añadir e invitar a Kim** o **Añadir e invitar a 2**. Google envía las invitaciones al tocar el botón, no antes. Si no hay invitados, no se invita a nadie ni se envía ninguna actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué cambiará y solo se hace si pulsas **Añadir**, **Guardar** o **Eliminar**. En tu propio calendario de Google también puedes [invitar a personas](google-calendar.md#invite-people-from-a-to-do).

Al pulsar **Editar**, puedes cambiar primero el título, el día, la hora, el lugar o las notas. Si es un evento nuevo, también puedes elegir en qué calendario añadirlo. Se añadirá lo que aparezca en pantalla cuando lo confirmes. Si solo indicas la hora de inicio, el evento dura una hora. Si cierras sin añadirlo, la tarea indica **Editado, no añadido**. Ábrela de nuevo para ver los cambios.

**Invitar** en el mismo formulario añade personas, igual que en la página Calendario: para un evento nuevo y para uno que organizas y aún no tiene invitados. Toca × para quitar a alguien. Si un calendario no puede enviar invitaciones, te lo indica y no añade a esas personas.

En un evento Personal, te propone hasta dos personas a las que sueles invitar, como **Invitar a Kim**: tu pareja, si le has dicho a tu Machine quién es, y la persona a la que más hayas invitado durante el último año. No se envía nada hasta que toques **Añadir e invitar a Kim**.

¿Todavía no tienes reuniones? Si no has conectado ningún calendario, **Conecta tu calendario** abre Conexiones: conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Días de escuela

Cuando un correo del colegio, la guardería, un club o un campamento dice que no hay clase, que cierran antes o que tu hijo tiene una excursión, un partido o una actuación, tu Machine puede anotar el día. También lee esos correos cuando te los reenvía tu pareja. El día aparece aquí en el calendario, como «Colegio cerrado» o «Excursión a Willow Farm». El resumen de la mañana incluye los días de hoy y mañana.

Se crea una tarea si un día sin clase coincide con uno de tus días de trabajo o si hay algo que hacer ese día: recoger a tu hijo antes, llevar algo, firmar o pagar. Llega dos semanas antes, nunca más de una vez y no se crea si ya se generó otra tarea a partir de ese correo.

Si el mismo día aparece en varios correos, solo se muestra una vez. Si un correo posterior cambia la fecha o cancela el día, el calendario se actualiza y se cierra automáticamente cualquier tarea que no hayas hecho. Si tu Machine sabe en qué clase está tu hijo porque se lo has dicho, omite las demás clases. Si no lo sabe, el día indica la clase que menciona el correo. Nunca adivina de qué hijo se trata.

Haz clic en un día para leer el correo. Siempre es Personal y nunca se comparte con tu equipo. Estos días nunca se añaden automáticamente a tu calendario de Google ni de Outlook.

Esta función sigue en pruebas y está desactivada. En una Machine autoalojada, `school_days` en `config.json` la activa. Se leen como máximo cinco correos al día con el [modelo](model.md) que usas para Trabajo o, con IA incluida, con el modelo más potente, hasta que se consume el 80 % del uso mensual. No se ejecuta con un modelo pequeño.

## Planes de tus chats

Esta función sigue en pruebas y está desactivada. En una Machine autoalojada, `chat_plans` en `config.json` la activa.

Cuando acordáis en un chat hacer algo un día concreto, como «el sábado a las 2 en casa» y «¡sí!», tu Machine puede crear una tarea y ofrecerte añadirla a tu Google Calendar. Muestra el día con palabras, como «martes, 12 de enero», junto al mensaje del que procede. **Añadir al calendario** la añade. No se añade nada hasta que lo toques y no se invita a nadie a menos que lo añadas en **Invitar**.

Hace falta que una persona diga que sí y otra haga una pregunta, y una de las dos tienes que ser tú. Todo debe ocurrir en el mismo chat. Un «quizá», una broma o un plan entre otras personas de un grupo no genera nada. Dos planes en un chat generan dos tareas. Cada plan aparece una sola vez y no aparece si ya está en un calendario. Si se cancela o cambia de fecha, o lo añades tú, su tarea se cierra. Si ya habías añadido el evento, se queda en tu calendario: cámbialo allí.

Si un mensaje posterior indica o cambia la hora o el lugar, la tarea pendiente se actualiza e incluye una línea que indica de dónde sale el cambio, por ejemplo, «Sam: la 1 estaría bien». Si solo se ha propuesto y aún no has respondido, la línea lo indica. Si dices que no, se retira el cambio.

Si has editado el evento, se mantiene tu versión y un botón te ofrece aplicar la otra, por ejemplo, **Cambiarlo a las 13:00**. Si ya lo has añadido, una nueva tarea te ofrece cambiar ese mismo evento.

Algunas expresiones pueden referirse a dos días: «dentro de 8 días» significa dentro de una semana en alemán, francés y neerlandés. En ese caso, la tarea pregunta qué día acordasteis. Elige uno y aparecerá **Añadir al calendario**.

Si nadie ha dicho cuánto durará, se asigna una hora. Si no hay una hora, ocupa todo el día. No se elige una opción que nadie haya decidido, como «¿el parque o la piscina?». Mientras GPT-6.2 Sol lee tus mensajes, la tarea indica que esa pregunta sigue pendiente. Un emoji en un mensaje puede contar como un sí, pero nunca sirve para elegir entre dos opciones.

Funciona mientras GPT-6.2 Sol lee tus mensajes o con [IA incluida](model.md), usando los [modelos](model.md) que superaron nuestras pruebas. Con IA incluida, se vuelve a leer una vez más cualquier chat que pueda incluir un plan. Esto cuenta para el uso mensual y se detiene cuando se consume el 80 %.

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si hay otro conflicto mientras sigue pendiente, se añade a la misma tarea. Cuando se completa o se descarta, solo vuelve a aparecer si después se crea o modifica una reunión.

Los eventos de todo el día, los que figuran como libres y los provisionales no cuentan. Cada conflicto aparece una sola vez, salvo que desaparezca y vuelva a producirse.

La ubicación de trabajo, el tiempo de concentración y el estado de fuera de la oficina de Google tampoco cuentan. Tampoco cuentan los bloques de tu calendario que incluyen otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que contienen. En cambio, un bloque sin otras personas ni reuniones, como un vuelo, sí entra en conflicto con un evento que tenga otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué evento entra en conflicto: los dos primeros y, después, cuántos más hay. Una tarea que no hayas hecho se cierra automáticamente si cambias, cancelas o rechazas uno de los dos eventos, si el conflicto ya aparece en otra tarea o si en realidad no había conflicto.

## Preparación para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Prepararse para** la reunión. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, con información de su trayectoria si está disponible.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas. Cada línea indica de qué reunión o mensaje procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis cumplir, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que decidir o llevar, y qué es probable que les interese.

Si después llegan mensajes nuevos sobre la reunión, lo que dicen aparece al principio como **Cambios desde entonces:** y el resto del resumen se mantiene.

La tarea llega la mañana de un día laborable: el mismo día de la reunión si es por la tarde; de lo contrario, el día laborable anterior. Está para consultarla: cuando la hayas leído, márcala como **Hecho**. Si incluye una promesa o una pregunta que requiere una acción, tendrá su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sepas: The Machine te responde o integra tu nota en el resumen, por ejemplo, en **Decidir o llevar**, y aprende de ella. El resumen no envía nada.

Las reuniones anteriores cuentan si incluyen a una persona ajena a tu empresa que también esté en la reunión actual, sin importar cómo se llamaran ni qué dirección usara. The Machine lee las notas de tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no hay, lee la transcripción o las notas del evento del calendario. Da más peso a las más recientes y no muestra como pendiente un asunto que se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Un resumen de Trabajo no consulta notas personales ni nada de la Machine de otra persona. Puede que leas el resumen en una pantalla compartida, así que tampoco incluye los correos de tu buzón de trabajo que solo hayan generado tareas Personales, como una pregunta sobre las fotos de una fiesta. El texto se queda contigo: un traspaso nunca lo incluye y no se puede enviar para que lo revisen. Si no hay notas, esas secciones no aparecen.

Usa la información que ya está en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio del sitio web de la empresa.

También hace una búsqueda breve en la web con su nombre y el de su empresa. Usa tu cuenta de ChatGPT o Claude, lo que consume una pequeña parte de tu plan. Si has configurado un proveedor de búsqueda en OpenClaw, usa ese. Con IA incluida, una clave de API de OpenAI o cualquier otro modelo, si no hay un proveedor configurado, no se hace ninguna búsqueda. Para desactivar solo la búsqueda con tu cuenta, configura `meeting_prep_signin_search` como `false` en `config.json`.

En la búsqueda solo se envían el nombre público de la persona, el nombre de la empresa y su sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y nadie lo comprueba: ábrelo antes de dar por buena la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayáis hablado: a qué se dedica su empresa, qué implica para ti y, si se sabe, quién es esa persona. Si solo se conoce el nombre de pila, solo conserva los resultados de búsqueda cuando apunten a una única persona. Si **Buscar contactos de trabajo** está desactivado en Ajustes, Seguridad, no se busca ni se consulta nada.

Una reunión recurrente solo recibe un resumen si hay novedades desde la última vez: un mensaje, notas o una promesa. El resumen indica qué ha cambiado, no lo que decía el anterior. Llega cuando ya ha terminado la reunión anterior y, como máximo, para dos reuniones recurrentes al día.

Las reuniones solo con tu equipo tienen un resumen cuando las notas anteriores de la misma serie (o del mismo título, si apareces en una de ellas) dejan algo pendiente para ti: una tarea tuya, una pregunta para ti, una decisión que aún tienes que tomar o una promesa que has hecho. Las tareas que solo deben cumplir tus compañeros no generan un resumen. No se busca información sobre tus compañeros y, cuando es posible, el resumen llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones Personales y las que hayas rechazado no generan tareas. Si una reunión cambia de hora, su tarea se mantiene para la nueva hora. Una tarea descartada no vuelve a aparecer. Si rechazas o cancelas la reunión, su tarea se cierra automáticamente.

Si una actualización cambia el contenido del resumen, los resúmenes abiertos de reuniones futuras se redactan de nuevo una vez, con la información actualizada. Se conservan el título, las fuentes y la posición en la lista. Un resumen que hayas modificado, pospuesto o cerrado no cambia, ni tampoco el de una reunión que vaya a empezar en los próximos minutos.

Los detalles de la reunión muestran la tarea en **Tarea**, a un toque de su chat.
