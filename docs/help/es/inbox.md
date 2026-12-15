---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y consulta quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: eb30630a2d8ab3b5
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea de **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Una promesa pendiente indica quién prometió qué y, si tiene fecha, también la muestra. Además, incluye un enlace a la promesa. Las tareas de **Parece hecha** no aparecen bajo la conversación, ni siquiera después de cerrarse.

El correo de Salesflare aparece con el nombre del cliente y el asunto, igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea que se marcó como hecha o como innecesaria, su fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, ordenadas de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes pendiente.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene pendiente responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** aparecen a continuación en la misma fila. En una pantalla estrecha, desliza la fila hacia un lado para acceder a ellas. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, de la más próxima a la más lejana.

**Tarea** y **En espera** dependen de lo que siga pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño o hazlo rápidamente; después, suelta. Si deslizas menos, la fila volverá a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, encontrarás ambas acciones en el encabezado, junto al menú **⋮** cuando aparezca. Usa **Deshacer** después de cualquiera de las acciones, o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecho** cierra la conversación cuando ya no quedan tareas vinculadas abiertas.

Si pospones una tarea, solo se pospone esa tarea, independientemente de dónde lo hagas: en Tareas, Telegram, tu app de tareas o un chat. La conversación sigue en el lugar que le corresponda según sus mensajes, con una línea debajo, como «Tarea pospuesta hasta lun 09:00». Una tarea pospuesta no cuenta para **Tarea** ni para **En espera** hasta que vuelva.

Cuando termina la posposición de una conversación, esta vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva y aparece una línea que indica cuándo la pospusiste, por ejemplo, «Pospuesta hace 3 días».

Si alguien escribe en una conversación pospuesta, esta vuelve de inmediato: aparece arriba, según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas que contiene siguen pospuestas hasta la hora indicada. Tus mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes las acciones que realizaste y cuándo las hiciste: «Conversación pospuesta hasta mié 15:11», «Volvió de la posposición», «Se quitó la posposición», «Marcada como hecha», «Reabierta» y «No hace falta». También se muestran las acciones en sus tareas, independientemente de dónde las realizaras («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue marcada como hecha, salvo que un mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail y **Posponer** lo saca de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha de volver para regresar a la lista. Si abriste la conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los globos de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos que aparecen debajo de una respuesta para leer el historial citado cuando esté plegado.

Para responder a un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se añade a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se responde al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te indica el motivo.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La hora de la respuesta aparece cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta se quita del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta incluye archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar sitio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate hacia un lado dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y después Enter.

Si pegas texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellena cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para los mensajes enviados y dos para los leídos. [LinkedIn](linkedin.md) muestra **Visto** bajo el último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantenlo pulsado en el móvil o ve a **Reaccionar al mensaje** con Tab y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como correo y no permite quitarla después de entregarla. Si no aparece el selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si el mensaje original no aparece, una línea breve indica quién reaccionó y cita una parte del mensaje, si está disponible.

## Información de la conversación y participantes

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. En las pantallas lo bastante anchas, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, y excluye tu nombre y el de la persona que ya aparece arriba. Revisa los destinatarios en el cuadro de respuesta para ver quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres si se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
