---
title: Promesas
area: cards
summary: Lo que dijiste que harías y lo que otros te prometieron. Se lleva un seguimiento automático.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 48a2a0715e5edde3
---
Lleva un seguimiento de lo que prometiste y de lo que otros te prometieron. Tu Machine detecta automáticamente las promesas en tus mensajes.

## Dónde están

En **Promesas**, en la página Tareas:

- Lo que dijiste que harías y para quién: **Tu promesa**.
- Lo que otros dijeron que harían: **Te lo prometieron**.

Cada una tiene un menú **⋯**:

- **Hazlo** en las tuyas: se convierte en una tarea y tu Machine la prepara. **Recordar** en las suyas: tu Machine redacta un breve seguimiento en el lugar donde te hicieron la promesa, mientras tú sigues en la lista. Aparece una nota breve que dice que está en camino, con **Abrir tarea**, y la promesa muestra «ahora es una tarea». No se envía nada hasta que lo envíes. Si ya es una tarea, se abre esa tarea.
- **Marcar como hecho**: se cumplió.
- **No va a pasar**: no se cumplirá, así que tu Machine deja de hacerle seguimiento y no crea ninguna tarea.

Una promesa abierta también se convierte automáticamente en una tarea cerca de su fecha (las tuyas, la mañana anterior, para que tengas un día para hacerla; las suyas, la mañana siguiente, si sigue abierta) y aparece en el día correspondiente del [Calendario](calendar.md). Si ya es una tarea, incluye un enlace a ella, y **Marcar como hecho** o **No va a pasar** también cierra esa tarea. Cuando tu Machine detecta que se ha cumplido, cierra ambas y lo indica con una nota.

Una respuesta que solo promete hacer el trabajo, como «Te enviaré los archivos antes del martes», no completa la tarea. La tarea sigue abierta con esa fecha y la promesa incluye un enlace a ella. La revisión del envío te lo indica antes de enviar. Si editas el mensaje primero, la promesa anterior y su fecha se eliminan al enviarlo. Después, tu Machine revisa el texto enviado y recupera las promesas y fechas que aún aparezcan en él.

¿Prometiste algo a cambio, como un mes gratis cuando te envíen sus comentarios? Es una sola tarea: queda pendiente de que la otra persona cumpla su parte e indica que la tuya va después. Cuando cumpla su parte, te tocará a ti.

Si ya se ha cumplido, como cuando enviaste una respuesta o una reunión sirvió para resolverlo, se cierra automáticamente y no se crea ninguna tarea.

Cuando alguien responde a una promesa que hizo, esta sigue abierta hasta que la respuesta indique que se ha cumplido. Un «Claro» o el cumplimiento de solo una parte no bastan. Si había un recordatorio pendiente de envío, se cancela y la tarea sigue abierta con el mensaje «Han vuelto a escribir». Una respuesta automática de ausencia no cambia nada.

¿Te han dado una nueva fecha posterior, como «mejor la semana que viene»? Se cambia la fecha de la misma promesa y de su tarea, sin crear otra. Su página muestra la nueva fecha y el mensaje más reciente.

Las promesas sin fecha tienen un día de **seguimiento**: tres días después de que la hicieras tú o una semana después de que la hiciera la otra persona. ¿Sigue abierta para entonces? Se convierte en una tarea.

Las promesas de Slack muestran el nombre de la persona.

También se registra una promesa por correo de alguien con quien nunca has escrito, marcada como **remitente sin verificar**: solo cuenta su palabra. La tarea empieza con «Sin verificar: nunca le has escrito».

## Reembolsos

Cuando una tienda, una aerolínea, un casero o una aseguradora te promete devolverte dinero, por ejemplo, por un pedido cancelado o una reclamación aprobada, tu Machine guarda el importe, quién te lo paga y la fecha en que debería llegar. Aparece en **Te lo prometieron**. Solo si el mensaje deja claras las tres cosas.

Si el dinero llega antes, por ejemplo, con un correo que dice «reembolso procesado», un aviso de un servicio de pago o una notificación de la aplicación de tu banco en el móvil, se cierra automáticamente y no se crea ninguna tarea.

¿No ha llegado para esa fecha? Se crea una tarea discreta: «Reclama el reembolso de 42 € a …», con un breve correo para esa persona que indica el número del pedido o del expediente. No se envía nada hasta que lo envíes. Si al final llega el dinero, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

El [resumen semanal](weekly-recap.md) cuenta las promesas cumplidas y las que siguen abiertas. En tu propio ordenador, `assistant promises` las muestra en un terminal.
