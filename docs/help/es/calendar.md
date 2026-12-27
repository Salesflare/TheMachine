---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 5e21b7b7c1096954
---
## Lo que muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas que vuelven ese día,
- seguimientos del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de tus correos de reservas y entradas.

Si una reunión está en dos calendarios, solo aparece una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados y con el nombre de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días aparecen como eventos de todo el día en cada uno de los días que abarcan. En Agenda, cada viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas es una sola promesa, marcada con «Con» y el nombre de la otra persona. Si una promesa está relacionada con una reunión de ese día y con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, la fila muestra su estado: **Preparación lista**, **Preparando** mientras The Machine trabaja en ella o **Tarea**. Las tareas que parecen hechas, porque ya has respondido o porque la ejecución ha detectado que están hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o pulsa **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra arriba una línea que indica desde qué día. Cuando se haya cargado el [historial](history.md), retrocede aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil muestra tres días.
- **Mes** muestra el mes entero. En un ordenador aparecen hasta tres elementos por día; en el móvil, puntos. Toca un día para ver la lista de eventos.

**Hoy**, ‹ y ›, en la parte superior, te permiten avanzar o retroceder por las semanas o los meses. La vista que elijas se guarda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en horario aparecen uno al lado del otro y se pueden leer. Los demás se muestran como **+N**; al pulsarlo, se abre ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o evento, o la reunión. Si no puedes modificar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, verás sus detalles: cuándo, dónde y quiénes asisten. Las personas que conoce tu Graph, así como las organizaciones y los proyectos relacionados con la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, aparece el nombre que tiene en tu Graph o, si no lo hay, su dirección.

Si una reunión tiene una tarea, la fila abre la reunión y su etiqueta (**Tarea**, **Preparación lista**) abre la tarea. En el móvil, abre la reunión y toca la tarea que aparece bajo **Tarea**.

**Abrir en Google Calendar** o **Abrir en Outlook**, en el menú **⋮** de la esquina superior derecha, abre la reunión en ese servicio. Consultarla no cambia nada.

Si se ha reservado una sala para una reunión, aparece en el campo de ubicación. No aparece como persona ni en tu Graph.

El enlace de una reunión muestra el servicio correspondiente, como Zoom, Google Meet o Teams, o bien **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**, cada uno con un enlace a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes en el correo una reserva de vuelo, hotel, alojamiento vacacional, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento del aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque procedan de distintos buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan cuando coinciden en fechas o cuando una empieza justo al terminar la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada ocasión, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo evento. Un evento reservado desde tu buzón de trabajo se marca como Trabajo; en caso contrario, como Personal. Las entradas para algo que tiene lugar durante un viaje se añaden al viaje.

Si todavía falta para el viaje, tu Machine indica qué falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ninguna reserva para ir del aeropuerto al hotel. Estas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si el viaje no incluye ningún alojamiento, no se indica nada sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha generado una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza su línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si te han reenviado el correo o procede de un sitio de reservas pequeño, tu [modelo](model.md) lo lee en segundo plano, de pocos en pocos, y espera si estás cerca del límite de uso. Cuando se carga el [historial](history.md), tu Machine también lee en segundo plano los correos de reservas del año que conserva.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas. **Transcripción** es lo que se dijo, palabra por palabra. Al principio está plegada y muestra cuánto dura; **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propias opciones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). El contenido de una parte no se mezcla con la otra. En una reunión que puedes modificar, **Notas**, debajo del formulario, las abre.

Si conectas [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción, en Transcripción. Se marcan como **De Zoom**, **De Google Meet**, **De Teams**, **De Granola**, **De Fireflies** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos versiones, aparecen ambas.

También pueden añadirse notas al evento de calendario de la propia reunión, una vez que haya empezado, o llegar por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de los siguientes pasos claros. Si las mismas notas llegan por dos vías, se crea una sola tarea, cuya fuente es la reunión: «Fuente: notas de» la reunión.

Las promesas que hacen por ti en una reunión también cuentan, incluso si aparecen en notas que te reenvía un compañero. Se comprueban primero dos cosas: si alguien con quien nunca has tratado dice que aceptaste trabajo gratis, un precio más bajo o un pago, y si alguien te pide que envíes algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un resumen breve, las decisiones y las tareas con la persona responsable, en el idioma de la reunión, además de una o dos secciones que sean útiles para ese tipo de reunión, como objeciones en una llamada de ventas. Para identificar bien los nombres y los cargos, lee la transcripción o, si no está, las notas de la aplicación, quiénes estaban invitados según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya interpretado mal aparecen escritos como los tiene tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo pone nombre a las personas que hablan sin identificarse cuando está claro quiénes son. Los cargos u organizaciones que se mencionan en la reunión aparecen en **Personas**, y tu Graph los aprende.

**Contrastado con la presentación** señala los números, nombres o datos mencionados en la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se ejecuta una vez por reunión, con tu modelo de bajo coste para tareas en segundo plano y dentro de tus límites de uso. Mientras redacta, la reunión muestra **Escribiendo notas…**. Si no ha podido hacerlo, aparece **Reintentar**.

También puedes pedirle a The Machine que las añada. Pídeselo en una tarea, por ejemplo: «Añade esta transcripción a la reunión del consejo de hoy». La transcripción se añade a Transcripción y el resumen, a Notas. Si la reunión las tiene, el Calendario muestra **Notas** o **Transcripción**.

The Machine lee ambas para identificar los seguimientos de la reunión. Son de Trabajo o Personales, como la reunión, y solo se envían a tu equipo si también se envía la reunión.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: en una cronología, en una búsqueda de mensajes o como fuente de una tarea. **Invitación original**, en el menú **⋮** de la esquina superior derecha, muestra la invitación tal como llegó. En el móvil se abre en su propia pantalla: **Atrás**, en la esquina superior izquierda, o el botón Atrás del móvil, te lleva de vuelta a donde estabas.

## Añadir o cambiar un evento

Desde aquí puedes modificar tu propio calendario de Google. Outlook y otros calendarios solo se pueden consultar. **Nuevo evento** añade uno. En el móvil está bajo **+**, en la barra superior. Elige el calendario, un título y la hora. Haz clic en un evento sin invitados de ese calendario para modificarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que has usado antes y tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían las palabras que escribes para buscarlas. Elige un lugar o conserva el texto que has escrito.

Si tienes una Machine autoalojada, también puedes elegir tu propio buscador de direcciones Photon o desactivarlo: `place_search` en `config.json`.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Los invitados aparecen encima del botón, que indica cuántos son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede sugerir un cambio, como añadir una recogida. Muestra exactamente qué va a cambiar y solo lo modifica si pulsas **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes calendario, **Conecta tu calendario** abre Conexiones para que conectes [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o viceversa, The Machine crea una tarea sobre el evento más reciente. Puede redactar una nota breve para cambiarlo o proponerte que lo rechaces. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Si aparece otra coincidencia mientras la tarea sigue abierta, se añade a ella. Cuando la tarea está hecha o se descarta, solo vuelve a aparecer si después se crea o se modifica una reunión.

Los eventos de todo el día, libres o provisionales no cuentan, y cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado de fuera de la oficina de Google. Lo mismo ocurre con los bloques que creas tú y que contienen otras reuniones, como un día de oficina: solo pueden coincidir las reuniones que hay dentro. En cambio, un bloque sin otras personas ni reuniones, como un vuelo, sí puede coincidir con un evento en el que participan otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué coincide: los dos primeros eventos y cuántos más hay. Si no haces nada con una tarea, se cierra automáticamente cuando su conflicto corresponde a otra tarea o cuando se determina que no había conflicto.

## Preparación para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar la reunión**. Es un resumen breve:

- **Quién:** quiénes son, según tu Graph, y algunos datos de su trayectoria, si los conoce.
- **Organización:** a qué se dedica su empresa, a quién ofrece sus servicios y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, preguntado y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes aparecen como fuentes de la tarea.
- **Acordado anteriormente:**, **Desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas. Cada línea indica de qué reunión o mensaje procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis hacer, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que todavía no tiene respuesta.
- **Decidir o llevar:** qué hay que decidir o llevar, y qué probablemente les importe.

Si después llegan mensajes nuevos sobre la reunión, lo que dicen aparece al principio bajo **Desde entonces:** y el resto del resumen se mantiene.

La tarea llega por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está para leerla: cuando la hayas leído, márcala como **Hecho**. Si incluye una promesa o pregunta que requiere una acción, tendrá su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes: The Machine responderá o incorporará tu nota al resumen, por ejemplo, en **Decidir o llevar**, y aprenderá de ella. No se envía nada desde el resumen.

**Practica esta reunión** es una vista previa anticipada y está desactivada hasta que la actives con `meeting_practice` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Cuando está activada, si un resumen de Trabajo incluye información previa y algo que decidir, elige **Practica esta reunión**. Si quieres, añade un objetivo. Escribe o usa el micrófono, revisa el texto y toca **Responder**. La simulación te hará hasta tres preguntas basadas en el resumen y tus respuestas. No sabe lo que piensa nadie. Si hay una voz local disponible, puede leer las preguntas en voz alta después de que uses el micrófono.

Si acabas de enviar un correo sobre una reunión, es posible que ya tenga una tarea y, por tanto, no reciba un resumen. En ese caso, **Practica esta reunión** aparece en la tarea hasta que empiece la reunión y utiliza lo que dicen la tarea y sus mensajes.

Cuando [Hablar en directo](talk-live.md) esté configurado, elige **Practicar por voz** para ensayar en voz alta. La parte simulada habla primero y reacciona a lo que dices, durante un máximo de 10 minutos. Sus intervenciones aparecen como **Simulación**. Si no responde, The Machine te lo indica en unos segundos: elige **Reintentar**. Lo que digas no se guarda en el chat de la tarea.

Después de una respuesta, elige **Recibir comentarios** para ver una oportunidad que has pasado por alto y una respuesta mejor, si el resumen lo permite. La práctica usa tu modelo y la configuración de entrada de voz. No puede aprobar nada, enviar mensajes, hacer promesas ni enseñar a The Machine. Elige **Practicar de nuevo** para otra ronda o cierra la práctica para descartarla. Usa el chat normal para hacer cambios que quieras conservar.

Las reuniones anteriores cuentan si en ambas participa alguien ajeno a tu organización, sea cual sea el nombre de la reunión y la dirección que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te hayan enviado por correo. Si no hay ninguna, lee la transcripción o las notas del evento de calendario. Las más recientes tienen más peso, y no muestra como pendiente algo que ya se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que el resumen puede incluir reuniones anteriores a tu incorporación.

Un resumen de Trabajo no lee notas personales ni contenido de la Machine de otra persona. Puede que lo leas en una pantalla compartida, así que tampoco incluye los correos de tu buzón de trabajo que solo hayan generado tareas Personales, como una pregunta sobre las fotos de una fiesta. El texto se queda contigo: no se incluye en un traspaso ni se puede enviar para su revisión. Si no hay notas, esas líneas no aparecen.

Usa la información que ya hay en tu Machine. Para una primera reunión con alguien de una empresa, también lee la página de inicio del sitio web de la empresa.

Además, hace una búsqueda breve en la web sobre el nombre y la empresa de esa persona. Usa tu propia cuenta de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si has configurado un proveedor de búsqueda en OpenClaw, usa ese proveedor. Si no tienes un proveedor y usas una clave de API de OpenAI u otro modelo, no busca nada. Para desactivar solo la búsqueda con inicio de sesión, establece `meeting_prep_signin_search` en `false` dentro de `config.json`.

En la búsqueda solo se usan el nombre público, el nombre de la empresa y el sitio web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo elige el enlace y nadie lo comprueba: ábrelo antes de fiarte de la información. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un resumen antes de que hayáis intercambiado una palabra: a qué se dedica su empresa, qué implica para ti y, si se sabe, quién es esa persona. Si solo tiene un nombre de pila, solo conserva el resultado de la búsqueda si apunta a una única persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se consulta ni se busca nada.

Una reunión recurrente solo recibe un resumen si hay novedades desde la última vez: un mensaje, notas o una promesa. El resumen indica qué ha cambiado, no lo que decía el anterior. Se genera una vez finalizada la reunión anterior, como máximo para dos reuniones recurrentes al día.

Una reunión solo con tu equipo recibe un resumen únicamente si las notas anteriores de la misma serie, o del mismo título con una de las mismas personas, dejan algo pendiente para ti: un paso que te toca dar, una pregunta dirigida a ti, una decisión pendiente o una promesa que hayas hecho. Los pasos que solo deben hacer tus compañeros no generan un resumen. No busca información sobre tus compañeros y, cuando puede, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que hayas rechazado no generan tareas. Si se cambia la hora de una reunión, se conserva la misma tarea y se actualiza la hora. Una tarea descartada no vuelve a aparecer; la de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de un resumen, los resúmenes abiertos de las reuniones que aún no han tenido lugar se vuelven a redactar una vez, con la información nueva. El título, las fuentes y el lugar en tu lista se mantienen. Los que hayas editado, pospuesto o cerrado no cambian. Tampoco se actualizan los de las reuniones que empiezan en los próximos minutos.

Los detalles de la reunión muestran su tarea bajo **Tarea**, a un toque de su chat.
