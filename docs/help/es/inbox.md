---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 7c809a8d9f33cc34
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, igual que las promesas abiertas. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que los de Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea que se marcó como hecha o como no necesaria, la fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o una promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o un siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** aparecen en la misma fila. En una pantalla estrecha, desliza la fila hacia un lado para acceder a ellas. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** se basan en lo que aún está pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza más allá del punto en que el icono aumenta de tamaño, o hazlo rápidamente, y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer una conversación, se abre el selector de hora. Si lo cierras sin elegir ninguna, la fila vuelve a su sitio. En una conversación pospuesta o hecha, desliza hacia la izquierda para volver a abrirla.

En un ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, encontrarás ambas acciones en el encabezado, junto al menú **⋮** cuando aparezca. Usa **Deshacer** después de cualquiera de estas acciones, o **Reabrir** en una conversación hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al **Posponer** una tarea, también se pospone su conversación. **Marcar como hecho** cierra la conversación cuando ya no quedan tareas vinculadas abiertas. Si vuelves a abrir o a quitar la posposición de una tarea, también vuelve a aparecer la conversación.

Cuando termina la posposición, la conversación y su tarea pospuesta vuelven a aparecer cerca del principio de sus listas. Un mensaje nuevo hace que la conversación y las tareas pospuestas vinculadas vuelvan a aparecer sin esperar a una revisión. Una tarea completada sigue marcada como hecha, a menos que el mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva a aparecer. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se queda a la izquierda. En el móvil, usa la flecha para volver a la lista. Si abriste una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, cuando esté disponible.

Las burbujas de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo inicia otra línea sin añadir espacio. Es posible que los correos guardados hace tiempo tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta se quita del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestre **Enviando…**, ya no podrás cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre cualquiera de ellos para ver el texto completo.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la aplicación móvil, toca la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta llegar al botón para quitarlo y pulsa Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado, dos marcas grises significan que se ha entregado y dos marcas resaltadas significan que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas dentro de círculos, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el último mensaje.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantenlo pulsado en el móvil o ve con el tabulador hasta **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Si la aplicación lo permite, vuelve a elegir una reacción tuya para quitarla. Gmail envía la reacción como un correo y no permite retirarla después de entregarla. Si no aparece ningún selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para saber quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
