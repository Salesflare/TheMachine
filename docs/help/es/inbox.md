---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y consulta quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 8f0dfdabe12c4744
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Una promesa abierta indica quién prometió qué y, si tiene fecha, también la fecha, con un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo ha generado una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando con ella e incluye esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas con una tarea o una promesa que tienes que atender.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de cada vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** dependen de lo que aún esté pendiente, sin importar quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y marcadas como hechas.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o hazlo rápidamente, y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponerla, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮**, si aparece. Usa **Deshacer** después de cualquiera de estas acciones o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas abiertas](cards.md) vinculadas. Al completar la última tarea vinculada, también se marca como hecha la conversación de correo. Un chat, como WhatsApp, Signal, Telegram o Slack, sigue en la bandeja de entrada hasta que marques el propio chat como hecho.

Posponer una tarea solo pospone esa tarea, sin importar dónde lo hagas: en Tareas, Telegram, tu aplicación de tareas o un chat. La conversación se queda donde la sitúan sus mensajes, con una línea debajo que indica algo como «Tarea pospuesta hasta lun 09:00 · Enviar la presentación». Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva e incluye una línea que indica cuándo la pospusiste, como «Pospuesta hace 3 días».

Si alguien escribe en una conversación pospuesta, esta vuelve enseguida: aparece en la parte superior, según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta la hora indicada. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta mié 15:11», «Volvió de la lista de pospuestas», «Se quitó el aplazamiento», «Marcada como hecha», «Reabierta» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde tomaras la decisión («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu aplicación de tareas repite un cambio, solo aparece una vez.

Una tarea completada sigue marcada como hecha, a menos que un mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail y **Posponer** lo saca de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha de volver para regresar a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en el menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra si puede identificar a qué chat pertenece. Cuando se actualiza la conexión, la vista previa se sustituye por el mensaje completo.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un solo salto de línea empieza una línea nueva sin añadir espacio. Puede que los correos antiguos guardados tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En un correo, elige **Responder** o **Responder a todos**. En un chat, si puedes responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque el último mensaje lo hayas escrito tú. En un mensaje directo de Slack, se envía al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te indica por qué.

Las respuestas se envían al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios dejan un intervalo entre mensajes consecutivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta se quita del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de remitentes se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima de cualquiera de ellos para ver el texto completo.

Si el borde de una tabla de correo aparece atenuado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la aplicación móvil, toca la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, ve con el tabulador al botón para quitarlo y pulsa Intro.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo aparece la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellena cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantén pulsado sobre él en el móvil o ve con el tabulador a **Reaccionar al mensaje** y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la aplicación lo permite. Gmail envía la reacción como un correo y no se puede quitar después de entregarlo. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién ha reaccionado y cita parte del mensaje, si está disponible.

## Información de la conversación y participantes

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Revisa los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve para continuar donde estabas leyendo.
