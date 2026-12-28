---
title: Traspasos
area: fleet
summary: Comparte una tarea con un compañero o pásasela a su Machine con **Pasar…**. Haz seguimiento más tarde o recupérala.
covers: handoffs
code: machine/fleet/requests.py, dashboard.html
order: 3
translated: efc4d69a7602820e
---
## Pasar una tarea

1. En la tarea, abre **…**, después **Pasar…** y elige **Un compañero**.
2. Elige a quién, revisa qué se comparte (× excluye una parte) y añade una nota. No se comparte nada de una cuenta Personal ni de otra empresa.
3. Envíala. Su Machine se la muestra como una tarea.

Su Machine le avisa en el móvil o por Telegram. Si no tiene ninguna de esas opciones configuradas, le envía un único correo con quién se la pasó, el título y un enlace. Consulta [Notificaciones](notifications.md).

También se comparte la conversación de Intercom. Si su Machine tiene acceso al mismo espacio de trabajo de Intercom, **Leer mensaje** la abre y su respuesta se envía por Intercom. Si no, la tarea incluye un enlace a la conversación.

Mientras esperas, la tarea indica qué pediste y cuándo ("Se lo pediste a Pat el mar 3 nov: …"), solo si eso aporta información al título. Aparece en **Vuelve más tarde**, con el estado "Con Pat · esperando" y una fecha de seguimiento. **Hacer seguimiento ahora** prepara un breve recordatorio para que se lo envíes a Pat; **Cambiar hora** cambia la fecha de seguimiento.

Si la Machine de Pat no puede avisarle, la tarea indica "Pat no recibirá ningún aviso. Avísale tú". Díselo tú por otra vía. El mensaje desaparece cuando active las notificaciones.

La tarea vuelve a aparecer arriba solo cuando hay algo que decidir: Pat ha respondido, la ha rechazado o la ha terminado, el traspaso ha fallado o ha llegado una fecha límite. El seguimiento depende de la fecha de vencimiento: al cabo de unas horas si vence hoy, el día laborable anterior si vence pronto, a la mañana siguiente si es urgente y, en los demás casos, en 3 días laborables.

Cuando vuelva para que hagas seguimiento, indicará "Sigue con Pat". **Hacer seguimiento ahora** prepara un breve recordatorio para Pat en el lugar donde se lo pediste (Slack, WhatsApp, Telegram o correo), desde la tarea. No se envía nada hasta que elijas **Enviar**; después, vuelve a quedar a la espera de Pat. Si no tienes conectada ninguna opción para escribirle, se abre el chat y te lo indica. **Recuperar** y **Pasar a otra persona** están en **…**, después de **Pasar…**.

El chat de la tarea muestra cuándo se envió ("Se pasó a la Machine de Pat · 14:02") y qué respuesta llegó: aceptada, rechazada (con su nota) o hecha. Si todavía no hay respuesta, ofrece **Marcar como hecha**, **Posponer** y **No hace falta**. Para recordárselo o recuperarla, díselo en el chat.

Si no se pudo enviar el traspaso, la tarea y su chat lo indican y muestran **Reintentar**.

## Qué ve la otra persona

Solo esa tarea: lo que pides, tu nota, la fecha de vencimiento y el contacto, además de copias de los mensajes que se comparten (hasta tres, sin archivos adjuntos). No ve tu correo ni tus otras tareas. Puede elegir **Aceptar** o **Rechazar**.

Cuando la acepta, pasa a ser su tarea. La tuya queda hecha o a la espera de su resultado si tiene un **Hecho cuando**. No trabajáis los dos en la misma tarea. Si quieres que alguien la revise sin dejar de ser tuya, usa [Pedir revisión](ask-to-review.md).

## Pasársela a otra persona

Mientras la tenga un compañero, la tarea lo indica en una línea ("Con Pat · esperando") y ofrece **Recuperar** y **Pasar a otra persona** en **…**, después de **Pasar…**. **Recuperar** hace que vuelva a ser tuya: se avisa a la Machine de Pat y su respuesta ya no cambia la tarea.

**Pasar a otra persona** abre el formulario de traspaso. También puedes decirlo en el chat de la tarea ("esta tarea debería ir a Kim"): la tarea indicará "Sigue con Pat hasta que se la pases a Kim" y mostrará **Revisar traspaso a** Kim.

Una tarea solo se pasa una vez a cada compañero: si Pat ya la tiene, elegirlo otra vez en el formulario sirve para hacer seguimiento. **Preguntar cómo va** prepara el mismo recordatorio, con una frase tuya si añades una.

**Recuperar de** Pat está activado de forma predeterminada. Desactívalo para que ambos tengan la tarea. No se envía nada hasta que elijas **Pasar**. Se avisa a la Machine de Pat y su copia de la tarea desaparece.

## Si la rechaza

Puede explicar por qué: no es suya, ya está hecha o no tiene tiempo esta semana. Después, elige **Lo hago yo**, **Posponer** o **Marcar como hecha**, o **Pasar a otra persona** en **…**. Lo mismo ocurre si no responde a tiempo. **Lo hago yo** hace que la tarea vuelva a ser tuya y aparezca en Para ti.

También vuelve a ti si la otra persona la aceptó y luego elige **No hace falta**. Las novedades que llegan por la noche se muestran al empezar el día.

## Alguien que no está en la Network

Elige **Por correo**: tu Machine prepara un correo para que lo envíes. Mientras escribes, primero te sugiere gente de tu Fleet y luego personas de tu empresa. Añade una página de tarea para que puedan responder con un solo toque: consulta [Páginas de tareas](task-pages.md).

Solo para tareas de Trabajo. Marca lo que quieres incluir: unas líneas sobre la tarea, su borrador, enlaces y archivos. El contenido Personal y Solo tú no se comparte. **Preparar correo** añade el correo a la tarea. Léelo y envíalo desde tu propio buzón. No se hace seguimiento.

Las tareas de Intercom o Slack no tienen buzón propio, así que sus correos se envían desde tu buzón de Trabajo.

La tarea se registra entonces como una promesa hasta que responda que está hecha o la marques como hecha. El correo termina con "Hazte cargo de esto en tu propia Machine": si se registra a través del enlace, la persona puede unirse a tu Fleet y la tarea pasa a su Machine. Desactiva esa frase en **Ajustes**, en Fleet.
