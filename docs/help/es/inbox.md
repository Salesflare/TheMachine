---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y consulta quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: f8c8450d70a47abd
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no se muestra si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si la tienen, su fecha, además de incluir un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera después de cerrarse.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que los de Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como hecha o como no necesaria, la fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯**, al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En pantallas estrechas, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** dependen de lo que aún queda pendiente, sin importar quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecha o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o hazlo rápidamente, y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala con el teclado y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮**, cuando aparece. Usa **Deshacer** después de cualquiera de las acciones o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecha** cierra la conversación cuando ya no queda ninguna tarea vinculada abierta.

Al posponer una tarea, solo se pospone esa tarea, desde donde lo hagas: Tareas, Telegram, tu app de tareas o un chat. La conversación permanece donde la sitúan sus mensajes, con una línea debajo, por ejemplo: «Tarea pospuesta hasta lun 09:00 · Enviar la presentación». Las tareas pospuestas no cuentan para **Tarea** ni **En espera** hasta que vuelvan.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se ordena según la hora a la que volvió y muestra esa hora. Hasta que la abras, destacará como nueva y mostrará cuándo la pospusiste, por ejemplo: «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve de inmediato: aparece arriba, ordenada según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta la hora indicada. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo, por ejemplo: «Conversación pospuesta hasta mié 15:11», «Volvió del aplazamiento», «Se canceló el aplazamiento», «Marcada como hecha», «Se reabrió» y «No hace falta». Esto también se aplica a sus tareas, sin importar dónde decidiste qué hacer («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue marcada como hecha, a menos que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva allí la conversación y **Posponer** la quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un solo salto de línea empieza otra línea sin añadir espacio. Puede que los correos antiguos guardados tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se añade a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se envía como respuesta al mensaje, no a un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas se envían al pulsar **Enviar**, sin esperar a que se actualice la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar sitio a los controles. En un ordenador, pasa el cursor por encima de cualquiera de ellos para verlos completos.

Si el borde de una tabla de correo aparece atenuado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app para móvil, pulsa la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, ve al botón para quitarlo con Tab y pulsa Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca de verificación gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado, y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para los mensajes enviados y dos para los leídos. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por un mensaje, mantenlo pulsado en el móvil o ve a **Reaccionar al mensaje** con Tab y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como correo y no se puede retirar después de que se entregue. Si no aparece el selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros de equipo, y no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
