---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 6a30f9ad87314bf6
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Una tarea en **Esperando a otros** tiene su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Una promesa abierta indica quién prometió qué y, si tiene fecha, también la muestra, con un enlace a la promesa. Las tareas de **Parece hecha** no aparecen bajo la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo generó una tarea que se marcó como hecha o como no necesaria, la fila sigue enlazando a ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o una promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o un siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están dentro del botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de cada vista previa cuándo volverá cada conversación, empezando por la que volverá antes.

**Tarea** y **En espera** se basan en lo que todavía está pendiente, sin importar quién escribió el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y completadas.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, un canal o un asunto. Puedes escribir solo el comienzo de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje coincidente más reciente de cada conversación. Abre un resultado y vuelve atrás para seguir buscando donde lo dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y completadas. Los filtros de canal y de Trabajo o Personal siguen aplicándose. Si hay coincidencias fuera de esos filtros, selecciona **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o desliza rápidamente, y suelta. Con un deslizamiento más corto, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir ninguna, la fila vuelve a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las acciones, o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, también se marca como hecha la conversación de correo. Un chat, como los de WhatsApp, Signal, Telegram o Slack, permanece en la bandeja de entrada hasta que marcas el chat como hecho.

Al posponer una tarea, solo se pospone esa tarea, dondequiera que lo hagas: en Tareas, Telegram, tu app de tareas o un chat. La conversación permanece donde la sitúan sus mensajes, con una línea debajo que indica algo como «Tarea pospuesta hasta lun 09:00 · Envía la presentación». Una tarea pospuesta no cuenta para **Tarea** ni para **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, aparece como nueva y destaca con una línea que indica cuándo la pospusiste, como «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve de inmediato: aparece arriba, según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta que llegue su hora. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo lo hiciste: «Conversación pospuesta hasta mié 15:11», «Se ha recuperado del aplazamiento», «Se ha quitado el aplazamiento», «Marcada como hecha», «Se ha vuelto a abrir» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde tomaras la decisión («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo aparece una vez.

Una tarea completada sigue marcada como hecha, a menos que un mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva allí el hilo y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante las [Notificaciones de Android](android.md), al final de la conversación puede aparecer una vista previa con una etiqueta. Tu Machine solo la muestra si puede saber a qué chat pertenece. El mensaje completo la sustituye cuando se actualiza la conexión.

Los archivos adjuntos de un mensaje de [LinkedIn](linkedin.md) aparecen debajo del texto. Selecciona uno para abrir la conversación en LinkedIn. Si el último mensaje es solo una foto, un GIF, un vídeo o un mensaje de voz, la vista previa de la bandeja de entrada indica qué se adjuntó.

Los chats y los correos dejan espacio entre párrafos. Un salto de línea simple empieza una línea nueva sin añadir espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado si está contraído.

En un correo, elige **Responder** o **Responder a todos**. En un chat en el que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque hayas escrito tú el último mensaje. En un mensaje directo de Slack, se envía al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si todavía se está enviando. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios dejan pasar tiempo entre mensajes sucesivos o te piden que esperes.

Si abriste la conversación desde una tarea, una respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, también puede contar si hay una sola tarea claramente vinculada a la conversación. **Abrir** en el aviso de envío te lleva a esa tarea, si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestre **Enviando…**, ya será demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre cualquiera de ellos para ver el nombre completo.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta los archivos en la conversación. En la app del móvil, toca la cámara para hacer una foto. Comprueba la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y, después, pulsa Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el último mensaje.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantén pulsado el mensaje en el móvil o ve con el tabulador hasta **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no permite quitarla después de entregarla. Si no aparece ningún selector, significa que el mensaje o la conexión no permiten enviar reacciones aquí.

Si no se muestra el mensaje original, una línea breve indica quién ha reaccionado y, si está disponible, cita parte del mensaje.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla tiene suficiente anchura, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, y te excluye a ti y a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
