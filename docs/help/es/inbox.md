---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 3a37945628e129f1
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con la tarea correspondiente en **Para ti**, aunque su notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no aparece si el título de la tarea ya empieza por «Esperando a». Las promesas abiertas indican quién prometió qué y, si tienen fecha, también la fecha, con un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y muestran el asunto, igual que los de Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo generó una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando con ella e incluye esa etiqueta. En otras fuentes, las tareas cerradas no aparecen.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o promesa que debes atender.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o un siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯**, al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra cuándo volverá cada conversación debajo de su vista previa, empezando por la que volverá antes.

**Tarea** y **En espera** dependen de lo que aún esté pendiente, sin importar quién haya escrito el último mensaje. El selector de canal permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

La opción **Trabajo** o **Personal** de la barra lateral también filtra la bandeja de entrada. Cuando una está activa, aparece una línea encima de las conversaciones, por ejemplo, **Solo trabajo**. Pulsa **Mostrar todo** para volver a ver todas las conversaciones.

Las conversaciones se clasifican como Trabajo o Personal según el tema, no solo según la cuenta en la que llegaron. Un chat de WhatsApp con un compañero sobre un acuerdo aparece en Trabajo, y un chat familiar se queda en Personal. The Machine tiene en cuenta el área de las tareas de la conversación y quién participa en ella. Los grupos mixtos y los chats que no puede clasificar se quedan en el área de su cuenta. Los correos de una cuenta de trabajo siempre se clasifican como Trabajo.

Para cambiarlo, abre la conversación y elige **Mover a Trabajo** o **Mover a Personal** en el menú **⋮**. La bandeja de entrada guarda tu elección. Solo cambia dónde aparece la conversación: sus tareas mantienen su propia área y lo que ve tu equipo no cambia.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, canal o asunto. Puedes escribir solo el principio de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje más reciente que coincide en cada conversación. Abre un resultado y vuelve atrás para seguir buscando donde lo dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y hechas. Se mantienen los filtros de canal y de Trabajo o Personal. Si hay coincidencias fuera de esos filtros, elige **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono se agrande o hazlo rápidamente y suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer una conversación, se abre el selector de hora; si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o hecha, desliza hacia la izquierda para que vuelva.

En un ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las dos acciones o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas abiertas](cards.md) vinculadas. Al completar la última tarea vinculada, también se marca como hecha la conversación de correo. Los chats, como los de WhatsApp, Signal, Telegram o Slack, siguen en la bandeja de entrada hasta que marcas el chat como hecho.

Al posponer una tarea, solo se pospone esa tarea, sin importar dónde lo hagas: en Tareas, Telegram, tu app de tareas o un chat. La conversación se queda donde la sitúan sus mensajes y aparece debajo una línea como «Tarea pospuesta hasta lun 09:00 · Enviar la presentación». Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva.

Cuando termina el aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva y muestra una línea con cuándo la pospusiste, como «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve enseguida: aparece arriba, según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas que contiene siguen pospuestas hasta la hora indicada. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, aparecen entre sus mensajes las acciones que realizaste y la hora a la que las hiciste: «Conversación pospuesta hasta mié 15:11», «Volvió de la lista de pospuestas», «Quitaste el aplazamiento», «Marcada como hecha», «Reabierta» y «No hace falta». Esto también se aplica a sus tareas, sin importar dónde elegiste la opción («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo aparece una vez.

Una tarea completada sigue hecha, salvo que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail y **Posponer** lo saca de la bandeja de entrada de Gmail hasta que vuelva. Si no tiene ese permiso, o si usas Outlook u otra cuenta de correo, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en el menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra cuando puede identificar a qué chat pertenece. El mensaje completo la sustituye cuando la conexión se actualiza.

Los archivos adjuntos de un mensaje de [LinkedIn](linkedin.md) aparecen debajo del texto. Selecciona uno para abrir la conversación en LinkedIn. Si el último mensaje es solo una foto, un GIF, un vídeo o un mensaje de voz, la vista previa de la bandeja de entrada indica qué se adjuntó.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Los correos guardados hace tiempo pueden tardar en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En los correos, selecciona los tres puntos debajo de una respuesta para leer el historial citado si está contraído.

En los correos, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque tú hayas escrito el último mensaje. En un mensaje directo de Slack, se envía como respuesta al mensaje, no como respuesta en un hilo. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a que se sincronice la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si todavía se está enviando. La respuesta muestra la hora cuando el servicio confirma que se ha enviado. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Si has abierto la conversación desde una tarea, una respuesta enviada cuenta para esa tarea. Si la abres desde la bandeja de entrada, también puede contar si hay una sola tarea vinculada y clara. **Abrir** en el aviso de envío te lleva a esa tarea, si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta incluye archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje sin citar otro anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de conversaciones y los nombres de remitentes se acortan para dejar espacio a los controles. En un ordenador, coloca el cursor sobre ellos para verlos completos.

Un borde atenuado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app móvil, pulsa la cámara para hacer una foto. Comprueba la vista previa de los archivos adjuntos antes de enviarlos.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, usa Tab para ir al botón de eliminar y pulsa Enter.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo por sí solo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises significan que se ha entregado y dos marcas resaltadas significan que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el último mensaje.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantén pulsado en el móvil o ve a **Reaccionar al mensaje** con Tab y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como correo y no permite quitarla una vez entregada. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, y no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién recibirá tu respuesta.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
