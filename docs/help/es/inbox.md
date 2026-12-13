---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y descubre quién espera respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 1974470f66f820ed
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con la tarea correspondiente en **Para ti**, aunque su notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, salvo que el título ya empiece por «Esperando a». Una promesa activa indica quién prometió qué y, si tiene fecha, la muestra junto con un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto, igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el correo más reciente dio lugar a una tarea marcada como hecha o como no necesaria, la fila sigue enlazando con ella y muestra esa etiqueta. Otras fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o una promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que alguien te debe una respuesta o un siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** aparecen en la misma fila. En una pantalla estrecha, desliza la fila hacia los lados para acceder a ellas. La lista **Pospuesta** muestra, debajo de la vista previa, cuándo volverá cada conversación, de la que vuelve antes a la que vuelve después.

**Tarea** y **En espera** dependen de lo que siga pendiente, sin importar quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y completadas.

## Marcar como hecha o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o hazlo rápidamente, y luego suelta. Si deslizas menos, la fila volverá a su sitio. Al posponer, se abre el selector de hora. Ciérralo sin elegir una hora y la fila volverá a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de estas acciones, o **Reabrir** en una conversación marcada como hecha.

Marcar una conversación como hecha o posponerla también hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecha** cierra la conversación cuando ya no queda ninguna tarea vinculada abierta.

Al **Posponer** una tarea, también se pospone su conversación. Si todas las tareas abiertas de una conversación están en **Más tarde**, la conversación aparece en **Pospuesta**, no en **Tarea** ni en **En espera**, independientemente de cuándo se hayan pospuesto. Si vuelves a abrir o dejas de posponer la tarea, la conversación vuelve a aparecer.

Cuando termina el tiempo de aplazamiento, la conversación y la tarea pospuesta vuelven cerca de la parte superior de sus listas. En la bandeja de entrada, la conversación se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva y muestra cuándo la pospusiste, por ejemplo, «Pospuesta hace 3 días».

Al abrir una conversación, verás entre sus mensajes qué hiciste y cuándo: «Pospuesta hasta el mié., 15:11», «Volvió de la lista de pospuestas», «Se dejó de posponer», «Marcada como hecha», «Se volvió a abrir» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde tomaras la decisión: el panel, Telegram, una IA conectada o tu aplicación de tareas («Hecha en Todoist»). Si la aplicación de tareas repite un cambio, solo se muestra una vez.

Un nuevo mensaje entrante devuelve la conversación y las tareas vinculadas que estaban pospuestas, sin esperar a que se revisen. Una tarea completada sigue marcada como hecha, a menos que el nuevo mensaje requiera que vuelvas a ocuparte de ella.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva el hilo en Gmail y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si has abierto una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los globos de chat y los correos dejan espacio entre párrafos. Un salto de línea simple empieza una línea nueva sin añadir espacio. Los correos guardados hace tiempo pueden tardar en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En el correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

Para responder a un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se añade a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se añade al mensaje, no a un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios espacián los mensajes consecutivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar sitio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Si el borde de una tabla de correo aparece atenuado, significa que hay más columnas fuera de la vista. Desplázate hacia los lados dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos hasta la conversación. En la aplicación móvil, toca la cámara para hacer una foto. Comprueba la vista previa de los archivos adjuntos antes de enviarlos.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y luego Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo aparece la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para los mensajes enviados y dos para los leídos. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantén pulsado el mensaje en el móvil o ve con Tab a **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la aplicación lo permite. Gmail envía la reacción como un correo y no se puede quitar después de que se haya entregado. Si no aparece el selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, el panel permanece abierto a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros de equipo, pero no te incluye a ti ni a la persona que ya aparece en la parte superior. Comprueba los destinatarios en el cuadro de respuesta para ver quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para retomar la lectura donde la dejaste.
