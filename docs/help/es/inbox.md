---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién está esperando a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: 260fd6c90ce9e49f
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, con las más recientes primero.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, igual que las promesas abiertas. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera después de cerrarse.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como **Hecho** o **No hace falta**, la fila sigue enlazando con ella y muestra esa etiqueta. Otras fuentes no muestran las tareas cerradas.

- **Esperando mi respuesta** muestra las conversaciones con una tarea o promesa abierta que tienes pendiente.
- **Esperando a que respondan** muestra las conversaciones con una tarea o promesa abierta pendiente de otra persona.

Estos filtros se basan en lo que sigue pendiente, independientemente de quién haya escrito el último mensaje. **Todo** muestra de nuevo la lista completa.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se queda a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en el menú **⋮**, si está disponible.

Los globos del chat y los correos dejan espacio entre párrafos. Un solo salto de línea empieza una línea nueva sin añadir espacio. Puede que los correos antiguos guardados tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En los correos, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En los correos, elige **Responder** o **Responder a todos**. En un chat, puedes responder escribiendo en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se añade a la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas se envían al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios espacián los mensajes sucesivos o te piden que esperes.

Elige **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta se quita del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

Para responder a correos y mensajes de WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app móvil, toca la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón de quitar y, después, Enter.

Al pegar texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado, dos marcas grises que se ha entregado y dos marcas destacadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, la información permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
