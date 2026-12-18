---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos desde un dispositivo vinculado a tu teléfono. Solo responde cuando lo apruebas.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: eaba119bc76f2a75
---
## Qué lee

Tus chats y grupos, como en Signal Desktop, se leen desde un dispositivo vinculado a tu teléfono. Signal no envía mensajes antiguos a los dispositivos que se vinculan por primera vez, así que The Machine empieza a leerlos desde el momento en que la vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), junto a la hora aparecen marcas de verificación dentro de un círculo en los mensajes que envías. Una significa que se ha enviado, dos que se ha entregado y dos marcas rellenas que se ha leído. En un grupo, estos recibos pueden proceder de un solo miembro. Signal solo comparte los recibos de lectura cuando ambas personas los tienen activados.

Las fotos, los mensajes de voz y los archivos aparecen identificados (por ejemplo, «Envió una foto»), pero no se muestra su contenido. Los archivos multimedia que solo se pueden ver una vez no conservan ningún contenido. Las ediciones y eliminaciones reflejan lo que ha ocurrido en tu teléfono, y los mensajes que desaparecen se eliminan de tu Machine cuando termina el temporizador.

Las menciones en un grupo aparecen como «@» seguido del nombre de la persona, o de su número si no tiene nombre en el chat.

Se omiten las historias, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Si escribes en la conversación, el mensaje se envía sin cita. Un borrador de tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre cada envío.

Si recibes una tarea por correo, pero hablas con esa persona por Signal, dilo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador para que se envíe por Signal. Así puedes revisarlo y enviarlo. Nunca inicia un chat nuevo.

Las reacciones aparecen en el mensaje. Pasa el cursor por encima o mantén pulsado el mensaje para reaccionar desde tu cuenta de Signal vinculada. Vuelve a elegir el mismo emoji para quitarlo, o elige otro para cambiarlo.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu teléfono, abre Signal, ve a Ajustes, **Dispositivos vinculados**, **Vincular dispositivo nuevo** y escanea el código.

Para escanear el código necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda en ella las claves del dispositivo vinculado. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión específica y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarla en cualquier momento.

- **Signal desvinculó esta Machine**: la has eliminado en tu teléfono o Signal ha finalizado el vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Eliminar la conexión

Abre **Conexiones**, selecciona Chats de Signal y ve a **Detalles**. Luego pulsa **Desconectar**. Tu Machine elimina las claves y los datos que había guardado para Signal. Después, elimínala también en tu teléfono: abre Signal, ve a Ajustes, **Dispositivos vinculados**, pulsa The Machine y desvincúlala.
