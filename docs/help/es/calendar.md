---
title: Calendario
area: calendar
summary: La semana que viene, en un solo sitio: reuniones, tareas que vencen, tareas pospuestas y promesas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a4eab43b6e90404d
---
## Qué muestra

Tus días a partir de hoy, con:

- reuniones de los calendarios que has conectado,
- tareas que vencen ese día y tareas pospuestas para el día en que vuelven,
- seguimientos del trabajo que has pasado a otras personas,
- promesas con fecha,
- [viajes y eventos](calendar.md#trips-and-events) de las reservas y entradas que recibes por correo.

Una reunión que aparece en dos calendarios se muestra una sola vez. Los eventos de un calendario que alguien ha compartido contigo se muestran atenuados, con el nombre de pila de esa persona; nunca generan una tarea. Los eventos de todo el día y los que duran varios días se muestran como eventos de todo el día, en cada día que abarcan. En Agenda, un viaje aparece al principio de cada uno de sus días; en Semana y Mes, como una sola franja que abarca esos días, por ejemplo, «Viaje a Lisboa».

Un plan acordado entre varias personas cuenta como una sola promesa, con la etiqueta «Con» y el nombre de la otra persona. Una promesa sobre una reunión de ese día con esa misma persona aparece en la fila de la reunión.

**Vencida** aparece primero. Si una reunión tiene una tarea pendiente, se muestra: **Preparación lista**, **Preparando** o **Tarea**. Las tareas que parecen hechas, porque ya has respondido o porque su ejecución las ha marcado como hechas, no aparecen como **Vence**.

## Agenda, semana o mes

- **Agenda** muestra cada día. Desplázate hacia abajo para ver los días siguientes o hacia arriba, o toca **Mostrar días anteriores**, para ver los anteriores. Retrocede hasta una semana antes de que conectaras tu calendario y muestra arriba una línea que indica desde qué día. Cuando se incorpore tu [historial](history.md), retrocederá aproximadamente un año.
- **Semana** muestra una cuadrícula de lunes a domingo. En el móvil, muestra tres días.
- **Mes** muestra el mes entero. En un ordenador se muestran hasta tres elementos por día; en el móvil aparecen puntos y, al tocar uno, se muestra la lista de ese día.

**Hoy**, ‹ y ›, en la parte superior, sirven para moverte por las semanas o los meses. La vista que elijas se recordará en ese dispositivo.

En la cuadrícula semanal, los eventos que coinciden en el tiempo aparecen uno junto a otro y se pueden leer. El resto aparecen como **+N**; tócalos para abrir ese día en la agenda.

## Abrir un elemento

Haz clic en una fila para abrir el chat de la tarea, la promesa, el viaje o evento, o la reunión. Si no puedes cambiar una reunión desde aquí, por ejemplo, porque es de otra persona o tiene invitados, se muestran sus detalles: cuándo, dónde y quiénes participan. Las personas que conoce tu Graph, y las organizaciones y los proyectos de la reunión, enlazan a sus páginas. **Abrir en Google Calendar** (o **Abrir en Outlook**) abre la reunión allí. Consultarla no cambia nada.

Si se ha reservado una sala para una reunión, aparece debajo de dónde, nunca como persona ni en tu Graph.

El enlace a una reunión muestra el nombre del servicio, como Zoom, Google Meet o Teams, o **Videollamada**. Abre la reunión para unirte.

Los archivos adjuntos a una invitación de Google Calendar aparecen en **Archivos** y cada uno enlaza a su ubicación. Tu Machine solo guarda el título y el enlace, nunca el archivo.

## Viajes y eventos

Cuando recibes por correo una reserva de vuelo, hotel, casa de vacaciones, tren, autobús, ferry, coche de alquiler, taxi o aparcamiento en el aeropuerto, tu Machine la añade a un viaje. Las reservas de un mismo trayecto, de cualquiera de tus buzones, se agrupan en un solo viaje: el tren al aeropuerto, los vuelos, el coche, el alojamiento y el trayecto de vuelta. Las reservas se agrupan cuando sus fechas se solapan o cuando una empieza donde termina la otra.

El viaje aparece como una franja que abarca todos sus días. Ábrelo para ver cada reserva en orden cronológico, con los horarios, la dirección, el código de reserva y el asiento.

Las entradas para un concierto, un partido, un festival o una conferencia crean un evento, uno por cada evento, con el lugar, el código de reserva, el asiento y el número de entradas. Si compras más entradas para el mismo evento, se añaden al mismo. Los eventos reservados desde tu buzón de trabajo son de trabajo; el resto son personales. Las entradas para algo que ocurre durante un viaje se añaden al viaje.

Si el viaje aún no ha empezado, tu Machine indica lo que falta, por ejemplo, **No hay alojamiento reservado para 2 noches** o que no hay ningún trayecto reservado del aeropuerto al hotel. Estas líneas aparecen atenuadas y con la etiqueta **Sin reserva**. Si no hay ningún alojamiento reservado para el viaje, no se muestra nada sobre las noches.

- Cada línea indica de quién es la reserva, por ejemplo, **De Example Tickets**, y abre ese correo.
- Si del correo se ha creado una tarea, como pagar las entradas, **Abrir la tarea** la muestra.
- Si se modifica una reserva, se actualiza su línea; si se cancela, desaparece. Cuando se cancelan todas las reservas, también desaparece el viaje o evento.
- Las reservas de otras personas, como el vuelo de un compañero que te han reenviado, no aparecen en tus viajes.

La mayoría de las confirmaciones incluyen los datos en un formato que tu Machine puede leer sin IA. Si no es así, por ejemplo, si se trata de un correo reenviado o de una web de reservas pequeña, tu [modelo](model.md) lee el correo en segundo plano, de unos pocos en unos pocos, y espera si estás cerca de tu límite de uso. Cuando se incorpore el [historial](history.md), tu Machine leerá en segundo plano los correos de reservas del año incluido en él.

## Notas y transcripción de reuniones

Los detalles de una reunión tienen dos partes. **Notas** es el resumen: decisiones y tareas pendientes. **Transcripción** es lo que se dijo, palabra por palabra. Al principio aparece plegada junto con su duración; **Mostrar** la abre.

Si no se carga, vuelve a intentarlo automáticamente durante aproximadamente medio minuto. Después, toca **Reintentar**.

Cada parte tiene sus propios botones **Añadir notas** o **Añadir transcripción**, **Subir archivo** para subir un archivo Markdown o de texto, **Editar** y **Quitar** (toca dos veces). Lo que añadas a una parte se queda en ella. En las reuniones que puedes cambiar, **Notas**, debajo del formulario, las abre.

Si has conectado [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), sus notas aparecen en Notas y su transcripción en Transcripción, con las etiquetas **De Zoom**, **De Google Meet**, **De Teams**, **De Granola** o **Desde Notion**. Nunca sustituyen lo que has añadido: si están las dos, se muestran las dos.

También pueden añadirse notas al evento de la reunión en el calendario, después de que empiece, o por correo desde Zoom o Gemini. Cuando termina la reunión, The Machine solo crea tareas a partir de las notas si indican claramente qué hay que hacer. Si las mismas notas llegan por dos vías, se crea una sola tarea, cuya fuente es la reunión: «Fuente: notas de» la reunión.

Si una reunión tiene transcripción, pero no notas, aparece **Generar notas**. The Machine las redacta a partir de la transcripción: un resumen breve, las decisiones y las tareas pendientes con quién se ocupa de ellas, en el idioma de la reunión.

Aparece **Escribiendo notas…** y el proceso continúa aunque cierres la reunión. Si la reunión es larga, puede tardar unos minutos y usa tu propio modelo. Las notas indican **Escrito por The Machine** y nunca sustituyen las que has añadido.

The Machine también puede añadirlas. Pídeselo en una tarea, por ejemplo: «añade esta transcripción a la reunión de equipo de hoy». La transcripción se añade a Transcripción y el resumen, a Notas. En el Calendario, las reuniones que las tienen muestran **Notas** o **Transcripción**.

The Machine lee ambas para hacer el seguimiento de la reunión. Son de trabajo o personales, igual que la reunión, y solo llegan a tu equipo si la reunión también llega.

La reunión muestra estos detalles dondequiera que la encuentres: en una cronología, en los resultados de una búsqueda de mensajes o como fuente de una tarea. **Invitación original**, al final, muestra la invitación tal como llegó.

## Añadir o cambiar un evento

Desde aquí puedes cambiar tu propio calendario de Google. Outlook y los demás calendarios solo se pueden consultar. **Nuevo evento** añade uno (en el móvil está dentro de **+**, en la barra superior): elige el calendario, un título y la hora. Haz clic en un evento de ese calendario sin invitados para cambiarlo o **Eliminar** (toca dos veces).

**Dónde** sugiere lugares mientras escribes: primero los que ya has usado y tus organizaciones; después, direcciones de [OpenStreetMap](https://www.openstreetmap.org), un mapa gratuito. Solo se envían para buscarlas las palabras que escribes. Elige una sugerencia o deja el texto que has escrito.

**Invitar** añade personas de tu Graph o cualquier dirección de correo. Esta opción solo aparece en tu propio calendario. Los invitados aparecen encima del botón, que indica cuántos son: **Añadir e invitar a 2 personas**. Google envía las invitaciones cuando lo tocas, no antes. Si no hay invitados, nadie recibe una invitación ni una actualización.

Una tarea también puede proponerte un cambio, como añadir una recogida. Muestra exactamente qué cambiará y solo lo hace si tocas **Añadir**, **Guardar** o **Eliminar**.

¿Todavía no tienes reuniones? Si no tienes ningún calendario conectado, **Conecta tu calendario** abre Conexiones: conecta [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) u [otro calendario](other-calendars.md).

## Conflictos con tu otro calendario

Cuando una reunión de trabajo se solapa con algo de tu calendario personal, o al revés, The Machine crea una tarea sobre el evento más reciente. Puede redactar un mensaje breve para cambiarlo o proponerte rechazarlo. No se envía nada hasta que des tu visto bueno.

Si un evento se solapa con varios, se crea una sola tarea sobre ese evento. Si hay un nuevo solapamiento mientras la tarea sigue pendiente, se añade a ella. Cuando se completa o se descarta, solo vuelve a aparecer si más adelante se crea o se cambia una reunión.

Los eventos de todo el día, los que aparecen como libre y los provisionales nunca cuentan; cada conflicto aparece una sola vez. Tampoco cuentan la ubicación de trabajo, el tiempo de concentración ni la ausencia de la oficina de Google. Lo mismo ocurre con un bloque propio que incluya otras reuniones, como un día de oficina: solo pueden entrar en conflicto las reuniones que contiene. Un bloque sin nadie más y sin reuniones, como un vuelo, sí puede entrar en conflicto con un evento que tenga otras personas.

Una tarea de trabajo solo indica que hay un conflicto, así que tu equipo nunca ve el evento personal. Solo tú ves con qué entra en conflicto: primero los dos primeros y luego cuántos más hay. Una tarea en la que no has hecho nada se cierra automáticamente si el conflicto ya está en otra tarea o si resulta que no existía.

## Preparada para tus reuniones

Antes de una reunión con personas ajenas a tu empresa, The Machine crea una tarea: **Preparar la reunión**. Es un informe breve:

- **Quién:** quiénes son, según tu Graph, con información sobre su trayectoria cuando se conoce.
- **Organización:** a qué se dedica su empresa, para quién y a qué precio, si es relevante para la reunión.
- **Hasta ahora:** qué habéis hablado, pedido y ofrecido, y en qué punto estáis. Después de la reunión, esos mensajes son las fuentes de la tarea.
- **Acordado anteriormente:**, **Cambios desde entonces:** y **Aún pendiente:** lo que surgió en reuniones anteriores con las mismas personas; cada línea indica la reunión o el mensaje del que procede.
- **Promesas pendientes:** lo que tú o esas personas aún debéis cumplir, según las promesas de tu Machine.
- **Preguntas pendientes:** lo que aún no tiene respuesta.
- **Decidir o llevar:** qué hay que decidir o llevar y qué probablemente les interesará.

Aparece por la mañana de un día laborable: el mismo día de la reunión si es por la tarde; de lo contrario, el día laborable anterior. Es para leer; cuando la hayas leído, márcala como **Hecho**. Si incluye una promesa o pregunta que requiere una acción, tiene su propia tarea.

Pregunta sobre la reunión en su chat o añade lo que sepas: The Machine te responde o incorpora tu nota al informe, por ejemplo, en **Decidir o llevar**, y aprende de ella. No se envía nada desde un informe.

También se tienen en cuenta las reuniones anteriores si hay alguien ajeno a la empresa en ambas, sea cual sea el nombre de la reunión y la dirección que haya usado. The Machine lee las notas que tiene tu Machine: las tuyas, las de la aplicación de reuniones o las que te haya enviado por correo. Si no las hay, lee la transcripción o las notas del evento en el calendario. Da más importancia a las más recientes y no muestra como pendiente algo que se haya resuelto después.

También se tienen en cuenta las notas y los mensajes de [Historial](history.md), para que el informe incluya reuniones anteriores a cuando empezaste a usarla.

Un informe de trabajo no lee notas personales ni nada de la Machine de otra persona. El texto es solo para ti: nunca se incluye en un traspaso y no se puede enviar para revisión. Si no hay notas, no aparecen esas líneas.

Usa la información que ya está en tu Machine. Si es tu primera reunión con alguien de una empresa, también consulta la página principal de la web de la empresa.

También hace una búsqueda breve en la web sobre su nombre y su empresa. Usa el proveedor de búsqueda que hayas configurado en OpenClaw o, si no, tu propia cuenta de ChatGPT o Claude, lo que consume un poco del plan correspondiente. Si tienes una clave de API de OpenAI u otro modelo, pero no has configurado un proveedor, no se hace ninguna búsqueda. Para desactivar solo las búsquedas con tu cuenta, configura `meeting_prep_signin_search` como `false` en `config.json`.

La búsqueda solo recibe el nombre público, el nombre de la empresa y su web, nunca tus mensajes. Los resultados incluyen un enlace y se reutilizan durante 30 días. En ChatGPT, el modelo indica el enlace y nadie lo comprueba: ábrelo antes de fiarte de lo que dice. El chat de la tarea muestra **Buscó en la web**.

Así, una primera reunión que hayas aceptado puede tener un informe antes de que hayáis hablado: a qué se dedica su empresa, qué significa eso para ti y, si se sabe, quiénes son. Si solo hay un nombre de pila, solo conserva los resultados de la búsqueda cuando apuntan a una única persona. Si desactivas **Buscar contactos de trabajo** en Ajustes, Seguridad, no se busca ninguna información.

Las reuniones recurrentes solo tienen un informe cuando ha habido novedades desde la última vez: un mensaje, notas o una promesa. El informe indica qué ha cambiado, no repite el anterior. Se crea cuando ya ha terminado la reunión anterior y, como máximo, para dos reuniones recurrentes al día.

Las reuniones solo con tu propio equipo tienen un informe únicamente si hay notas anteriores de la misma serie, o del mismo título con alguien en común, que incluyan algo pendiente para ti: una tarea tuya, una pregunta para ti, una decisión que aún debes tomar o una promesa que hayas hecho. Las tareas que solo deben hacer tus compañeros no generan un informe. No se busca información sobre tus compañeros y, cuando es posible, el informe llega la misma mañana de la reunión.

Si no hay nada útil que decir, no se crea ninguna tarea. Las reuniones personales y las que has rechazado no generan informes. Si una reunión cambia de hora, su tarea se mantiene en la nueva hora. Si descartas una tarea, no vuelve a aparecer; si se cancela la reunión, la tarea se cierra automáticamente.

Si una actualización cambia el contenido de un informe, los informes de las reuniones que aún no han empezado se vuelven a redactar una sola vez, con la información nueva. Mantienen el mismo título, las mismas fuentes y el mismo lugar en la lista. Los que hayas modificado, pospuesto o cerrado no cambian. Tampoco cambian los de reuniones que empiezan en los próximos minutos.

Los detalles de la reunión muestran su tarea en **Tarea**, a un toque de su chat.
