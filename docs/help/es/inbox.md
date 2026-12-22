---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0beaa69510b71300
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, salvo que el título de la tarea ya empiece por «Esperando a». Una promesa abierta indica quién prometió qué y, si tiene fecha, también la fecha. Además, incluye un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto, como en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo generó una tarea que se marcó como hecha o como innecesaria, su fila sigue enlazando a ella e incluye esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene que responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de cada vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** dependen de lo que aún está pendiente, sin importar quién escribió el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

La opción **Trabajo** o **Personal** de la barra lateral también filtra la bandeja de entrada. Mientras una de ellas esté activada, aparece una línea encima de las conversaciones, como **Solo trabajo**. Pulsa **Mostrar todo** para volver a ver todas las conversaciones.

Cada conversación se clasifica como Trabajo o Personal según el tema, no solo según la cuenta en la que llegó. Un chat de WhatsApp con un compañero sobre un acuerdo aparece en Trabajo, y un chat familiar sigue en Personal. The Machine se basa en el ámbito de las tareas de la conversación y en quién participa. Los grupos mixtos y los chats cuyo ámbito no puede determinar se quedan en el de su cuenta. Los correos de una cuenta de trabajo siempre se clasifican como Trabajo.

Para cambiarlo, abre la conversación y elige **Mover a Trabajo** o **Mover a Personal** en el menú **⋮**. La bandeja de entrada recuerda tu elección. Solo cambia dónde aparece la conversación: sus tareas conservan su propio ámbito y lo que ve tu equipo no cambia.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, un canal o un asunto. Puedes escribir solo el comienzo de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje más reciente que coincide en cada conversación. Abre un resultado y vuelve para continuar la búsqueda donde la dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y hechas. Se siguen aplicando los filtros de canal y de Trabajo o Personal. Si hay coincidencias fuera de esos filtros, elige **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono se agrande o hazlo rápidamente y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a aparecer. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para volver a mostrarla.

En un ordenador, pasa el cursor por encima de una fila o selecciónala con el teclado y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Después de cualquiera de las dos acciones, usa **Deshacer**. También puedes elegir **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también haces lo mismo con sus [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, también se marca como hecha una conversación de correo. Un chat, como los de WhatsApp, Signal, Telegram o Slack, sigue en la bandeja de entrada hasta que lo marcas como hecho.

Al posponer una tarea, solo se pospone esa tarea, desde donde lo hagas: Tareas, Telegram, tu app de tareas o un chat. La conversación sigue donde la sitúan sus mensajes, con una línea como «Tarea pospuesta hasta lun 09:00 · Enviar la presentación». Las tareas pospuestas no cuentan para **Tarea** ni **En espera** hasta que vuelven a aparecer.

Cuando termina el aplazamiento de una conversación, vuelve a aparecer cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva e indica cuándo la pospusiste, por ejemplo: «Pospuesta hace 3 días».

Si alguien escribe en una conversación pospuesta, esta vuelve a aparecer enseguida: en la parte superior, ordenada según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas que contiene siguen pospuestas hasta que llegue su hora. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva a aparecer.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Conversación pospuesta hasta mié 15:11», «Volvió a aparecer», «Se quitó el aplazamiento», «Marcada como hecha», «Reabierta» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde las hayas gestionado («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue marcada como hecha, salvo que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva la conversación en Gmail y **Posponer** la saca de la bandeja de entrada de Gmail hasta que vuelva a aparecer. Sin ese permiso, y en Outlook y otras cuentas de correo, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si abriste una conversación desde otro sitio, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra si puede identificar a qué chat pertenece. Cuando la conexión se actualiza, la vista previa se sustituye por el mensaje completo.

Los archivos adjuntos de un mensaje de [LinkedIn](linkedin.md) aparecen debajo del texto. Selecciona uno para abrir la conversación en LinkedIn. Si el último mensaje solo contiene una foto, un GIF, un vídeo o un mensaje de voz, la vista previa de la bandeja de entrada indica qué se adjuntó.

Los chats y los correos dejan espacio entre párrafos. Un salto de línea simple empieza una línea nueva sin añadir espacio. Puede que los correos guardados hace tiempo tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En los correos, elige **Responder** o **Responder a todos**. En un chat en el que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, incluso si tú escribiste el último mensaje. En un mensaje directo de Slack, se envía al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te indica el motivo.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si aún se está enviando. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Si abriste la conversación desde una tarea, una respuesta enviada cuenta para esa tarea. Si la abriste desde la bandeja de entrada, también puede contar cuando hay una sola tarea claramente vinculada a la conversación. **Abrir**, en el aviso de envío, te lleva a esa tarea si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y su texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima de cualquiera de ellos para ver el texto completo.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos sobre la conversación. En la app para móvil, pulsa la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y luego Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises significan que se ha entregado y dos marcas resaltadas significan que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en su último mensaje.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantenlo pulsado en el móvil o ve con Tab a **Reaccionar al mensaje** y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una reacción tuya para quitarla, si la app lo permite. Gmail envía la reacción como correo y no se puede quitar una vez entregado. Si no aparece ningún selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

La reacción aparece como un emoji pequeño en una esquina del mensaje al que responde. También ocurre con las reacciones antiguas de WhatsApp. Si el mensaje aún no aparece, la reacción se mostrará cuando cargues los mensajes anteriores.

## Información de la conversación y participantes

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí verás quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos los compañeros de equipo, y te excluye a ti y a la persona que ya aparece en la parte superior. Comprueba los destinatarios en el cuadro de respuesta para ver quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para continuar donde lo dejaste.
