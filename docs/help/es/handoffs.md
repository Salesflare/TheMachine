---
title: Traspasos
area: fleet
summary: Comparte una tarea con un compañero o pásasela a su Machine desde la tarea con **Pasar…**. Haz seguimiento más tarde o recupérala.
covers: handoffs
code: fleet_requests.py, dashboard.html
order: 3
translated: 39a578de6d90a75f
---
## Pasar una tarea

1. En la tarea, abre **…**, luego **Pasar…** y elige **Un compañero**.
2. Elige a quién, comprueba qué se incluye (× excluye una parte) y añade una nota. No se incluye nada de una cuenta Personal ni de otra empresa.
3. Envíala. Su Machine se la muestra como una tarea.

Su Machine le envía una notificación al móvil o por Telegram. Si no tiene ninguna de estas opciones configurada, le envía un correo una sola vez con quién se la pasó, el título y un enlace. Consulta [Notificaciones](notifications.md).

También se incluye la conversación de Intercom. Si su Machine tiene acceso al mismo espacio de trabajo de Intercom, **Leer mensaje** la abre y su respuesta se envía de vuelta por Intercom. Si no, la tarea incluye un enlace a la conversación.

Mientras esperas, la tarea indica qué pediste y cuándo ("Se lo pediste a Pat el mar 3 nov: …"), solo si eso aporta algo al título. Aparece en **Vuelve más tarde**, con el estado «Con Pat · esperando» y una fecha para hacer seguimiento. **Hacer seguimiento ahora** redacta un breve mensaje para recordárselo a Pat; **Cambiar hora** cambia la fecha del seguimiento.

Si la Machine de Pat no puede enviarle notificaciones, la tarea indica «Pat no recibirá ninguna notificación. Avísale». Díselo tú. El aviso desaparece cuando activa las notificaciones.

La tarea vuelve arriba solo cuando hay algo que decidir: Pat ha respondido, la ha rechazado o terminado, el traspaso ha fallado o ha llegado una fecha límite. La fecha del seguimiento depende de la fecha de vencimiento: unas horas si vence hoy, el día laborable anterior si vence pronto, a la mañana siguiente si es urgente y, en los demás casos, en 3 días laborables.

Cuando vuelve para hacer seguimiento, indica «Sigue con Pat». **Hacer seguimiento ahora** redacta un breve mensaje para recordárselo a Pat en el mismo canal donde se lo pediste (Slack, WhatsApp, Telegram o correo), desde la tarea. No se envía nada hasta que elijas **Enviar**; entonces vuelve a quedar pendiente de Pat. Si ninguno de los servicios que has conectado permite escribirle a Pat, se abre el chat y te lo indica. **Recuperar** y **Pasar a otra persona** están en **…**, dentro de **Pasar…**.

El chat de la tarea muestra cuándo se envió («Pasada a la Machine de Pat · 14:02») y qué respuesta llegó: aceptada, rechazada (con su nota) o terminada. Si aún no ha respondido, ofrece **Marcar como hecho**, **Posponer** y **No hace falta**. Para recordárselo o recuperarla, díselo en el chat.

Si no se pudo enviar el traspaso, la tarea y su chat lo indican con **Reintentar**.

## Qué ve la otra persona

Solo esa tarea: lo que le pides, tu nota, la fecha de vencimiento y el contacto, y copias de los mensajes incluidos (hasta tres, sin archivos adjuntos). No ve tu correo ni tus otras tareas. Puede elegir **Aceptar** o **Rechazar**.

Cuando la acepta, pasa a ser su tarea. La tuya se marca como hecha o queda a la espera de su resultado si tiene un **Hecho cuando**. No trabajáis los dos en la misma tarea. Para que alguien la revise mientras sigue siendo tuya, usa [Pedir revisión](ask-to-review.md).

## Pasársela a otra persona

Mientras un compañero la tiene, la tarea lo indica en una línea («Con Pat · esperando»). En **…**, dentro de **Pasar…**, aparecen **Recuperar** y **Pasar a otra persona**. **Recuperar** vuelve a hacerla tuya: se avisa a la Machine de Pat y su respuesta deja de cambiarla.

**Pasar a otra persona** abre el formulario de traspaso. También puedes decirlo en el chat de la tarea («esta tarea debería ir a Kim»). La tarea indicará entonces «Sigue con Pat hasta que se la pases a Kim» y mostrará **Revisar traspaso a** Kim.

Cada tarea se pasa a cada compañero una sola vez: mientras Pat la tenga, elegir a Pat otra vez en el formulario sirve para hacer seguimiento. **Preguntar cómo va** redacta el mismo mensaje para recordárselo, con una nota tuya si añades una.

**Recuperar de** Pat está activado de forma predeterminada. Desactívalo para que ambos puedan tenerla. No se envía nada hasta que elijas **Pasar**. Se avisa a la Machine de Pat y desaparece su copia de la tarea.

## Si la rechaza

Puede explicar por qué: no le corresponde, ya está hecha o no tiene tiempo esta semana. Después, elige **Lo hago yo**, **Posponer** o **Marcar como hecho**, o **Pasar a otra persona** en **…**. Lo mismo ocurre si no responde a tiempo. **Lo hago yo** vuelve a crearla como tarea tuya, en Para ti.

## Alguien fuera de Network

Elige **Por correo**: tu Machine redacta un correo para que lo envíes. A medida que escribes, primero te sugiere personas de tu Fleet y luego de tu empresa. Añade una página de tarea para que puedan responder con un toque. Consulta [Páginas de tarea](task-pages.md).

Solo para tareas de trabajo. Marca lo que quieras incluir: unas líneas sobre la tarea, su borrador, enlaces y archivos. El contenido Personal y Solo tú queda fuera. **Preparar correo** añade el correo a la tarea: léelo y envíalo desde tu propio buzón. No se hace seguimiento.

Las tareas de Intercom o Slack no tienen un buzón propio, así que el correo se envía desde tu buzón de trabajo.

Después, la tarea queda pendiente como una promesa hasta que respondan que está hecha o la marques como hecha. El correo termina con «Hazte cargo de esto en tu propia Machine»: si se registran desde ese enlace, pueden unirse a tu Fleet y la tarea pasa a su Machine. Desactiva esa línea en **Ajustes**, dentro de Fleet.
