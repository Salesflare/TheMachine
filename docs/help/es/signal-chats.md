---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos desde un dispositivo vinculado a tu móvil. Solo responde cuando lo apruebes.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## Qué lee

Tus chats y grupos, desde un dispositivo vinculado a tu móvil, como en Signal Desktop. Signal no muestra mensajes anteriores en los dispositivos que vinculas, así que solo los lee a partir del momento en que los vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En [Bandeja de entrada](inbox.md), junto a la hora de los mensajes que envías aparecen marcas de verificación dentro de un círculo. Una significa que se ha enviado, dos que se ha entregado y dos marcas rellenas que se ha leído. En un grupo, estas confirmaciones pueden proceder de un solo miembro. Signal solo comparte las confirmaciones de lectura si ambas personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos aparecen identificados como lo que son («Envió una foto»), pero no se muestra su contenido. Los archivos multimedia de visualización única no conservan ningún contenido. Las ediciones y eliminaciones reflejan lo que ha ocurrido en tu móvil, y los mensajes que desaparecen se borran de tu Machine cuando termina el plazo.

Las personas mencionadas en un grupo aparecen como «@» y su nombre, o con su número si el chat no tiene un nombre para ellas.

Se omiten las historias, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Cuando escribes en la conversación, el mensaje se envía sin citar otro mensaje. Un borrador de tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si recibes una tarea por correo, pero hablas con esa persona por Signal, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Las reacciones aparecen en el mensaje. Pasa el cursor por encima o mantén pulsado el mensaje para reaccionar desde tu cuenta de Signal vinculada. Elige de nuevo el mismo emoji para quitarlo, o elige otro para sustituirlo.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu móvil, abre Signal, ve a Ajustes, **Dispositivos vinculados**, **Vincular dispositivo nuevo** y escanea el código.

Para escanear el código necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda en ella misma las claves del dispositivo vinculado. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión específica y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarla en cualquier momento.

- **Signal desvinculó esta Machine**: la has eliminado desde tu móvil o Signal ha interrumpido el vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Eliminarlo

En **Conexiones**, abre Chats de Signal y selecciona **Detalles** y **Desconectar**. Tu Machine elimina las claves y todo lo que haya guardado de Signal. Después, desvincúlala también desde tu móvil: abre Signal, ve a Ajustes, **Dispositivos vinculados**, toca The Machine y desvincúlala.
