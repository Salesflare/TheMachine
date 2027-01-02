---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién está esperando a quién.
covers: tab:conversations
code: machine/app/inbox.py, machine/app/archive_on_done.py, dashboard/todos-archive.js, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ad5e6e4d283846f0
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila incluye un enlace a la tarea correspondiente en **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Las promesas pendientes indican quién prometió qué y la fecha, si la hay, además de incluir un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que los de Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando a ella con esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Por hacer** muestra las conversaciones abiertas con una tarea o promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** indica debajo de la vista previa cuándo volverá cada conversación, empezando por la que volverá antes.

**Por hacer** y **En espera** se basan en lo que aún está pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y marcadas como hechas.

La opción **Trabajo** o **Personal** de la barra lateral también filtra la bandeja de entrada. Mientras haya una activa, una línea encima de las conversaciones lo indica, por ejemplo, **Solo trabajo**. Pulsa **Mostrar todo** para volver a ver todas las conversaciones.

Cada conversación se asigna a Trabajo o Personal según el tema, no solo según la cuenta en la que llegó. Un chat de WhatsApp con un compañero sobre una venta aparece en Trabajo; un chat familiar, en Personal. The Machine se basa en el área de las tareas de la conversación y en quién participa. Los grupos mixtos y los chats que no puede clasificar se quedan con la cuenta correspondiente. Los correos de una cuenta de trabajo siempre se asignan a Trabajo.

Para cambiarlo, abre la conversación y elige **Mover a Trabajo** o **Mover a Personal** en el menú **⋮**. La bandeja de entrada conserva tu elección. Solo cambia dónde aparece la conversación: las tareas mantienen su propia área y lo que ve tu equipo no cambia.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, un canal o un asunto. Puedes escribir solo el principio de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje coincidente más reciente de cada conversación. Abre un resultado y vuelve atrás para continuar la búsqueda donde la dejaste.

La búsqueda incluye las conversaciones abiertas, pospuestas y marcadas como hechas. Se mantienen los filtros de canal y de Trabajo o Personal. Si hay coincidencias fuera de esos filtros, elige **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño o hazlo rápidamente; después, suelta. Si el deslizamiento es más corto, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una, la fila vuelve a aparecer. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala con el teclado y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las acciones o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también marcas como hechas o pospones sus [tareas abiertas](cards.md) vinculadas. Completar la última tarea vinculada también marca como hecha una conversación de correo, salvo que haya un mensaje más reciente pendiente de revisar. Un chat, como los de WhatsApp, Signal, Telegram o Slack, permanece en la bandeja de entrada hasta que marques el chat como hecho.

Al posponer una tarea, solo se pospone esa tarea, independientemente de dónde lo hagas: en Tareas, Telegram, tu app de tareas o un chat. La conversación permanece donde la sitúan sus mensajes, con una línea como «Tarea pospuesta hasta el lun, 09:00 · Envía la presentación». Una tarea pospuesta no cuenta para **Por hacer** ni **En espera** hasta que vuelva.

Cuando termina el tiempo de aplazamiento de una conversación, vuelve a aparecer cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva e incluye una línea que indica cuándo la pospusiste, como «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve al instante: aparece arriba, según la hora de ese mensaje, y se muestra como nueva hasta que la abras. Las tareas pospuestas de esa conversación siguen pospuestas hasta su hora. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta el mié, 15:11», «Volvió de pospuesta», «Se quitó el aplazamiento», «Marcada como hecha», «Se volvió a abrir» y «No hace falta». Esto también incluye las tareas, independientemente de dónde tomaras la decisión («Hecha en Todoist», «Tarea pospuesta hasta el lun, 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue hecha, a menos que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva el hilo allí y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, y en Outlook y otras cuentas de correo, el cambio solo se aplica en The Machine.

## Archivar el correo de una tarea hecha

Primero se prueba en unas pocas Machines. Allí, al marcar como hecha la última [tarea](cards.md) de una conversación de correo, aparece la pregunta **Hecho. ¿También quieres archivar el correo?** Elige **Archivar** para quitar la conversación de la bandeja de entrada de Gmail o Outlook. Si dejas el mensaje o lo deslizas para quitarlo, seguirá allí.

Después de archivar dos veces, te ofrece hacerlo siempre. Si deslizas para quitarlo dos veces seguidas o lo ignoras cinco veces, no volverá a preguntarte durante 30 días. Puedes cambiarlo en **Ajustes**, **General**, **Archivar el correo cuando lo marque como hecho**: **Preguntar**, **Siempre** o **Nunca**. Con **Siempre**, marcar una tarea como hecha en Telegram también archiva el correo.

Una conversación permanece en la bandeja de entrada mientras tenga algo pendiente: otra tarea, incluso si está pospuesta, una promesa, una respuesta en borrador, programada o que se está enviando, o un mensaje más reciente que no hayas leído. Tu Machine lo comprueba de nuevo justo antes de mover nada. Si surge algo después de **Hecho y archivado.**, te avisa una vez de que el correo seguirá en la bandeja de entrada.

**Deshacer** y **Reabrir** restauran tanto la tarea como la conversación. Si entretanto moviste o eliminaste el correo por tu cuenta, se queda donde lo pusiste.

Funciona con Outlook si The Machine tiene permiso para enviar desde esa cuenta, y con Gmail solo si tu conexión ya tiene permiso para mover mensajes. En los demás casos, no te pregunta. **Marcar como hecha** en una conversación desde la bandeja de entrada tiene su propio botón: también la archiva en Gmail, incluso si has elegido **Nunca**.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en el menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra si puede saber a qué chat pertenece. El mensaje completo la sustituye cuando la conexión se pone al día.

Los archivos adjuntos de un mensaje de [LinkedIn](linkedin.md) aparecen debajo del texto. Selecciona uno para abrir la conversación en LinkedIn. Si el último mensaje solo contiene una foto, un GIF, un vídeo o un mensaje de voz, la vista previa de la bandeja de entrada indica qué se adjuntó.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En un correo, elige **Responder** o **Responder a todos**. En un chat en el que puedas contestar, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se envía al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te explica por qué.

En un Fleet de trabajo, puede aparecer una línea encima del cuadro para indicar que [un compañero acaba de hablar](team-graph.md#before-you-write-to-someone) con la persona a la que vas a responder.

La respuesta se envía al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si aún se está enviando. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Si abriste la conversación desde una tarea, la respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, también puede contar si hay una única tarea clara vinculada a la conversación. **Abrir** en el aviso de envío te lleva a esa tarea, si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta contiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima de cualquiera de ellos para verlos completos.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, pulsa la cámara para hacer una foto. Revisa la vista previa del archivo adjunto antes de enviarlo.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta llegar al botón para quitarlo y luego pulsa Intro.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, rellenas cuando se ha leído el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si el mensaje más reciente la tiene.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantenlo pulsado en el móvil o ve con Tab hasta **Reaccionar al mensaje** y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Para quitar tu reacción, abre el mismo selector y pulsa **Quitar reacción**, si la app lo permite. Gmail envía la reacción como un correo y no puedes retirarla una vez entregada. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

La reacción aparece como un emoji pequeño en la esquina del mensaje al que responde, también en las reacciones antiguas de WhatsApp. Si todavía no se muestra ese mensaje, la reacción aparecerá al cargar los mensajes anteriores.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. En una pantalla lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres, si se conocen, y usa sus direcciones en caso contrario. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
