---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y comprueba quién espera a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: d82b9625089c2692
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, igual que las promesas abiertas. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto como en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como hecha o como no necesaria, la fila sigue enlazando con ella y muestra esa etiqueta. En las demás fuentes, las tareas cerradas no aparecen.

- **Esperando mi respuesta** muestra las conversaciones con una tarea o promesa abierta que tienes pendiente.
- **Esperando a que respondan** muestra las conversaciones con una tarea o promesa abierta pendiente de otra persona.

Estos filtros se basan en lo que sigue pendiente, independientemente de quién haya escrito el último mensaje. **Todo** vuelve a mostrar la lista completa.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si has abierto una conversación desde otro lugar, selecciona **Abrir en la bandeja de entrada** en el menú **⋮**, si está disponible.

En los correos se conserva el espacio entre párrafos. Puede que los correos guardados hace tiempo tarden en mostrarlo: The Machine los actualiza en segundo plano, empezando por los más recientes. Selecciona los tres puntos que aparecen debajo de una respuesta para leer el historial citado cuando esté plegado.

En los correos, selecciona **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios dejan pasar un tiempo entre mensajes consecutivos o te piden que esperes.

Selecciona **Cancelar**, junto a **Esperando para enviar**, para cancelar una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, selecciona **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya no puedes cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos de conversación y los nombres de remitente largos se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo aparece la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para los mensajes enviados y dos para los leídos. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros de equipo, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para saber quién recibirá tu respuesta.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres si se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve para retomar la lectura donde la dejaste.
