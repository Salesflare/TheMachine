---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos desde un dispositivo vinculado a tu teléfono. Solo responde cuando lo apruebas.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## Qué lee

Tus chats y grupos, como en Signal Desktop, desde un dispositivo vinculado a tu teléfono. Signal no envía mensajes anteriores a los dispositivos nuevos, así que empieza a leer desde el momento en que lo vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos se muestran como lo que son ("Envió una foto"), nunca con su contenido. Los archivos multimedia de visualización única no conservan ningún contenido. Las ediciones y los mensajes eliminados se actualizan para reflejar lo que ha pasado en tu teléfono. Los mensajes que desaparecen se borran de tu Machine cuando se cumple el plazo.

Se omiten las historias, las reacciones, las llamadas y la Nota personal. No se marca nada como leído.

## Qué puede enviar

Un mensaje de texto en un chat que ya existe, solo después de que lo apruebes en la tarea. Cuando es útil, la respuesta cita el mensaje al que responde. Los mensajes se envían de uno en uno, con una pausa entre cada uno.

Si una tarea llega por correo, pero hablas con esa persona por Signal, indícalo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

## Conectarlo

1. En el panel de control, abre **Conexiones** y luego **Chat**, y selecciona los chats de Signal.
2. En tu teléfono, abre Ajustes en Signal, toca **Dispositivos vinculados** y luego **Vincular nuevo dispositivo**. Escanea el código.

Para escanearlo necesitas una segunda pantalla: Signal solo vincula dispositivos mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda en ella las claves del dispositivo vinculado. Nunca salen de la Machine.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión concreta y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarlo en cualquier momento.

- **Signal desvinculó esta Machine**: la has eliminado desde el teléfono o Signal ha puesto fin al vínculo. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Eliminarlo

Abre los chats de Signal en **Conexiones**, toca **Detalles** y luego **Desconectar**. Tu Machine elimina las claves y todo lo que había guardado de Signal. Después, elimínala también desde el teléfono: abre Signal, ve a Ajustes, toca **Dispositivos vinculados**, selecciona The Machine y desvincúlala.
