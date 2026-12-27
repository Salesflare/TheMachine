---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos desde un dispositivo vinculado a tu móvil. Las respuestas solo se envían cuando las apruebas.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 79a5eb335203c5b4
---
## Qué lee

Tus chats y grupos, como en Signal Desktop, desde un dispositivo vinculado a tu móvil. Signal no envía mensajes antiguos a los dispositivos que se vinculan, así que empieza a leer desde el momento en que lo vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), junto a la hora de los mensajes que envías aparecen marcas de verificación rodeadas por un círculo. Una significa que se ha enviado el mensaje, dos que se ha entregado y dos marcas rellenas que se ha leído. En un grupo, estas confirmaciones pueden proceder de una sola persona. Signal solo comparte las confirmaciones de lectura si ambas personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son ("Ha enviado una foto"), pero no se muestra su contenido. Los archivos multimedia de visualización única no conservan ningún contenido. Las ediciones y eliminaciones se reflejan según lo que ocurra en tu móvil, y los mensajes temporales desaparecen de tu Machine cuando termina el temporizador.

Los chats aparecen con el nombre de la persona o del grupo. Si Signal obtiene el nombre más tarde, también lo añade a los mensajes antiguos.

Si alguien menciona a una persona en un grupo, aparece como "@" seguido de su nombre, o de su número si el chat no tiene ningún nombre para esa persona.

Se omiten las historias, las llamadas y Nota para ti. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Si escribes en la conversación, tu mensaje se envía sin citar otro mensaje. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si recibes una tarea por correo, pero hablas con esa persona por Signal, díselo en el chat de la tarea. The Machine busca el chat existente con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Las reacciones aparecen en el mensaje. Pasa el cursor por encima o mantén pulsado el mensaje para reaccionar desde tu cuenta de Signal vinculada. Vuelve a elegir el mismo emoji para quitar la reacción o elige otro para sustituirla.

## Cómo conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona Chats de Signal.
2. En tu móvil, abre Signal, ve a Ajustes, **Dispositivos vinculados**, **Vincular nuevo dispositivo** y escanea el código.

Para escanearlo necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda en ella misma las claves del dispositivo vinculado. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión concreta y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarlo en cualquier momento.

- **Signal desvinculó esta Machine**: la has eliminado desde el móvil o Signal ha terminado el vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Cómo eliminarlo

Ve a **Conexiones**, abre Chats de Signal y selecciona **Detalles** y luego **Desconectar**. Tu Machine elimina las claves y los datos que guardaba para Signal. Después, elimínala también desde el móvil: abre Signal, ve a Ajustes, **Dispositivos vinculados**, pulsa The Machine y desvincúlala.
