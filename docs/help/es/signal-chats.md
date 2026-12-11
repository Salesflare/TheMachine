---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos desde un dispositivo vinculado a tu teléfono. Las respuestas solo se envían cuando las apruebas.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## Qué lee

Tus chats y grupos, como en un dispositivo vinculado a tu teléfono, igual que en Signal Desktop. Signal no envía mensajes antiguos a los dispositivos recién vinculados, así que empieza a leerlos desde el momento en que lo vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En la [Bandeja de entrada](inbox.md), un check rodeado por un círculo significa que se ha enviado; dos, que se ha entregado; y dos checks rellenos, que se ha leído. En un grupo, estas confirmaciones pueden proceder de un solo miembro. Signal solo comparte las confirmaciones de lectura si ambas personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos se muestran como lo que son («Envió una foto»), nunca con su contenido. Los archivos multimedia de visualización única no conservan ningún contenido. Las ediciones y eliminaciones reflejan lo que ha ocurrido en tu teléfono, y los mensajes temporales desaparecen de tu Machine cuando se acaba el temporizador.

Se omiten las historias, las reacciones, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Un mensaje de texto a un chat que ya existe, solo después de que lo apruebes en la tarea. Si ayuda, una respuesta cita el mensaje al que responde. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si una tarea llega por correo, pero hablas con esa persona por Signal, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige Chats de Signal.
2. En tu teléfono, abre Signal, Ajustes, **Dispositivos vinculados** y **Vincular dispositivo nuevo**, y escanea el código.

Para escanearlo necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda las claves del dispositivo vinculado en ella. Nunca salen de tu Machine.

## Cuando deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión específica y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarlo en cualquier momento.

- **Signal desvinculó esta Machine**: la has eliminado desde tu teléfono o Signal ha finalizado el vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Eliminarlo

Abre Chats de Signal en **Conexiones**, pulsa **Detalles** y luego **Desconectar**. Tu Machine elimina las claves y los datos que guardaba para Signal. Después, elimínala también desde tu teléfono: abre Signal, Ajustes, **Dispositivos vinculados**, toca The Machine y desvincúlala.
