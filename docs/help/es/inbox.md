---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y descubre quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 063b8cd0ccd2f0f1
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta. Las promesas abiertas indican quién prometió qué y, si tienen fecha, cuándo, además de incluir un enlace a la promesa. Las tareas de **Parece hecha** no aparecen bajo la conversación, ni siquiera después de cerrarse.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo generó una tarea marcada como hecha o que ya no hace falta, su fila sigue enlazando a ella con esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** aparecen en la misma fila. En una pantalla estrecha, desliza la fila hacia los lados para acceder a ellas. La lista **Pospuesta** indica debajo de cada vista previa cuándo volverá cada conversación, empezando por las que vuelven antes.

**Tarea** y **En espera** dependen de lo que aún queda pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño o hazlo rápidamente y suelta. Si el deslizamiento es más corto, la fila vuelve a su sitio. Al posponer una conversación, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las dos acciones o **Reabrir** en una conversación marcada como hecha.

Marcar una conversación como hecha o posponerla también aplica ese cambio a sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecho** cierra la conversación cuando ya no quedan tareas vinculadas abiertas.

Al **Posponer** una tarea, también se pospone la conversación. Si todas las tareas abiertas de una conversación están en **Más tarde**, independientemente de cuándo se hayan pospuesto, la conversación aparece en **Pospuesta**, no en **Tarea** ni en **En espera**. Al reabrir la tarea o quitarle la posposición, la conversación vuelve a aparecer.

Cuando termina el periodo de posposición, la conversación y su tarea pospuesta vuelven cerca de la parte superior de sus listas. Si llega un mensaje nuevo, la conversación y las tareas pospuestas vinculadas vuelven a aparecer sin esperar a que las revises. Una tarea completada sigue hecha, a menos que el mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva allí el hilo y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se mantiene a la izquierda. En el móvil, usa la flecha atrás para volver a la lista. Si has abierto una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si aparece.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En los correos, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación. Si no puedes responder, la conversación te indica el motivo.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la próxima sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes consecutivos o te piden que esperes.

Elige **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta desaparece del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta incluye archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar otro anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de quienes las envían se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas por correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app para móvil, toca la cámara para hacer una foto. Comprueba la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y, después, Enter.

Si pegas texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando la tiene el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantén pulsado sobre él en el móvil o ve con el tabulador a **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede quitar después de que se entregue. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién ha reaccionado y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros de equipo, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para continuar leyendo donde lo dejaste.
