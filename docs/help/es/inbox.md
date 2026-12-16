---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e425b920e653a40e
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si tienen fecha, también la fecha, con un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el correo más reciente dio lugar a una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, ordenadas de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas con una tarea o una promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯**, al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** indica debajo de la vista previa cuándo volverá cada conversación, empezando por la que volverá antes.

**Tarea** y **En espera** dependen de lo que quede pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecho o posponer

En el móvil, desliza una fila a la derecha para marcarla como hecha o a la izquierda para posponerla. Desliza hasta que el icono crezca o hazlo rápidamente y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o hecha, desliza a la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala con el teclado y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas opciones están en el encabezado, junto al menú **⋮** si aparece. Usa **Deshacer** después de cualquiera de estas acciones, o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también haces lo mismo con sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecho** cierra la conversación cuando ya no queda ninguna tarea vinculada abierta.

Al posponer una tarea, solo se pospone la tarea, estés donde estés: en Tareas, Telegram, tu app de tareas o un chat. La conversación se queda donde la sitúan sus mensajes, con una línea debajo como «Tarea pospuesta hasta el lun, 09:00». Una tarea pospuesta no cuenta para **Tarea** ni para **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve cerca del principio de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva y muestra una línea con el momento en que la pospusiste, por ejemplo, «Pospuesta hace 3 días».

Si alguien escribe en una conversación pospuesta, esta vuelve enseguida: aparece arriba, ordenada por la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta que llegue su hora. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta el mié, 15:11», «Volvió de posponer», «Se canceló el aplazamiento», «Marcada como hecha», «Reabierta» y «No hace falta». Esto también incluye las tareas, independientemente de dónde tomaras la decisión («Hecha en Todoist», «Tarea pospuesta hasta el lun, 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue hecha, a menos que llegue un mensaje nuevo que requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva allí el hilo y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se queda a la izquierda. En el móvil, usa la flecha para volver a la lista. Si abriste una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los globos de chat y los correos dejan espacio entre párrafos. Un salto de línea empieza una línea nueva sin dejar espacio. Los correos guardados hace tiempo pueden tardar en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

En los correos, elige **Responder** o **Responder a todos**. En un chat, si puedes responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se envía al mensaje, no a un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas se envían al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya no puedes cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar sitio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, ve con Tab al botón de quitar y pulsa Intro.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado, dos marcas grises significan que se ha entregado y dos marcas resaltadas significan que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si el mensaje más reciente la tiene.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantenlo pulsado en el móvil o ve con Tab a **Reaccionar al mensaje** y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como correo y no se puede quitar después de la entrega. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Aquí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, y no te incluye a ti ni a la persona que ya aparece arriba. Revisa los destinatarios en el cuadro de respuesta para saber quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
