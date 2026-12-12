---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 99972ec6f64bcb36
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, de la más reciente a la más antigua.

Cada fila lleva a su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, igual que las promesas abiertas. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera después de cerrarse.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo generó una tarea que se marcó como hecha o como no necesaria, su fila sigue llevando a ella con esa etiqueta. En otras fuentes, las tareas cerradas no aparecen.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de la más reciente a la más antigua.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que completar.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** aparecen en la misma fila. En una pantalla estrecha, desliza la fila hacia un lado para acceder a ellas. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** dependen de lo que aún está pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y completadas.

## Marcar como hecha o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o hazlo rápidamente, y suelta. Si deslizas menos, la fila volverá a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir ninguna, la fila vuelve a aparecer. En una conversación pospuesta o completada, desliza hacia la izquierda para recuperarla.

En un ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, encontrarás ambas acciones en el encabezado, junto al menú **⋮** cuando aparezca. Usa **Deshacer** después de cualquiera de las dos acciones, o **Reabrir** en una conversación completada.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con las [tareas](cards.md) abiertas vinculadas a ella. **Marcar como hecha** cierra la conversación cuando ya no queda ninguna tarea vinculada abierta.

La opción **Posponer** de una tarea también pospone su conversación. Cuando todas las tareas abiertas de una conversación están en **Más tarde**, independientemente de cuándo se hayan pospuesto, la conversación aparece en **Pospuesta**, no en **Tarea** ni en **En espera**. Si reabres la tarea o dejas de posponerla, la conversación vuelve a aparecer.

Cuando termina el periodo de aplazamiento, la conversación y su tarea pospuesta vuelven cerca del principio de sus listas. Si recibes un mensaje nuevo, la conversación y cualquier tarea pospuesta vinculada vuelven a aparecer sin esperar a una revisión. Una tarea completada sigue así, a menos que el mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva allí la conversación, y **Posponer** la quita de la bandeja de entrada de Gmail hasta que vuelva. Si no tiene ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se mantiene a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los mensajes del chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza otra línea sin dejar espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando está plegado.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta desaparece de la conversación y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de remitentes se acortan para dejar sitio a los controles. En un ordenador, coloca el cursor sobre el título o el nombre para verlo completo.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, pulsa la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta llegar al botón de quitar y pulsa Enter.

Si pegas texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo por sí solo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo aparece la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantén pulsado el mensaje en el móvil o ve con Tab a **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una reacción tuya para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede retirar una vez entregado. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién ha reaccionado y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, y no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
