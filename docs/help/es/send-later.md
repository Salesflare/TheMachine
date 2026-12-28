---
title: Enviar más tarde
area: cards
summary: Pulsa **Enviar más tarde** junto a **Enviar ahora** para programar un correo o un mensaje. Lo apruebas ahora y eliges cuándo se envía. Si la otra persona escribe primero, vuelve a quedar pendiente de tu aprobación.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: 3e17c1f6bcb517e7
---
## Programar un mensaje

En la ventana en la que revisas un mensaje, pulsa **Enviar más tarde** junto a **Enviar ahora**. Elige **Dentro de 2 horas**, **Mañana**, **lunes** o **Elegir fecha** y pulsa **Guardar hora**. Se envía tal como lo viste, a esa hora y en tu zona horaria. En una ventana de respuesta, pulsa la flecha junto a Enviar.

Una respuesta programada desde la [conversación de una tarea](cards.md) solo cuenta para esa tarea cuando se envía.

Funciona con el correo, Slack, WhatsApp, Telegram, Signal, iMessage, Teams e Intercom. No funciona con LinkedIn ni X, porque tu Machine no puede comprobar si hay mensajes nuevos justo antes de enviarlo, ni con respuestas en documentos.

También puedes usarlo en **Nuevo correo**. Si revisas varios mensajes a la vez, todos se envían a la hora que elijas.

## Mientras espera

La tarea aparece en **Vuelve más tarde** y en su día del [Calendario](calendar.md), junto con el mensaje y la hora a la que se enviará: «Se envía el jue, 26 nov, 09:30». **Enviar ahora** la envía de inmediato, **Cambiar hora** permite elegir otra hora y **Cancelar** la convierte de nuevo en borrador. En el chat también aparece lo mismo.

Si editas el borrador, completas la tarea, la descartas o la recuperas, el mensaje no se envía: tendrás que volver a dar tu visto bueno. Si la tarea se cierra antes por otro motivo, como cuando un compañero se encarga de ella en Intercom o la marcas como completada en una app de tareas, en el chat aparece que el mensaje no se ha enviado.

Una tarea con dos borradores puede enviar uno y dejar el otro para más tarde. Si tu Machine todavía está comprobando si se envió un intento anterior, **Enviar más tarde** te lo indica y no programa nada.

## Si la otra persona escribe primero

Si la otra persona escribe antes de que se envíe, tu Machine no lo envía. La tarea vuelve con su mensaje, por ejemplo: «No se ha enviado: Sam Lee ha escrito primero», y recibes el aviso que recibirías con una tarea pospuesta. En el caso del correo, cuenta cualquier dirección que tu Machine tenga asociada a esa persona, en cualquier bandeja de entrada que hayas conectado. También cuenta si responde otra persona de la conversación.

Una respuesta automática, como un mensaje de fuera de la oficina, no lo impide. Tampoco lo hace un mensaje tuyo.

Justo antes de enviarlo, tu Machine vuelve a leer la conversación. Si no puede, la tarea indica «Aún no se ha podido comprobar si hay mensajes nuevos» e inténtalo de nuevo durante una hora. Después, te pregunta en lugar de enviarlo.

En WhatsApp, comprueba los mensajes que ha recibido hasta el momento tu propia cuenta de WhatsApp vinculada. No comprueba los buzones con **Leer correo** desactivado: los mensajes que programes desde ellos se envían a la hora prevista.

## Si The Machine está apagada

Si tu Machine está apagada, en reposo o has cerrado sesión cuando llega la hora, el mensaje se envía cuando vuelva a estar disponible, con un retraso máximo de una hora. Si se retrasa más, la tarea vuelve con el mensaje «No se ha enviado: lleva más de una hora de retraso» y tú decides.

Si cambias a otro ordenador, allí se te volverá a preguntar por los mensajes programados. Consulta [Cambiar de ordenador](moving.md).

## Quién puede programar mensajes

Solo tú, desde el panel de control o la app. Tu Machine, su chat, una IA que hayas conectado y otras Machines no pueden programar mensajes. En [Actividad](activity.md) puedes ver cuándo se programó, cambió, canceló, envió o no se envió un mensaje.
