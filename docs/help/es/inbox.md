---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y mira quién está esperando a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, threads, delivery status, read receipts
translated: f8d8e37a01fd0b98
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, igual que las promesas abiertas. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo generó una tarea marcada como hecha o como innecesaria, su fila sigue enlazando con ella y muestra esa etiqueta. Otras fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, ordenadas de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que completar.
- **En espera** muestra las conversaciones abiertas en las que otra persona tiene pendiente responderte o dar el siguiente paso.
- Abre **…** para ver **Pospuesta**, **Hecho** y **Todo**. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** se basan en lo que sigue pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marca una conversación como hecha o posponla

En un ordenador, coloca el cursor sobre una fila o selecciónala. En el móvil, desliza hacia la izquierda o mantén pulsada la fila. Elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las acciones o **Reabrir** en una conversación hecha.

Marcar una conversación como hecha o posponerla también hace lo mismo con las [tareas](cards.md) abiertas vinculadas. Si pospones una tarea, también se pospone su conversación. **Marcar como hecho** cierra la conversación cuando ya no quedan tareas vinculadas abiertas. Si reabres o dejas de posponer una tarea, la conversación vuelve a aparecer.

Cuando termina el aplazamiento, la conversación y su tarea pospuesta vuelven a aparecer cerca del principio de sus listas. Si recibes un mensaje, la conversación y las tareas pospuestas vinculadas vuelven a aparecer sin esperar a una revisión. Una tarea completada sigue hecha, a menos que el nuevo mensaje requiera que vuelvas a ocuparte de ella.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva a aparecer. Si no tiene ese permiso, el cambio solo se aplica en The Machine.

## Abre una conversación y responde

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los globos de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Es posible que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

Para responder a un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía en la misma conversación. Si no puedes responder, la conversación te indica el motivo.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios dejan pasar un tiempo entre mensajes seguidos o te piden que esperes.

Elige **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, envías un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre cualquiera de ellos para verlo completo.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la pantalla. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app móvil, toca la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta llegar al botón para quitarlo y pulsa Enter.

Cuando pegas texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado el mensaje y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el último mensaje.

## Reacciona a un mensaje

Coloca el cursor sobre un mensaje, mantén pulsado el mensaje en el móvil o usa Tab para seleccionar **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede quitar después de que se entregue. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluido el resto del equipo, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para saber quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para continuar donde lo dejaste.
