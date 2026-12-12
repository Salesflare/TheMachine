---
title: Bandeja de entrada
area: getting-started
summary: Lee y responde a correos y chats, y descubre quién espera a quién.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 41059f2b9651a951
---
## Qué muestra la bandeja de entrada

Abre **Bandeja de entrada** en la barra lateral. En el móvil, abre primero el menú. La bandeja de entrada está activada de forma predeterminada y solo tú puedes verla. Reúne las conversaciones de tus cuentas de correo y chat conectadas, empezando por las más recientes.

Cada fila enlaza con su tarea en **Para ti**, aunque la notificación esté programada para más adelante. Las tareas de **Esperando a otros** tienen su propia etiqueta, al igual que las promesas abiertas. Las tareas de **Parece hecha** no aparecen debajo de la conversación, ni siquiera cuando se cierran.

El correo de Salesflare aparece bajo el nombre del cliente, y el asunto se muestra igual que en Gmail. En una conversación interna aparece el nombre de la otra persona. Si el último correo generó una tarea marcada como hecha o como «No hace falta», la fila sigue enlazando con ella y muestra esa etiqueta. Otras fuentes no muestran las tareas cerradas.

- **Bandeja de entrada** muestra todas las conversaciones abiertas, empezando por las más recientes.
- **Tarea** muestra las conversaciones abiertas con una tarea o promesa que tienes que cumplir.
- **En espera** muestra las conversaciones abiertas en las que otra persona te debe una respuesta o un próximo paso.
- Abre **…** para ver **Pospuesta**, **Hecho** y **Todo**. La lista **Pospuesta** muestra debajo de la vista previa cuándo volverá cada conversación, empezando por la que volverá antes.

**Tarea** y **En espera** dependen de lo que siga pendiente, sin importar quién haya escrito el último mensaje. El selector de canales permite filtrar cualquier vista. **Todo** incluye las conversaciones abiertas, pospuestas y marcadas como hechas.

## Marcar como hecho o posponer

En el móvil, desliza una fila hacia la derecha para marcarla como hecha o hacia la izquierda para posponerla. Desliza hasta que el icono crezca o hazlo rápidamente, y luego suelta. Si deslizas menos, la fila vuelve a su sitio. Al posponer una conversación, se abre el selector de hora. Si lo cierras sin elegir una hora, la fila vuelve a su sitio. En una conversación pospuesta o marcada como hecha, desliza hacia la izquierda para recuperarla.

En un ordenador, pasa el cursor por una fila o selecciónala y elige **Marcar como hecho** o **Posponer**. En una conversación abierta, ambas acciones están en el encabezado, junto al menú **⋮** cuando aparece. Usa **Deshacer** después de cualquiera de estas acciones o **Reabrir** en una conversación marcada como hecha.

Al marcar una conversación como hecha o posponerla, también se hace lo mismo con las [tareas](cards.md) abiertas vinculadas. Al **Posponer** una tarea, también se pospone su conversación. **Marcar como hecho** cierra la conversación cuando ya no quedan tareas abiertas vinculadas. Al reabrir o recuperar una tarea pospuesta, también vuelve a aparecer la conversación.

Cuando termina el aplazamiento, la conversación y su tarea pospuesta vuelven cerca de la parte superior de sus listas. Si llega un mensaje nuevo, la conversación y las tareas pospuestas vinculadas vuelven a aparecer sin esperar a una revisión. Una tarea completada sigue marcada como hecha, a menos que el mensaje nuevo requiera que vuelvas a actuar.

Si tu conexión de Gmail ya tiene permiso para mover mensajes, **Marcar como hecho** archiva el hilo en Gmail, y **Posponer** lo quita de la bandeja de entrada de Gmail hasta que vuelva a aparecer. Sin ese permiso, el cambio solo se aplica en The Machine.

## Abrir y responder

Selecciona una conversación para abrirla. En una pantalla ancha, la lista permanece a la izquierda. En el móvil, usa la flecha para volver a la lista. Si abriste una conversación desde otro lugar, elige **Abrir en la bandeja de entrada** en su menú **⋮**, si está disponible.

Los mensajes de chat y los correos dejan espacio entre párrafos. Un salto de línea simple empieza una línea nueva sin añadir espacio. Los correos guardados hace tiempo pueden tardar en mostrar ese espaciado: The Machine los actualiza en segundo plano, empezando por los más recientes. En un correo, selecciona los tres puntos debajo de una respuesta para leer el historial citado cuando está plegado.

En un correo, elige **Responder** o **Responder a todos**. En un chat al que puedes responder, escribe en el cuadro de la parte inferior. Al pulsar **Enviar**, la respuesta se envía en la misma conversación. Si no puedes responder, la conversación te explica por qué.

Las respuestas empiezan a enviarse en cuanto pulsas **Enviar**, sin esperar a la siguiente sincronización de la bandeja de entrada. La respuesta muestra la hora cuando el servicio la confirma. Algunos servicios dejan pasar un tiempo entre mensajes sucesivos o te piden que esperes.

Elige **Cancelar** junto a **Esperando para enviar** para detener una respuesta. La respuesta se quita del hilo y el texto vuelve al cuadro de mensaje vacío. Si ya has empezado otro borrador o la respuesta tiene archivos, elige **Editar** para volver a abrir el borrador cancelado. Cuando la respuesta muestra **Enviando…**, ya es demasiado tarde para cancelarla desde aquí.

Al escribir en una conversación de WhatsApp o Signal, se envía un mensaje normal, sin citar uno anterior, tanto si abres el chat desde la bandeja de entrada como desde una tarea.

Los títulos largos de las conversaciones y los nombres de los remitentes se acortan para dejar espacio a los controles. En un ordenador, pasa el cursor por encima de cualquiera de ellos para verlos completos.

Si el borde de una tabla de correo aparece atenuado, significa que hay más columnas fuera de la vista. Desplázate horizontalmente dentro de la tabla para verlas.

En las respuestas de correo y WhatsApp, toca el clip para elegir un archivo, pega una captura en la respuesta con Ctrl+V (Cmd+V en un Mac) o suelta archivos en la conversación. En la app móvil, toca la cámara para hacer una foto. Comprueba la vista previa de los archivos adjuntos antes de enviar.

Suelta los archivos cuando aparezca **Suelta para adjuntar** en el centro de la conversación. Para quitar un archivo adjunto, usa la × de la esquina superior derecha. Con el teclado, pulsa Tab hasta el botón para quitarlo y luego Enter.

Si pegas texto con una imagen, el texto se añade a la respuesta. La imagen solo se adjunta si está en el portapapeles como archivo. Un enlace a una imagen no adjunta ningún archivo.

En tus mensajes de WhatsApp, una marca gris significa que se ha enviado el mensaje, dos marcas grises significan que se ha entregado y dos marcas resaltadas significan que se ha leído. Si no se conoce el estado, solo se muestra la hora. Abrir el chat aquí no envía una confirmación de lectura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa marcas de verificación dentro de un círculo, que se rellenan cuando se lee el mensaje. [Telegram](telegram-chats.md) usa una marca para indicar que se ha enviado y dos para indicar que se ha leído. [LinkedIn](linkedin.md) muestra **Visto** debajo del último mensaje que indica como leído. La vista previa de la bandeja de entrada muestra la misma marca cuando aparece en el mensaje más reciente.

## Reaccionar a un mensaje

Pasa el cursor por un mensaje, manténlo pulsado en el móvil o ve hasta **Reaccionar al mensaje** con el tabulador y pulsa Enter. Elige un emoji o abre **Más reacciones**. Pulsa Escape para cerrar el selector con el teclado.

Vuelve a elegir una de tus propias reacciones para quitarla, si la app lo permite. Gmail envía la reacción como un correo y no permite retirarla después de entregarla. Si no aparece el selector, el mensaje o la conexión no permite enviar reacciones desde aquí.

Si no se muestra el mensaje original, aparece una línea breve que indica quién reaccionó y cita parte del mensaje, si está disponible.

## Información de la conversación y personas

Abre **Información de la conversación** desde el encabezado o el menú **⋮**. Aquí puedes ver quién participa en la conversación y las tareas, fotos, archivos y enlaces relacionados. Si la pantalla es lo bastante ancha, se mantiene abierta a la derecha de la conversación.

En los correos de Salesflare, el encabezado de la conversación y **Información de la conversación** muestran el mismo cliente que la bandeja de entrada. **Personas** muestra a los demás participantes, incluidos tus compañeros, pero no te incluye a ti ni a la persona que ya aparece arriba. Comprueba los destinatarios en el cuadro de respuesta para saber quién la recibirá.

En otros correos con varios participantes, el encabezado de la conversación muestra sus nombres cuando se conocen y, si no, sus direcciones. **Información de la conversación** muestra la dirección de cada participante.

Selecciona el nombre o la foto de una persona en un mensaje o en **Información de la conversación** para ver su [perfil](people.md) o sus datos de contacto. Vuelve atrás para seguir leyendo donde lo dejaste.
