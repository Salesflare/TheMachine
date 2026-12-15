---
title: Promesas
area: cards
summary: Lo que dijiste que harías y lo que otras personas te prometieron. Se registra automáticamente.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 71fbee94b04d6244
---
Lleva un registro de lo que prometiste y de lo que otras personas te prometieron. Tu Machine detecta promesas en tus mensajes automáticamente.

## Dónde están

En **Promesas**, en la página de Tareas:

- Lo que dijiste que harías y para quién: **Tu promesa**.
- Lo que otras personas dijeron que harían: **Te lo prometieron**.

Cada una tiene un menú **⋯**:

- **Hazlo** en las tuyas: se convierte en una tarea al momento y tu Machine la prepara. **Recordar** en las de otras personas: tu Machine redacta un breve mensaje de seguimiento en el lugar donde te lo prometieron, mientras tú sigues en la lista. Aparece una nota breve que indica que está en camino, con **Abrir tarea**, y la promesa muestra «ahora es una tarea». No se envía nada hasta que lo envíes. Si ya es una tarea, se abre esa tarea.
- **Marcar como hecho**: se cumplió.
- **No va a pasar**: no se cumplirá, así que tu Machine deja de hacerle seguimiento y no crea ninguna tarea.

Una promesa abierta también se convierte automáticamente en tarea cerca de su fecha (las tuyas, la mañana anterior, para que tengas un día para hacerla; las de otras personas, la mañana siguiente, si sigue abierta) y aparece ese día en el [Calendario](calendar.md). Si ya es una tarea, enlaza a ella, y **Marcar como hecho** o **No va a pasar** también la cierra. Cuando tu Machine detecta que se ha cumplido, ambas se cierran y aparece una nota que lo indica.

Una respuesta que solo promete hacer el trabajo, como «Te enviaré los archivos antes del martes», no completa la tarea. La tarea sigue abierta con esa fecha y la promesa enlaza a ella. La revisión antes del envío lo indica. Si cambias el texto antes de enviarlo, desaparecen la promesa anterior y la fecha: la tarea sigue abierta hasta que tu Machine detecte que se ha hecho el trabajo, y cualquier promesa incluida en lo que envíes se vincula a ella.

¿Prometiste algo a cambio, como un mes gratis cuando te envíen sus comentarios? Es una sola tarea: espera a que hagan su parte e indica que después te toca a ti. Cuando recibas lo suyo, lo siguiente será tu parte.

¿Ya se cumplió, por ejemplo con una respuesta que enviaste o una reunión en la que se trató el tema? Se cierra automáticamente, sin crear una tarea.

Cuando alguien responde a una promesa que hizo, esta sigue abierta hasta que la respuesta indique que se cumplió. Un «Claro» o cumplirla solo en parte no cuenta. Si había un recordatorio pendiente de envío, se cancela y la tarea sigue abierta con la nota «Han vuelto a escribir». Una respuesta automática de ausencia no cambia nada.

¿Te dieron una fecha nueva, como «mejor la semana que viene»? Se cambia la fecha de la misma promesa y también la de su tarea, sin crear otra. Su página muestra la nueva fecha y el mensaje más reciente.

Si una promesa no tiene fecha, se le asigna un día de **seguimiento**: tres días después de que la hayas hecho, o una semana después de que la haya hecho la otra persona. ¿Sigue abierta para entonces? Se convierte en una tarea.

Las promesas de Slack muestran el nombre de la persona.

También se registra una promesa por correo de alguien a quien nunca has escrito, marcada como **remitente sin verificar**: solo tienes su palabra. La tarea empieza con «Sin verificar: nunca le has escrito».

## Reembolsos

Cuando una tienda, aerolínea, casero o aseguradora te promete devolverte dinero, por ejemplo, por un pedido cancelado o una reclamación aprobada, tu Machine registra el importe, quién te lo paga y para cuándo debería llegar. Aparece en **Te lo prometieron**. Solo si el mensaje deja claros los tres datos.

Si el dinero llega antes, por ejemplo con un correo que indica que se ha tramitado el reembolso, un aviso de un servicio de pago o una notificación de la app de tu banco en el móvil, se cierra automáticamente, sin crear una tarea.

¿No ha llegado para esa fecha? Se crea una única tarea discreta: «Reclama el reembolso de 42 € a …», con un breve correo para esa persona que indica el número del pedido o de la reclamación. No se envía nada hasta que lo envíes. Si al final llega el dinero, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

El [resumen semanal](weekly-recap.md) cuenta las promesas cumplidas y las que siguen abiertas. En tu propio ordenador, `assistant promises` las muestra en un terminal.
