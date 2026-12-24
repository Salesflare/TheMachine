---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos como dispositivo vinculado a tu móvil. Las respuestas solo se envían cuando las apruebas.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## Qué lee

Tus chats y grupos, como dispositivo vinculado a tu móvil, igual que Signal Desktop. Signal no envía mensajes anteriores a los dispositivos recién vinculados, así que los lee desde el momento en que lo vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), aparecen marcas de verificación dentro de círculos junto a la hora de los mensajes que envías. Una significa que se ha enviado, dos que se ha entregado y dos marcas rellenas que se ha leído. En un grupo, estas confirmaciones pueden venir de un solo miembro. Signal solo comparte confirmaciones de lectura si ambas personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son («Envió una foto»), nunca con su contenido. Los archivos multimedia que solo se pueden ver una vez no guardan ningún contenido. Las ediciones y eliminaciones reflejan lo que ha ocurrido en tu móvil, y los mensajes temporales desaparecen de tu Machine cuando termina el temporizador.

Si mencionan a alguien en un grupo, aparece como «@» y su nombre, o su número si el chat no tiene un nombre para esa persona.

Se omiten las historias, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Si escribes en la conversación, el mensaje se envía sin citar otro mensaje. El borrador de una tarea solo cita el mensaje original si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si recibes una tarea por correo, pero hablas con esa persona por Signal, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Las reacciones aparecen en el mensaje. Pasa el cursor por encima o mantén pulsado el mensaje para reaccionar desde tu cuenta vinculada de Signal. Vuelve a elegir el mismo emoji para quitarlo, o elige otro para sustituirlo.

## Conéctalo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu móvil, abre Ajustes en Signal, pulsa **Dispositivos vinculados**, **Vincular nuevo dispositivo** y escanea el código.

Para escanear el código necesitas una segunda pantalla: Signal solo permite vincular dispositivos con un código QR. También puedes ejecutar `assistant connect signal` en una terminal y escanear el código que aparece allí.

Tu Machine guarda las claves del dispositivo vinculado en ella. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión específica y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarlo en cualquier momento.

- **Signal desvinculó esta Machine**: la has quitado desde tu móvil o Signal ha terminado el vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Eliminarlo

Abre **Conexiones**, selecciona Chats de Signal y pulsa **Detalles** y luego **Desconectar**. Tu Machine elimina las claves y todo lo que guardaba para Signal. Después, elimínala también desde tu móvil: abre Signal, pulsa Ajustes, **Dispositivos vinculados**, toca The Machine y desvincúlala.
