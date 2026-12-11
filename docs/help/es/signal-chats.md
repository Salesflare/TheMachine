---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, que se leen como dispositivo vinculado a tu teléfono. Las respuestas solo se envían cuando las apruebas.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 799a81f9fe51f3cc
---
## Qué lee

Tus chats y grupos, como en Signal Desktop, mediante un dispositivo vinculado a tu teléfono. Signal no envía mensajes antiguos a los dispositivos que se vinculan, así que tu Machine empieza a leerlos desde el momento en que la vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), una marca de verificación dentro de un círculo indica que se ha enviado el mensaje, dos indican que se ha entregado y dos marcas rellenas indican que se ha leído. En un grupo, estas confirmaciones pueden venir de un solo miembro. Signal solo comparte confirmaciones de lectura si las dos personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son ("Envió una foto"), nunca con su contenido. No se guarda ningún contenido multimedia de visualización única. Las ediciones y los borrados reflejan lo que ha ocurrido en tu teléfono, y los mensajes que desaparecen se borran de tu Machine cuando se agota el temporizador.

Se omiten las historias, las reacciones, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Envía un texto a un chat existente. Cuando escribes en la conversación, el mensaje se envía sin citar otro mensaje. Un borrador de tarea cita el mensaje original solo si otra persona ha escrito en ese chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si una tarea te llegó por correo, pero hablas con esa persona por Signal, dilo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

## Cómo conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu teléfono, abre Signal, ve a Ajustes, **Dispositivos vinculados**, **Vincular nuevo dispositivo** y escanea el código.

Para escanear el código necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda las claves del dispositivo vinculado en ella misma. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión fijada y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarlo en cualquier momento.

- **Signal desvinculó esta Machine**: la has eliminado desde tu teléfono o Signal ha terminado la vinculación. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Cómo eliminarlo

Abre **Conexiones**, elige Chats de Signal y pulsa **Detalles** y luego **Desconectar**. Tu Machine elimina las claves y todo lo que había guardado para Signal. Elimínala también desde tu teléfono: abre Signal, ve a Ajustes, **Dispositivos vinculados**, toca The Machine y desvincúlala.
