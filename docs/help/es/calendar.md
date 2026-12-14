---
title: Calendario
area: calendar
summary: La semana que tienes por delante, en un solo lugar: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 7adc4b04bbed9455
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- revisiones del trabajo que has delegado,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y las entradas que recibes por correo.

Una reunión que aparece en dos calendarios solo se muestra una vez. Los eventos de un calendario que alguien ha compartido contigo aparecen atenuados, con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días se muestran como eventos de todo el día en cada uno de los días que abarcan. En Agenda, un viaje aparece primero en cada uno de sus días; en Semana y Mes, aparece como una sola franja que los abarca, como «Viaje a Lisboa».

Un plan que hacéis juntos es una sola promesa, marcada como «Con» y el nombre de esa persona. Si una promesa trata de una reunión que tienes ese día con esa misma persona, aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra: **Preparación lista**, **Preparando** o **Tarea**. Una tarea que parece hecha (ya has respondido o la ejecución ha detectado que está hecha) no se muestra como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba (o toca **Mostrar días anteriores**) para ver los anteriores. Se remonta a una semana antes de que conectaras el calendario y muestra una línea en la parte superior que indica desde qué día. Cuando se cargue tu [historial](history.md), se remontará aproximadamente a un año.
- **Semana** muestra una cuadrícula, de lunes a domingo. En el móvil se muestran tres días.
- **Mes** muestra el mes completo. En el ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y › en la parte superior sirven para avanzar o retroceder por las semanas o los meses. La vista que elijas se guarda en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en el tiempo aparecen uno al lado del otro para que se sigan leyendo bien. El resto se muestran como **+N**. Tócalo para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o el evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo es, dónde y quién va. Las personas que conoce tu Graph, así como las organizaciones y los proyectos asociados a la reunión, enlazan a sus páginas. Si la invitación no incluye el nombre de alguien, se muestra el nombre que tiene esa persona en tu Graph o, si no lo hay, su dirección.

**Abrir en Google Calendar** (o **Abrir en Outlook**) en el menú **⋮** de la parte superior derecha abre el evento allí. Consultarlo no cambia nada.

Si se ha reservado una sala para una reunión, aparece debajo de dónde, nunca como una persona ni en tu Graph.

El enlace de una reunión se muestra con el nombre del servicio, como Zoom, Google Meet o Teams, o como **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos**, cada uno enlazado a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa vacacional, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto se agrupan en un solo viaje, aunque lleguen a cualquiera de tus buzones: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el viaje de vuelta. Las reservas se agrupan cuando coinciden en algún día o cuando una empieza justo al terminar la otra.

El viaje aparece como una sola franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con sus horarios, dirección, código de reserva y asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si haces otro pedido para el mismo evento, se añade al mismo. Los eventos reservados desde tu buzón de trabajo son de Trabajo; el resto son Personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si aún queda tiempo para el viaje, tu Machine indica qué falta, como **No tienes alojamiento reservado para 2 noches** o que no hay nada reservado para ir del aeropuerto al hotel. Esas líneas aparecen atenuadas y marcadas como **Sin reserva**. Si un viaje no tiene ningún alojamiento, no se muestra información sobre las noches.

- Cada línea indica de quién procede la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si el correo ha generado una tarea, por ejemplo, para pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza su línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o el evento.
- Las reservas de otra persona, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los detalles en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si se trata de un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca de tu límite de uso. Los correos de reservas del año que tu Machine conserva en el [historial](history.md) se leen en segundo plano cuando se carga ese historial.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** recoge palabra por palabra lo que se dijo. Al principio está plegada y muestra cuánto dura; toca **Mostrar** para abrirla.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene su propio botón **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). El contenido de una parte se queda ahí. En una reunión que puedes cambiar, **Notas** debajo del formulario las abre.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, marcadas como **De Zoom**, **De Google Meet**, **De Teams**, **De Granola** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran las dos.

También se pueden añadir notas en el evento de calendario de la propia reunión, después de que haya empezado, o por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine crea tareas a partir de ellas solo si hay próximos pasos claros. Si las mismas notas llegan por dos vías, se crea una sola tarea, cuya fuente es la reunión: «Fuente: notas de» la reunión.

También cuentan las promesas que haces en una reunión, incluso si aparecen en las notas que te reenvía un compañero. Se comprueban primero dos cosas: que alguien con quien nunca has tratado diga que has aceptado trabajar gratis, hacer un descuento o realizar un pago, y que te pidan enviar algo a una dirección que nunca has usado.

Cuando llegan las notas o la transcripción de una reunión, The Machine redacta sus propias notas automáticamente, marcadas como **The Machine, con contexto**. Aparecen junto a las tuyas y las de la aplicación, y nunca las sustituyen.

Incluyen un breve resumen, las decisiones y las tareas pendientes con la persona responsable, en el idioma de la reunión, además de uno o dos apartados que dependen del tipo de reunión, como las objeciones en una llamada de ventas. Para identificar correctamente los nombres y los cargos, lee la transcripción (o, si no hay, las notas de la aplicación), quién recibió la invitación según tu Graph, las reuniones anteriores con esas personas y las promesas pendientes.

Los nombres que la transcripción haya reconocido mal se escriben como aparecen en tu Graph. Si no está segura, lo indica: «Dentrion (probablemente Deltrian)». Solo asigna un nombre a los hablantes sin identificar cuando sabe quiénes son. El cargo o la organización de alguien, si se mencionan en la reunión, aparecen en **Personas** y tu Graph los guarda.

**Contrastado con la presentación** muestra números, nombres o datos mencionados en la reunión que contradicen un archivo compartido. Comprueba los archivos enviados por correo a los invitados en torno a la fecha de la reunión y tus propios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) u [Obsidian](obsidian.md). Indica qué archivos ha comprobado.

Se genera una sola vez por reunión, con tu modelo de segundo plano más económico y dentro de tus límites de uso. Mientras se redacta, la reunión muestra **Escribiendo notas…**. Si no se han podido generar, aparece **Reintentar**.

The Machine también puede añadirlas. Pídeselo desde una tarea, por ejemplo: «añade esta transcripción a la reunión del consejo de hoy». Las transcripciones se añaden a Transcripción y los resúmenes, a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas para encontrar los próximos pasos de la reunión. Son de Trabajo o Personales, igual que la reunión, y solo se comparten con tu equipo si la reunión también se comparte.

La reunión se abre con estos detalles desde cualquier lugar donde la encuentres: una cronología, una búsqueda de mensajes o la fuente de una tarea. **Invitación original**, en el menú **⋮** de la parte superior derecha, muestra la invitación tal como llegó. En el móvil se abre en una pantalla aparte: toca **Atrás** en la parte superior izquierda o el botón Atrás del móvil para volver adonde estabas.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios son solo de consulta. **Nuevo evento** añade uno (en el móvil está dentro de **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento sin invitados de ese calendario para cambiarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares a medida que escribes: primero los que has usado y tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envía lo que escribes para buscarlo. Elige una sugerencia o conserva tu propio texto.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo está disponible en tu propio calendario. Encima del botón aparece quién recibirá una invitación y el botón indica cuántas personas son: **Añadir e invitar a 2**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede sugerirte un cambio, como añadir una recogida. Te muestra exactamente qué va a cambiar; solo se hace si tocas **Añadir**, **Guardar** o **Eliminar**.

¿Aún no tienes reuniones? Si no tienes ningún calendario conectado, **Conecta tu calendario** abre Conexiones. Conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Si una reunión de trabajo coincide con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente de los dos. Puede redactar una nota breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que lo apruebes.

Si un evento coincide con varios, se crea una sola tarea sobre ese evento. Mientras siga abierta, se le añaden las nuevas coincidencias. Cuando se completa o se descarta, solo vuelve a aparecer si se crea o se modifica una reunión después.

Los eventos de todo el día, los que te muestran como libre y los provisionales nunca cuentan, y cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni el estado «Fuera de la oficina» de Google. Tampoco cuenta un bloque tuyo que incluya otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que contiene. Un bloque sin otras personas ni reuniones, como un vuelo, sí entra en conflicto con un evento en el que participan otras personas.

Una tarea de Trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué coincide: los dos primeros eventos y cuántos más hay. Una tarea en la que no has hecho nada se cierra automáticamente si su conflicto ya está en otra tarea o si, en realidad, no había ningún conflicto.

## Prepara tus reuniones

Antes de una reunión con personas de fuera de tu empresa, The Machine crea una tarea: **Preparar la reunión**. Incluye un informe breve:

- **Quién:** quiénes son, según tu Graph, e información sobre su trayectoria si se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, cuando sea relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Esos mensajes aparecen como fuentes de la tarea, después de la reunión.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** los resultados de reuniones anteriores con las mismas personas. Cada línea indica de qué reunión o mensaje procede.
- **Promesas pendientes:** lo que aún os debéis, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que todavía no tiene respuesta.
- **Decisiones o cosas que llevar:** qué hay que decidir o llevar, y qué es probable que les interese.

La tarea aparece por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; si no, el día laborable anterior. Está para que la leas: cuando lo hayas hecho, márcala como **Hecho**. Si incluye una promesa o una pregunta que requiere actuar, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sabes: The Machine te responde o incorpora tu nota al informe, por ejemplo, en **Decisiones o cosas que llevar**, y aprende de ella. No se envía nada desde el informe.

Las reuniones anteriores cuentan si en ambas participa alguien de fuera, independientemente del nombre que tuvieran o de la dirección que usara esa persona. The Machine lee las notas que tiene tu Machine: las tuyas, las de tu aplicación de reuniones o las notas que te haya enviado por correo; si no hay, lee la transcripción o las notas del evento del calendario. Da más importancia a las más recientes y no muestra como pendiente un asunto que se haya resuelto después.

También cuentan las notas y los mensajes del [Historial](history.md), así que el informe puede incluir reuniones anteriores a tu inicio.

Un informe de Trabajo no lee notas personales ni nada de la Machine de otra persona. Su texto es solo para ti: no se incluye en un traspaso ni se puede enviar para que alguien lo revise. Si no hay notas, esos apartados no aparecen.

Usa lo que ya hay en tu Machine. Para una primera reunión con alguien de una empresa, también consulta la página de inicio de la web de esa empresa.

Además, hace una breve búsqueda web sobre el nombre y la empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia cuenta de ChatGPT o Claude, lo que consume una pequeña parte de ese plan. Si no hay proveedor y usas una clave de API de OpenAI u otro modelo, no se busca nada. Para desactivar solo las búsquedas con tu cuenta, cambia `meeting_prep_signin_search` a `false` en `config.json`.

En la búsqueda solo se envían el nombre público de esa persona, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. Con ChatGPT, el modelo elige el enlace y nadie lo comprueba: ábrelo antes de confiar en lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión a la que has aceptado asistir puede tener un informe antes de que hayáis intercambiado palabra: a qué se dedica su empresa, qué implica para ti y, si se sabe, quién es esa persona. Si solo tienes un nombre de pila, solo conserva los resultados de la búsqueda cuando señalan a una única persona. Si desactivas **Buscar contactos de trabajo** (Ajustes, Seguridad), no se buscan contactos ni se hacen búsquedas web.

Una reunión periódica solo recibe un informe si ha habido novedades desde la última vez: un mensaje, notas o una promesa. El informe cuenta lo nuevo, no lo que decía el anterior. Llega cuando termina la reunión anterior, como máximo para dos reuniones periódicas al día.

Una reunión solo con tu equipo recibe un informe únicamente si las notas anteriores de la misma serie (o del mismo título, si alguien de esa serie participa) dejan algo pendiente para ti: un paso que te corresponde, una pregunta dirigida a ti, una decisión que aún debes tomar o una promesa que has hecho. Los pasos que solo deben tus compañeros no generan un informe. No busca información sobre tus compañeros y, si es posible, llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que has rechazado no generan informes. Si se cambia la hora de una reunión, conserva su tarea y la muestra a la nueva hora. Una tarea descartada no vuelve a aparecer y la de una reunión cancelada se cierra automáticamente.

Si una actualización cambia el contenido de un informe, los informes abiertos de reuniones futuras se vuelven a redactar una sola vez con la información actualizada. Conservan el título, las fuentes y el lugar que ocupan en tu lista. Los que hayas cambiado, pospuesto o cerrado se quedan como están; lo mismo ocurre con los de reuniones que empiezan en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**. Tócala para abrir el chat.
