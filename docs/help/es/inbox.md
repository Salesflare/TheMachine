---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién espera respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0b7f719fcb17cd1c
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque su notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si la tienen, su fecha, además de incluir un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que los de Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando con ella e incluye esa etiqueta. En las demás fuentes, las tareas cerradas no aparecen.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que atender.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene pendiente responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En pantallas estrechas, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** dependen de lo que aún está pendiente, sin importar quién escribió el último mensaje. El selector de canal permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, canal o asunto. Puedes escribir solo el comienzo de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje más reciente que coincide en cada conversación. Abre un resultado y vuelve atrás para seguir buscando donde lo dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y hechas. Los filtros de canal y Trabajo o Personal siguen aplicándose. Si hay coincidencias fuera de esos filtros, selecciona **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono se agrande, o hazlo rápidamente, y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora; si lo cierras sin elegir ninguna, la fila vuelve a aparecer. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Puedes **Deshacer** cualquiera de las dos acciones o **Reabrir** una conversación marcada como hecha.

Marcar una conversación como hecha o posponerla hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, también se marca como hecha la conversación de correo. Un chat, como los de WhatsApp, Signal, Telegram o Slack, permanece en la bandeja de entrada hasta que marcas el chat como hecho.

Posponer una tarea solo pospone esa tarea, da igual dónde lo hagas: en Tareas, Telegram, tu app de tareas o un chat. La conversación permanece donde corresponda según sus mensajes, con una línea debajo como «Tarea pospuesta hasta lun, 09:00 · Enviar la presentación». Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva a estar activa.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destacará como nueva y mostrará cuándo la pospusiste, por ejemplo: «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve enseguida: aparece arriba, según la hora del mensaje, y como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta la hora indicada. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta mié, 15:11», «Volvió a estar activa», «Se quitó el aplazamiento», «Marcada como hecha», «Se volvió a abrir» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde tomaras la decisión («Hecho en Todoist», «Tarea pospuesta hasta lun, 09:00»). Si tu app de tareas repite un cambio, solo aparece una vez.

Una tarea completada sigue marcada como hecha, salvo que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, cuando esté disponible.

Si recibiste un mensaje de LinkedIn, X o Teams primero a través de las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra si puede identificar a qué chat pertenece. El mensaje completo la sustituye cuando se actualiza la conexión.

Los globos de chat y los correos dejan espacio entre párrafos. Un solo salto de línea empieza otra línea sin añadir espacio. Puede que los correos antiguos guardados tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque hayas escrito tú el último mensaje. En un mensaje directo de Slack, se envía al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Si abriste la conversación desde una tarea, la respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, una respuesta también puede contar cuando hay una sola tarea pendiente claramente vinculada al mensaje o al hilo de correo. **Abrir**, en el aviso de envío, te lleva a esa tarea si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestre **Enviando…**, ya no podrás cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre cualquiera de ellos para verlos completos.

Si el borde de una tabla de correo aparece atenuado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos hasta la conversación. En la app para móvil, toca la cámara para hacer una foto. Comprueba la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y, después, Enter.

Si pegas texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca de verificación gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si no se conoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) muestra una marca para los mensajes enviados y dos para los leídos. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantenlo pulsado en el móvil o ve con el tabulador hasta **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no permite quitarla después de que se haya entregado. Si no aparece el selector, significa que el mensaje o la conexión no permiten enviar reacciones aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y participantes

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluido el equipo, pero te excluye a ti y a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres si se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para continuar desde donde estabas leyendo.
