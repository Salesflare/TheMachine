---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y descubre quién espera a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: da01415b976e5676
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, al igual que las promesas abiertas. Las tareas con la etiqueta **Parece hecha** no aparecen debajo de la conversación, ni siquiera después de cerrarse.

Los correos de Salesflare aparecen bajo el nombre del cliente, con el asunto tal como se muestra en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como hecha o como no necesaria, la fila sigue enlazando con ella y muestra esa etiqueta. En otras fuentes, las tareas cerradas no aparecen.

- **Esperando mi respuesta** muestra las conversaciones con una tarea o promesa abierta que tienes pendiente.
- **Esperando a que respondan** muestra las conversaciones con una tarea o promesa abierta pendiente de otra persona.

Estos filtros se basan en lo que sigue pendiente, independientemente de quién haya escrito el último mensaje. **Todo** vuelve a mostrar la lista completa.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla grande, la lista permanece a la izquierda. En el móvil, usa la flecha atrás para volver a la lista. Si has abierto una conversación desde otro lugar, selecciona **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

En los correos se conserva el espacio entre párrafos. Puede que los correos guardados hace tiempo tarden en mostrarlo: The Machine los actualiza en segundo plano, empezando por los más recientes. Selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En un correo, selecciona **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la próxima sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios dejan pasar un tiempo entre mensajes seguidos o te piden que esperes.

Selecciona **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta incluye archivos, selecciona **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app móvil, toca la cámara para hacer una foto. Comprueba la vista previa del archivo adjunto antes de enviarlo.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca de verificación gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si el mensaje más reciente la tiene.

## Información de la conversación y participantes

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién la recibirá.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve para retomar la lectura donde la dejaste.
