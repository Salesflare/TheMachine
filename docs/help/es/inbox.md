---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: abe194e7b469125f
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no se muestra si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si tienen fecha, también la fecha, además de incluir un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera después de cerrarse.

Los correos de Salesflare aparecen bajo el nombre del cliente y muestran el asunto igual que los de Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea marcada como hecha o como no necesaria, la fila sigue enlazando con ella e incluye esa etiqueta. En las demás fuentes, las tareas cerradas no aparecen.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas con una tarea o una promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En pantallas estrechas, **En espera** también puede aparecer ahí. En la lista **Pospuesta**, cada conversación muestra cuándo volverá debajo de su vista previa, empezando por la que volverá antes.

**Tarea** y **En espera** dependen de lo que quede pendiente, sin importar quién escribió el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecha o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o hazlo rápidamente, y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una, la fila vuelve a aparecer. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, coloca el cursor sobre una fila o selecciónala con el teclado y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, encontrarás ambas acciones en el encabezado, junto al menú **⋮** cuando esté disponible. Usa **Deshacer** después de cualquiera de las acciones o **Reabrir** en una conversación marcada como hecha.

Marcar una conversación como hecha o posponerla también hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, también se marca como hecha una conversación de correo. Un chat, como WhatsApp, Signal, Telegram o Slack, sigue en la bandeja de entrada hasta que marcas el propio chat como hecho.

Posponer una tarea solo pospone esa tarea, estés donde estés: en Tareas, Telegram, tu app de tareas o un chat. La conversación sigue en el lugar que le corresponda según sus mensajes, con una línea como «Tarea pospuesta hasta lun 09:00 · Enviar la presentación» debajo. Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve a aparecer cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, se distingue como nueva y muestra una línea que indica cuándo la pospusiste, como «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve a aparecer enseguida: en la parte superior, según la hora de ese mensaje y marcada como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta la hora indicada. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva a aparecer.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta mié 15:11», «Volvió de la pausa», «Se reanudó», «Marcada como hecha», «Reabierta» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde las marcaras (por ejemplo, «Hecha en Todoist» o «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo aparece una vez.

Una tarea completada sigue hecha, salvo que un mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva el hilo en Gmail y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero a través de las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra si puede determinar a qué chat pertenece. Cuando la conexión se actualiza, la vista previa se sustituye por el mensaje completo.

Los globos de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Los correos antiguos guardados pueden tardar en mostrar ese formato: The Machine los actualiza en segundo plano, empezando por los más recientes. En los correos, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En los correos, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se envía como respuesta al mensaje, no en un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios dejan un intervalo entre mensajes sucesivos o te piden que esperes.

Si abriste la conversación desde una tarea, la respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, la respuesta también puede contar cuando haya una única tarea pendiente clara vinculada al mensaje o al hilo de correo. **Abrir**, en el aviso de envío, te lleva a esa tarea si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta incluye archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestre **Enviando…**, ya será demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre ellos para verlos completos.

Si el borde de una tabla de correo aparece atenuado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, ve al botón para quitarlo con el tabulador y pulsa Intro.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo por sí solo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que consta como leído. La vista previa de la bandeja de entrada muestra la misma marca si el mensaje más reciente la tiene.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantén pulsado el mensaje en el móvil o ve a **Reaccionar al mensaje** con el tabulador y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede quitar después de entregarlo. Si no aparece ningún selector, el mensaje o la conexión no admite el envío de reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos los compañeros de equipo, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para retomar la lectura donde la dejaste.
