---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos como dispositivo vinculado a tu móvil. Solo responde cuando lo apruebas.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 6906f86b0c6fbbfd
---
## Qué lee

Tus chats y grupos, como dispositivo vinculado a tu móvil, igual que Signal Desktop. Signal no envía mensajes anteriores a los dispositivos nuevos que vinculas, así que lee los mensajes a partir del momento en que lo vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), junto a la hora de los mensajes que envías aparecen marcas de verificación dentro de un círculo. Una significa que se ha enviado, dos que se ha entregado y dos marcas rellenas que se ha leído. En un grupo, estos recibos pueden venir de un solo miembro. Signal solo comparte los recibos de lectura si ambas personas los tienen activados.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son («Envió una foto»), nunca con su contenido. Los archivos multimedia de visualización única no conservan ningún contenido. Las ediciones y eliminaciones reflejan lo que ocurrió en tu móvil, y los mensajes temporales desaparecen de tu Machine cuando se acaba el temporizador.

Se omiten las historias, las reacciones, las llamadas y Nota personal. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Si escribes en la conversación, el mensaje se envía sin citar otro. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si recibes una tarea por correo, pero hablas con esa persona por Signal, dilo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

## Conectar

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu móvil, abre Signal, ve a Ajustes, **Dispositivos vinculados**, **Vincular nuevo dispositivo** y escanea el código.

Para escanearlo necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda sus claves de dispositivo vinculado en ella. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión fijada y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarla en cualquier momento.

- **Signal desvinculó esta Machine**: la eliminaste en tu móvil o Signal puso fin al vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Eliminar la conexión

Ve a **Conexiones**, abre Chats de Signal, pulsa **Detalles** y luego **Desconectar**. Tu Machine elimina las claves y todo lo que guardaba para Signal. Después, elimínala también en tu móvil: abre Signal, ve a Ajustes, **Dispositivos vinculados**, pulsa The Machine y desvincúlala.
