---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién espera a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: 56524b238add61aa
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con la tarea correspondiente en **Para ti**, aunque su notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, igual que las promesas abiertas. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto se muestra igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como **Hecho** o **No hace falta**, la fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Esperando mi respuesta** muestra las conversaciones con una tarea o promesa abierta que tienes que atender.
- **Esperando a que respondan** muestra las conversaciones con una tarea o promesa abierta que está pendiente de otra persona.

Estos filtros se basan en lo que sigue pendiente, independientemente de quién haya escrito el último. **Todo** vuelve a mostrar la lista completa.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se mantiene a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si abriste la conversación desde otro lugar, selecciona **Abrir en la bandeja de entrada** en el menú **⋮**, si está disponible.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un salto de línea simple empieza una línea nueva sin añadir espacio. Los correos guardados hace tiempo pueden tardar en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

En los correos, selecciona **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios espacian los mensajes consecutivos o te piden que esperes.

Selecciona **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta se quita del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya empezaste otro borrador o la respuesta tiene archivos, selecciona **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar sitio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente por la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta llegar al botón para quitarlo y pulsa Enter.

Al pegar texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantenlo pulsado en el móvil o ve con Tab a **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a seleccionar una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no permite quitarla después de que se haya entregado. Si no aparece el selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros de equipo, y excluye tanto a la persona que ya aparece arriba como a ti. Revisa los destinatarios en el cuadro de respuesta para saber quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres si se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de alguien en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para continuar desde donde estabas leyendo.
