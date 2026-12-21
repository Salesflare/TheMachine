---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y consulta quién está esperando a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: a95102850cf64b17
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no se muestra si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si tienen fecha, también la fecha, con un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen bajo el nombre del cliente y muestran el asunto igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo generó una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando con ella y muestra esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En pantallas estrechas, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra cuándo volverá cada conversación debajo de su vista previa, empezando por la que volverá antes.

**Tarea** y **En espera** dependen de lo que aún esté pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

La opción **Trabajo** o **Personal** de la barra lateral también filtra la bandeja de entrada. Mientras una de ellas esté activada, aparecerá una línea encima de las conversaciones, como **Solo trabajo**. Toca **Mostrar todo** para volver a ver todas las conversaciones.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, canal o asunto. Puedes escribir solo el principio de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje coincidente más reciente de cada conversación. Abre un resultado y vuelve atrás para seguir buscando desde donde lo dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y hechas. Los filtros de canal y de Trabajo o Personal siguen aplicándose. Si hay coincidencias fuera de esos filtros, selecciona **Buscar en todas partes** para quitarlos.

## Marcar como hecha o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño, o hazlo rápidamente, y suelta. Si deslizas menos, la fila volverá a su sitio. Al posponer, se abre el selector de hora; si lo cierras sin elegir ninguna, la fila vuelve a aparecer. En una conversación pospuesta o hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Después de cualquiera de las dos acciones, usa **Deshacer**. También puedes elegir **Reabrir** en una conversación hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, también se marca como hecha una conversación de correo. Un chat, como WhatsApp, Signal, Telegram o Slack, permanece en la bandeja de entrada hasta que lo marques como hecho.

Al posponer una tarea, solo se pospone esa tarea, independientemente de dónde lo hagas: en Tareas, Telegram, tu app de tareas o un chat. La conversación permanece donde la sitúen sus mensajes y muestra debajo una línea como «Tarea pospuesta hasta lun. 09:00 · Envía la presentación». Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, se destaca como nueva y muestra cuándo la pospusiste, por ejemplo: «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve enseguida: aparece arriba, según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta que llegue su hora. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes las acciones que realizaste y cuándo las realizaste: «Conversación pospuesta hasta mié. 15:11», «Volvió de la lista de pospuestas», «La reactivaste», «Marcada como hecha», «La reabriste» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde hayas elegido la acción («Hecha en Todoist», «Tarea pospuesta hasta lun. 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue hecha, a menos que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva el hilo en Gmail y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si abriste una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero a través de las [Notificaciones de Android](android.md), puede aparecer una vista previa etiquetada al final de la conversación. Tu Machine solo la muestra cuando puede identificar a qué chat pertenece. Cuando se actualiza la conexión, la vista previa se sustituye por el mensaje completo.

Los archivos adjuntos de un mensaje de [LinkedIn](linkedin.md) aparecen debajo del texto. Selecciona uno para abrir la conversación en LinkedIn. Si el último mensaje es solo una foto, un GIF, un vídeo o un mensaje de voz, la vista previa de la bandeja de entrada indica qué se adjuntó.

Los bocadillos de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin dejar espacio. Es posible que los correos antiguos guardados tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

En los correos, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se envía como respuesta al mensaje, no en un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si aún se está enviando. La hora de la respuesta aparece cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes consecutivos o te piden que esperes.

Si abriste la conversación desde una tarea, una respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, también puede contar cuando hay una única tarea claramente vinculada a la conversación. **Abrir** en el aviso de envío te lleva a esa tarea, si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre cualquiera de ellos para verlo completo.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, ve al botón para quitarlo con el tabulador y pulsa Intro.

Al pegar texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellena cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando el mensaje más reciente tiene una.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantenlo pulsado en el móvil o ve con el tabulador a **Reaccionar al mensaje** y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede retirar una vez entregado. Si no aparece el selector, el mensaje o la conexión no permiten enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita una parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra al resto de participantes, incluidos tus compañeros, y te excluye a ti y a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para retomar la lectura donde la dejaste.
