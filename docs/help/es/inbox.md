---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 6ad2d9a3831ecfae
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, de la más reciente a la más antigua.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta. Las promesas abiertas indican quién prometió qué y, si tienen fecha, cuándo, además de incluir un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como hecha o como No hace falta, su fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de la más reciente a la más antigua.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o una promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o un siguiente paso.
- Después aparecen **Pospuesta**, **Hecho** y **Todo**, en la misma fila. En una pantalla estrecha, desliza la fila lateralmente para verlas. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la que volverá antes.

**Tarea** y **En espera** dependen de lo que aún está pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marca como hecha o pospón

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño o hazlo rápidamente; después, suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o hecha, desliza hacia la izquierda para recuperarla.

En el ordenador, coloca el cursor sobre una fila o selecciónala con el teclado y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las dos acciones, o **Reabrir** en una conversación marcada como hecha.

Marcar una conversación como hecha o posponerla también hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecho** cierra la conversación cuando ya no quedan tareas vinculadas abiertas.

La opción **Posponer** de una tarea también pospone su conversación. Cuando todas las tareas abiertas de una conversación están en **Más tarde**, independientemente del momento al que se hayan pospuesto, la conversación aparece en **Pospuesta**, no en **Tarea** ni en **En espera**. Si reabres o dejas de posponer la tarea, la conversación vuelve a aparecer.

Cuando termina el aplazamiento, la conversación y su tarea pospuesta vuelven a aparecer cerca del principio de sus listas. En la bandeja de entrada, la conversación se ordena según la hora a la que volvió y muestra esa hora. Hasta que la abras, se distingue como nueva y muestra cuándo la pospusiste, por ejemplo, «Pospuesta hace 3 días».

Un mensaje nuevo devuelve la conversación y las tareas pospuestas vinculadas sin esperar a que las revises. Una tarea completada sigue marcada como hecha, a menos que el mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva a aparecer. Si no tiene ese permiso, el cambio solo se aplica en The Machine.

## Abre y responde

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en el menú **⋮** cuando esté disponible.

Los mensajes del chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin dejar espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En los correos, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En los correos, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía en la misma conversación. Si no puedes responder, la conversación te indica el motivo.

Las respuestas se envían al pulsar **Enviar**, sin esperar a que se sincronice de nuevo la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta se quita del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar sitio a los controles. En el ordenador, coloca el cursor sobre cualquiera de ellos para verlos completos.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app móvil, pulsa la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, pulsa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta llegar al botón para quitarlo y pulsa Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Reacciona a un mensaje

Coloca el cursor sobre un mensaje, mantenlo pulsado en el móvil o ve con el tabulador a **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como correo y no permite quitarla después de entregarla. Si no aparece el selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si no se muestra el mensaje original, una frase breve indica quién ha reaccionado y, cuando está disponible, cita parte del mensaje.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Aquí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, este panel permanece abierto a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Consulta los destinatarios en el cuadro de respuesta para saber quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
