---
title: Chats de Signal
area: connections
summary: Tus chats y grupos de Signal, leídos como un dispositivo vinculado a tu móvil. Solo responde cuando das tu visto bueno.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 11a6e47b7b35e32c
---
## Qué lee

Tus chats y grupos, como en un dispositivo vinculado a tu móvil, igual que en Signal Desktop. Signal no envía mensajes antiguos a los dispositivos que se vinculan, así que tu Machine empieza a leerlos desde el momento en que la vinculas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

En [Bandeja de entrada](inbox.md), aparecen marcas de verificación dentro de círculos junto a la hora de los mensajes que envías. Una significa que se envió, dos que se entregó y dos marcas rellenas que se leyó. En un grupo, estas confirmaciones pueden proceder de un solo miembro. Signal solo comparte las confirmaciones de lectura si ambas personas las tienen activadas.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son («Envió una foto»), nunca con su contenido. El contenido multimedia de visualización única no conserva ningún contenido. Las ediciones y eliminaciones reflejan lo que ocurrió en tu móvil, y los mensajes temporales desaparecen de tu Machine cuando se agota el temporizador.

Las personas mencionadas en un grupo aparecen como «@» y su nombre, o su número si el chat no tiene su nombre.

Se omiten las historias, las llamadas y Note to Self. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a un chat existente. Si escribes en la conversación, el mensaje se envía sin citar otro mensaje. El borrador de una tarea solo cita su mensaje original si otra persona ha escrito en el mismo chat desde entonces. Los mensajes se envían de uno en uno, con una pausa entre ellos.

Si recibes una tarea por correo, pero hablas con esa persona por Signal, dilo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a Signal para que lo revises y lo envíes. Nunca inicia un chat nuevo.

Las reacciones aparecen en el mensaje. Pasa el cursor por encima o mantenlo pulsado para reaccionar desde tu cuenta de Signal vinculada. Vuelve a elegir el mismo emoji para quitar la reacción o elige otro para cambiarla.

## Cómo conectarlo

1. En el panel, abre **Conexiones** y luego **Chat**, y selecciona los chats de Signal.
2. En tu móvil, abre Ajustes en Signal, pulsa **Dispositivos vinculados**, **Vincular nuevo dispositivo** y escanea el código.

Para escanearlo necesitas una segunda pantalla: Signal solo permite vincular un dispositivo mediante un código QR. También puedes ejecutar `assistant connect signal` en un terminal y escanear el código que aparece.

Tu Machine guarda en ella las claves del dispositivo vinculado. Nunca salen de ella.

## Si deja de funcionar

Usa signal-cli, un cliente de Signal no oficial. Tu Machine descarga una versión específica y comprueba su suma de verificación antes de ejecutarla. Signal puede dejar de aceptarlo en cualquier momento.

- **Signal desvinculó esta Machine**: la quitaste desde tu móvil o Signal terminó la vinculación. Pulsa **Reconectar** en **Conexiones** y escanea un código nuevo.
- **Actualiza The Machine para Signal**: Signal ya no acepta el cliente de Signal de esta Machine. Actualiza The Machine.

## Cómo quitarlo

En **Conexiones**, abre los chats de Signal y pulsa **Detalles** y luego **Desconectar**. Tu Machine borra las claves y todo lo que guardaba de Signal. Después, quítala también desde tu móvil: abre Signal, Ajustes, pulsa **Dispositivos vinculados**, toca The Machine y desvincúlala.
