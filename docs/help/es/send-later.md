---
title: Enviar más tarde
area: cards
summary: Pulsa **Enviar más tarde** junto a **Enviar ahora** para programar un correo o un mensaje. Lo apruebas ahora y eliges cuándo se envía. Si la otra persona escribe primero, vuelve a quedar pendiente de ti.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: d4634c11f9165ca8
---
## Programar un mensaje

En la ventana donde revisas un mensaje, pulsa **Enviar más tarde** junto a **Enviar ahora**. Elige **Dentro de 2 horas**, **Mañana**, **lunes** o **Elegir fecha**, y pulsa **Guardar hora**. Se envía exactamente como lo has visto, a esa hora en tu zona horaria. En una ventana de respuesta, pulsa la flecha junto a Enviar.

Funciona con correo, Slack, WhatsApp, Telegram, Signal, Teams e Intercom. No funciona con LinkedIn ni X, porque tu Machine no puede comprobar si hay un mensaje nuevo justo antes de enviarlo. Tampoco funciona con una respuesta en un documento.

También está disponible en **Nuevo correo**. Si revisas varios mensajes a la vez, todos se envían a la hora que elijas.

## Mientras espera

La tarea aparece en **Vuelve más tarde** y en el día correspondiente del [Calendario](calendar.md), junto con el mensaje y la hora de envío: «Se envía jue., 26 nov., 09:30». **Enviar ahora** lo envía de inmediato, **Cambiar hora** permite elegir otra hora y **Cancelar** lo convierte de nuevo en borrador. En el chat aparece lo mismo.

Si editas el borrador, completas la tarea, la marcas como innecesaria o la recuperas, no se envía: necesitas volver a aprobarla.

## Si la otra persona escribe primero

Si la otra persona escribe antes de que se envíe, tu Machine no lo envía. La tarea vuelve a aparecer con su mensaje, por ejemplo: «No se ha enviado: Sam Lee ha escrito primero». También recibes el aviso que recibirías con una tarea pospuesta. En el caso del correo, cuenta cualquier dirección que tu Machine tenga asociada a esa persona, en cualquier buzón que hayas conectado. También cuenta si responde otra persona en la conversación.

Una respuesta automática, como un mensaje de ausencia, no lo detiene. Tampoco lo hace un mensaje tuyo.

Justo antes de enviarlo, tu Machine vuelve a revisar la conversación. Si no puede, la tarea muestra «Aún no se ha podido comprobar si hay mensajes nuevos» e inténtalo de nuevo durante una hora. Después, te pregunta en lugar de enviarlo.

En WhatsApp, comprueba los mensajes que ha recibido hasta ese momento tu cuenta de WhatsApp vinculada.

## Si The Machine está apagada

Si tu Machine está apagada, en reposo o has cerrado sesión cuando llega la hora, el mensaje se envía cuando vuelva a estar disponible, con un retraso máximo de una hora. Después, la tarea vuelve a aparecer con el mensaje «No se ha enviado: lleva más de una hora de retraso» y tú decides qué hacer.

Si cambias a otro ordenador, los mensajes programados vuelven a pedirte confirmación allí. Consulta [Cambiar de ordenador](moving.md).

## Quién puede programar mensajes

Solo tú, desde el panel o la app. Tu Machine, su chat, una IA que hayas conectado y otras Machines no pueden programar mensajes. [Actividad](activity.md) muestra cuándo se ha programado, cambiado, cancelado, enviado o no enviado un mensaje.
