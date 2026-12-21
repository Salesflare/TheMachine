---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e75b80f0b2ccfa7b
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si tiene fecha, cuándo, además de incluir un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En las conversaciones internas aparece el nombre de la otra persona. Si el correo más reciente generó una tarea que se marcó como hecha o como innecesaria, la fila sigue enlazando con ella e incluye esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En pantallas estrechas, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de cada vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** dependen de lo que aún está pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales filtra cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

Las opciones **Trabajo** y **Personal** de la barra lateral también filtran la bandeja de entrada. Al activar una, aparece una línea encima de las conversaciones para indicarlo, como **Solo trabajo**. Pulsa **Mostrar todo** para volver a ver todas las conversaciones.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, canal o asunto. Puedes escribir solo el principio de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje coincidente más reciente de cada conversación. Abre un resultado y vuelve atrás para seguir buscando desde donde lo dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y hechas. Se mantienen los filtros de canal y de Trabajo o Personal. Si hay coincidencias fuera de esos filtros, selecciona **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño o hazlo rápidamente y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer una conversación, se abre el selector de hora. Si lo cierras sin elegir una, la fila vuelve a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala con el teclado y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, encontrarás ambas opciones en el encabezado, junto al menú **⋮** cuando aparezca. Usa **Deshacer** después de cualquiera de las dos acciones o **Reabrir** en una conversación marcada como hecha.

Marcar una conversación como hecha o posponerla también hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, también se marca como hecha la conversación de correo. Un chat, como WhatsApp, Signal, Telegram o Slack, permanece en la bandeja de entrada hasta que lo marques como hecho.

Posponer una tarea solo pospone esa tarea, estés donde estés: en Tareas, Telegram, tu app de tareas o un chat. La conversación permanece donde la sitúan sus mensajes y muestra una línea como «Tarea pospuesta hasta lun 09:00 · Enviar la presentación». Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se ordena según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva y muestra una línea que indica cuándo la pospusiste, como «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve enseguida: aparece en la parte superior, ordenada por la hora del mensaje, y sigue marcada como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta que llegue su hora. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta mié 15:11», «Volvió de la lista de pospuestas», «Se quitó el aplazamiento», «Marcada como hecha», «Se volvió a abrir» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde tomaras la decisión («Hecho en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada seguirá marcada como hecha, a menos que un mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva allí la conversación y **Posponer** la quita de la bandeja de entrada de Gmail hasta que vuelva. Si no tiene ese permiso, y en Outlook y otras cuentas de correo, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si abriste una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra si puede identificar a qué chat pertenece. Cuando la conexión se actualice, la vista previa se sustituirá por el mensaje completo.

Los archivos adjuntos de un mensaje de [LinkedIn](linkedin.md) aparecen debajo del texto. Selecciona uno para abrir la conversación en LinkedIn. Si el mensaje más reciente solo contiene una foto, un GIF, un vídeo o un mensaje de voz, la vista previa de la bandeja de entrada indica qué se ha adjuntado.

Los chats y los correos dejan espacio entre párrafos. Un salto de línea crea una línea nueva sin añadir espacio. Puede que los correos antiguos guardados tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté plegado.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, incluso si tú escribiste el último mensaje. En un mensaje directo de Slack, se envía al mensaje, no a un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si todavía se está enviando. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios dejan un intervalo entre mensajes consecutivos o te piden que esperes.

Si abriste la conversación desde una tarea, una respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, también puede contar cuando haya una sola tarea claramente vinculada a la conversación. **Abrir** en el aviso de envío te lleva a esa tarea, si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos de conversación y los nombres de remitente largos se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móviles, pulsa la cámara para hacer una foto. Comprueba la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón de quitar y luego Enter.

Al pegar texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de círculos, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si el mensaje más reciente tiene una.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantén pulsado el mensaje en el móvil o ve con el tabulador hasta **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede quitar después de que se entregue. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí verás quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros de equipo, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres si se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
