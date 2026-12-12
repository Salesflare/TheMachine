---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y consulta quién está esperando a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: c96b46204ef92f37
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada por defecto y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, con las más recientes primero.

Cada fila lleva a la tarea correspondiente en **Para ti**, aunque su notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta. Una promesa activa indica quién prometió qué y, si tiene fecha, cuándo, además de incluir un enlace a la promesa. Las tareas **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto tal como aparece en Gmail. En una conversación interna se muestra el nombre de la otra persona. Si el correo más reciente dio lugar a una tarea que se marcó como hecha o como no necesaria, la fila sigue enlazando a ella con esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, con las más recientes primero.
- **Tarea** muestra las conversaciones abiertas que tienen una tarea o una promesa que debes cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o un siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** aparecen en la misma fila. En una pantalla estrecha, desliza la fila hacia un lado para acceder a ellas. En la lista **Pospuesta**, debajo de la vista previa se indica cuándo volverá cada conversación, empezando por la que vuelve antes.

**Tarea** y **En espera** dependen de lo que aún está pendiente, independientemente de quién haya escrito el último mensaje. El selector de canal permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Marcar como hecha o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono se agrande o hazlo rápidamente; después, suelta. Si deslizas menos, la fila volverá a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una, la fila vuelve a su sitio. En una conversación pospuesta o hecha, desliza hacia la izquierda para recuperarla.

En el ordenador, coloca el cursor sobre una fila o selecciónala y elige **Marcar como hecha** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de las dos acciones o **Reabrir** en una conversación hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con sus [tareas](cards.md) abiertas vinculadas. **Marcar como hecha** cierra la conversación cuando ya no queda ninguna tarea vinculada abierta.

Al **Posponer** una tarea, también se pospone su conversación. Cuando todas las tareas abiertas de una conversación están en **Más tarde**, independientemente de cuándo se hayan pospuesto, la conversación aparece en **Pospuesta**, no en **Tarea** ni en **En espera**. Si vuelves a abrir o dejas de posponer la tarea, la conversación vuelve a aparecer.

Cuando termina el aplazamiento, la conversación y la tarea pospuesta vuelven cerca de la parte superior de sus listas. En la bandeja de entrada, la conversación se ordena según la hora a la que volvió y muestra esa hora. Hasta que la abras, aparecerá destacada como nueva, con una línea que indica cuándo la pospusiste, como «Pospuesta hace 3 días».

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo: «Pospuesta hasta el mié. a las 15:11», «Volvió del aplazamiento», «Dejaste de posponerla», «Marcada como hecha», «Reabierta» y «No hace falta». Esto también incluye sus tareas, independientemente de dónde decidieras qué hacer: el panel, Telegram, una IA conectada o tu app de tareas («Hecha en Todoist»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Un mensaje nuevo hace que la conversación y cualquier tarea pospuesta vinculada vuelvan a aparecer, sin esperar a que se revisen. Una tarea completada sigue hecha, a menos que el mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecha** archiva allí la conversación y **Posponer** la quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si has abierto una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los globos de chat y los correos dejan espacio entre párrafos. Un salto de línea sencillo empieza una línea nueva sin añadir espacio. Puede que los correos antiguos guardados tarden en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En los correos, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando esté contraído.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía en la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas se envían al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Elige **Cancelar**, junto a **Esperando para enviar**, para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje de texto sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En el ordenador, coloca el cursor sobre cualquiera de ellos para verlos completos.

Si el borde de una tabla de correo aparece difuminado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas por correo y WhatsApp, pulsa el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, pulsa la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, usa Tab para llegar al botón de quitar y pulsa Intro.

Si pegas texto junto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) muestra marcas de verificación dentro de círculos, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Coloca el cursor sobre un mensaje, mantén pulsado el mensaje en el móvil o usa el tabulador para llegar a **Reaccionar al mensaje** y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no se puede quitar una vez entregado. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién reaccionó y, si está disponible, cita una parte del mensaje.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Ahí verás quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, la información permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, y te excluye a ti y a la persona que ya aparece arriba. Revisa los destinatarios en el cuadro de respuesta para ver quién recibirá tu mensaje.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, en caso contrario, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo desde donde lo dejaste.
