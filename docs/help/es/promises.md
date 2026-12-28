---
title: Promesas
area: cards
summary: Seguimiento automático de lo que prometiste y de lo que otros te prometieron.
covers: promises
code: dashboard.html, assistant.py, machine/todos/refunds.py
order: 6
translated: 3985ea228eb4bb4d
---
Haz un seguimiento de lo que prometiste y de lo que otros te prometieron. Tu Machine detecta las promesas en tus mensajes automáticamente.

## Dónde encontrarlas

En **Promesas**, en la página de tareas:

- Lo que dijiste que harías y para quién: **Tu promesa**.
- Lo que otros dijeron que harían: **Te lo prometieron**.

Cada una tiene un menú **⋯**:

- **Hazlo** en las tuyas: se convierte en una tarea ahora y tu Machine la prepara. **Recordar** en las de otros: tu Machine prepara un borrador de seguimiento breve en el lugar donde te hicieron la promesa, mientras tú sigues en la lista. Aparece una nota breve que indica que está en camino, con **Abrir tarea**, y la promesa muestra «ahora es una tarea». No se envía nada hasta que lo envíes. Si ya es una tarea, se abre esa tarea.
- **Marcar como hecho**: se ha cumplido.
- **No va a pasar**: no ocurrirá, así que tu Machine deja de hacerle seguimiento y no crea una tarea.

Una promesa abierta también se convierte automáticamente en una tarea cerca de su fecha (las tuyas, la mañana anterior, para que tengas un día para hacerla; las de otros, la mañana siguiente, si sigue abierta), y aparece en su fecha en el [Calendario](calendar.md). Si ya es una tarea, incluye un enlace a ella. **Marcar como hecho** o **No va a pasar** también cierra esa tarea. Cuando tu Machine detecta que se ha cumplido, ambas se cierran y aparece una línea que lo indica.

Una respuesta que solo promete hacer el trabajo, como «Te enviaré los archivos antes del martes», no completa la tarea. La tarea sigue abierta con esa fecha y la promesa incluye un enlace a ella. La revisión del envío te lo indica antes de enviar. Si editas el mensaje primero, la promesa anterior y su fecha se eliminan al enviarlo. Después, tu Machine comprueba lo que has enviado y recupera las promesas y fechas que sigan apareciendo en el mensaje.

¿Prometiste algo a cambio, como un mes gratis cuando te envíen sus comentarios? Es una sola tarea: queda pendiente de que la otra persona cumpla su parte e indica que después te toca a ti. Cuando la otra persona cumple, lo siguiente es tu parte.

Si ya se ha cumplido, como cuando enviaste una respuesta o se trató el tema en una reunión, se cierra automáticamente y no se crea ninguna tarea.

Cuando alguien responde a una promesa que hizo, esta sigue abierta hasta que la respuesta indique que se ha cumplido. Un «Claro» o cumplir solo una parte no cuenta como cumplimiento. Si había un recordatorio pendiente de envío, se cancela y la tarea sigue abierta con el mensaje «Han vuelto a escribir». Una respuesta automática de ausencia no cambia nada.

¿Te dieron una nueva fecha posterior, como «mejor la semana que viene»? La misma promesa cambia de fecha, junto con su tarea, y no se crea una segunda. Su página muestra la nueva fecha y el mensaje más reciente.

Si una promesa no tiene fecha, se le asigna un día de **seguimiento**: tres días después de que la hicieras tú, o una semana después de que la hiciera la otra persona. ¿Sigue abierta para entonces? Se convierte en una tarea.

Las promesas de Slack muestran el nombre de la persona.

También se registra una promesa por correo de alguien a quien nunca has escrito, marcada como **remitente sin verificar**: solo cuenta la palabra de esa persona. La tarea empieza con «Sin verificar: nunca le has escrito».

## Reembolsos

Cuando una tienda, una aerolínea, un arrendador o una aseguradora te promete devolver dinero, por ejemplo, al reembolsarte un pedido cancelado o aprobar una reclamación, tu Machine registra el importe, quién te lo paga y el día en que debería llegarte. Aparece en **Te lo prometieron**. Solo se registra si el mensaje deja claras las tres cosas.

Si el dinero llega primero, por ejemplo, mediante un correo que indica que se ha procesado el reembolso, un aviso del servicio de pago o una notificación de la app del banco en tu móvil, se cierra automáticamente y no se crea ninguna tarea.

¿No ha llegado para ese día? Se crea una tarea discreta: «Reclamar el reembolso de €42 a …», con un correo breve para esa persona que menciona el número de pedido o de expediente. No se envía nada hasta que lo envíes. Si corresponde a una reserva de uno de tus [Viajes](calendar.md#your-next-trip-above-your-to-dos), puede mencionar el viaje. Si al final llega el dinero, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

El [resumen semanal](weekly-recap.md) cuenta las promesas cumplidas y las que siguen abiertas. En tu propio ordenador, `assistant promises` las muestra en un terminal.
