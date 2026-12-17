---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde correos y chats, y descubre quién espera una respuesta de quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ea473693a2d8c289
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, ordenadas de más recientes a más antiguas.

Cada fila lleva a la tarea correspondiente en **Para ti**, aunque su notificación esté programada para más tarde. Las tareas de **Esperando a otros** tienen su propia etiqueta, que no se muestra si el título de la tarea ya empieza por «Esperando a». Una promesa abierta indica quién prometió qué y, si tiene fecha, también la muestra, junto con un enlace a la promesa. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

Los correos de Salesflare aparecen con el nombre del cliente y el asunto, igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo dio lugar a una tarea que se marcó como hecha o como no necesaria, su fila sigue enlazando a ella con esa etiqueta. Las demás fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, de más recientes a más antiguas.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes pendiente.
- **En espera** muestra las conversaciones abiertas en las que alguien tiene pendiente responderte o dar el siguiente paso.
- **Pospuesta**, **Hecho** y **Todo** están en el botón **⋯** al final de la fila. Cuando eliges una opción, el botón muestra su nombre. En una pantalla estrecha, **En espera** también puede aparecer ahí. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la más próxima.

**Tarea** y **En espera** se basan en lo que sigue pendiente, independientemente de quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y hechas.

## Buscar

Selecciona la lupa en el encabezado de la bandeja de entrada y empieza a escribir un nombre, canal o asunto. Basta con escribir el comienzo de cada palabra. La búsqueda también encuentra palabras en los mensajes y muestra el mensaje coincidente más reciente de cada conversación. Abre un resultado y vuelve atrás para seguir buscando desde donde lo dejaste.

La búsqueda incluye conversaciones abiertas, pospuestas y hechas. Se siguen aplicando los filtros de canal y de Trabajo o Personal. Si hay coincidencias fuera de esos filtros, elige **Buscar en todas partes** para quitarlos.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono aumente de tamaño o hazlo rápidamente; después, suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a aparecer. En una conversación pospuesta o hecha, deslízala hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas opciones están en el encabezado, junto al menú **⋮**, si se muestra. Usa **Deshacer** después de cualquiera de las acciones o **Reabrir** en una conversación hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con las [tareas](cards.md) abiertas vinculadas. Al completar la última tarea vinculada, una conversación de correo también se marca como hecha. Un chat, como los de WhatsApp, Signal, Telegram o Slack, sigue en la bandeja de entrada hasta que marcas el chat como hecho.

Al posponer una tarea, solo se pospone la tarea, estés donde estés: en Tareas, Telegram, la app de tareas o un chat. La conversación sigue donde la sitúan sus mensajes y muestra una línea como «Tarea pospuesta hasta lun 09:00 · Envía la presentación». Una tarea pospuesta no cuenta para **Tarea** ni **En espera** hasta que vuelva a aparecer.

Cuando termina el tiempo de aplazamiento de una conversación, vuelve cerca de la parte superior de la bandeja de entrada. Se coloca según la hora a la que volvió y muestra esa hora. Hasta que la abras, destaca como nueva y muestra cuándo la pospusiste, por ejemplo: «Pospuesta hace 3 días».

Si otra persona escribe en una conversación pospuesta, esta vuelve de inmediato: aparece arriba, según la hora de ese mensaje, y como nueva hasta que la abras. Las tareas pospuestas vinculadas siguen pospuestas hasta la hora indicada. Tus propios mensajes, reacciones y avisos automáticos no hacen que vuelva.

Al abrir una conversación, verás entre sus mensajes lo que hiciste y cuándo lo hiciste: «Conversación pospuesta hasta mié 15:11», «Volvió de la lista de pospuestas», «Se quitó el aplazamiento», «Marcada como hecha», «Se reabrió» y «No hace falta». También se muestran las acciones de sus tareas, independientemente de dónde las hicieras («Hecha en Todoist», «Tarea pospuesta hasta lun 09:00»). Si tu app de tareas repite un cambio, solo se muestra una vez.

Una tarea completada sigue hecha, salvo que un mensaje nuevo requiera que vuelvas a ocuparte de ella.

Si tu conexión con Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista se mantiene a la izquierda. En el móvil, usa la flecha hacia atrás para volver a la lista. Si abriste una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Si un mensaje de LinkedIn, X o Teams llegó primero mediante las [Notificaciones de Android](android.md), puede aparecer una vista previa con una etiqueta al final de la conversación. Tu Machine solo la muestra cuando puede identificar a qué chat pertenece. El mensaje completo la sustituye cuando se actualiza la conexión.

Los globos de chat y los correos dejan espacio entre párrafos. Un solo salto de línea empieza una línea nueva sin dejar espacio. Puede que los correos antiguos guardados tarden en mostrar ese espacio: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando está contraído.

Para responder a un correo, elige **Responder** o **Responder a todos**. En un chat al que puedas responder, escribe en el cuadro de abajo. Al pulsar **Enviar**, la respuesta se envía a la misma conversación, aunque el último mensaje lo hayas escrito tú. En un mensaje directo de Slack, se envía al mensaje en sí, no a un hilo. Si no puedes responder, la conversación te indica el motivo.

Las respuestas empiezan a enviarse al pulsar **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. Cierra y vuelve a abrir la conversación para ver la respuesta y comprobar si aún se está enviando. La respuesta muestra la hora cuando el servicio confirma el envío. Algunos servicios espacian los mensajes sucesivos o te piden que esperes.

Si abriste la conversación desde una tarea, la respuesta enviada cuenta para esa tarea. Desde la bandeja de entrada, también puede contar si hay una sola tarea claramente vinculada a la conversación. **Abrir** en el aviso de envío te lleva a esa tarea, si la hay.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta desaparece del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya empezaste otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima para verlos completos.

Un borde difuminado en una tabla de correo indica que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura de pantalla en la respuesta con Ctrl+V (Cmd+V en un Mac) o arrastra archivos a la conversación. En la app para móvil, toca la cámara para hacer una foto. Revisa la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, ve con el tabulador al botón para quitarlo y pulsa Intro.

Al pegar texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca si aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por encima de un mensaje, mantenlo pulsado en el móvil o ve con el tabulador a **Reaccionar al mensaje** y pulsa Intro. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no permite quitarla después de entregarla. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, una línea breve indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Muestra quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, permanece abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra al resto de participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para ver quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres, si se conocen, y sus direcciones en caso contrario. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para continuar donde lo dejaste.
