---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, que se leen como dispositivo vinculado a tu móvil. Las respuestas solo se envían cuando las apruebas.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## Qué lee

Tus chats y grupos, como dispositivo vinculado a tu móvil, igual que Signal Desktop. Signal no envía mensajes antiguos a los dispositivos recién vinculados, así que lee los mensajes a partir del momento en que lo vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En [Bandeja de entrada](inbox.md), junto a la hora de los mensajes que envías aparecen marcas de verificación dentro de un círculo. Una significa que se ha enviado, dos que se ha entregado y dos marcas rellenas que se ha leído. En un grupo, estas confirmaciones pueden proceder de un solo miembro. Signal solo comparte las confirmaciones de lectura si ambas personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son («Envió una foto»), nunca se muestra su contenido. Los archivos multimedia de visualización única no guardan ningún contenido. Las ediciones y eliminaciones reflejan lo ocurrido en tu móvil, y los mensajes que desaparecen se eliminan de tu Machine cuando se agota el temporizador.

Se omiten las historias, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Si escribes en la conversación, tu mensaje se envía sin citar otro mensaje. Un borrador de tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si una tarea llegó por correo, pero hablas con esa persona por Signal, dilo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Las reacciones aparecen en el mensaje. Pasa el cursor por encima o mantén pulsado el mensaje para reaccionar desde tu cuenta de Signal vinculada. Elige de nuevo el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conéctalo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu móvil, abre Signal, ve a Ajustes, **Dispositivos vinculados**, **Vincular un dispositivo nuevo** y escanea el código.

Para escanearlo necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda las claves del dispositivo vinculado en ella. Nunca salen de ahí.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión fijada y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarla en cualquier momento.

- **Signal desvinculó esta Machine**: la has quitado desde el móvil o Signal ha terminado el vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Quítalo

Abre **Conexiones**, selecciona Chats de Signal y ve a **Detalles**. Luego pulsa **Desconectar**. Tu Machine elimina las claves y todo lo que guardaba para Signal. Después, quítala también desde el móvil: abre Signal, ve a Ajustes, **Dispositivos vinculados**, pulsa The Machine y desvincúlala.
