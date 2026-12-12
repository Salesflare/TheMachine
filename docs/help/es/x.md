---
title: X
area: connections
summary: Tus menciones, respuestas y mensajes directos en X, en el navegador de tu Machine. Solo envía cuando lo apruebas.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: fb0c25064edfc2fe
---
## Qué lee

Tus menciones, respuestas y mensajes directos en X, en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído y no puede leer los mensajes cifrados de X Chat.

## Qué puede enviar

Un mensaje directo cuando pulsas **Enviar** en [Bandeja de entrada](inbox.md), o una respuesta o un mensaje directo que apruebas en una tarea. Tu Machine usa la cuenta conectada a la conversación y espera si todavía está cambiando de cuenta para atender otra solicitud de X.

X está trasladando las cuentas a una nueva aplicación web. Si tu cuenta ya la tiene, tu Machine todavía no puede enviar respuestas. Por eso, una respuesta que apruebes se detiene antes de publicarse y te avisa. Los mensajes directos sí se envían.

Esto no usa la API oficial de X. Es muy poco probable que leer y enviar alguna respuesta que hayas aprobado cause problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

Usa X para reaccionar a un mensaje directo. Esta conexión no puede enviar reacciones.

## Conectarla

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre X, escribe tu nombre de usuario sin la @ e inicia sesión en X desde el navegador de tu Machine cuando te lo pida. Después, pulsa **Conectar**.

En tu propio ordenador:

1. En el panel, abre **Conexiones**, luego **Chat** y elige X.
2. Elige **Trabajo** y su empresa, o **Personal**. Escribe tu nombre de usuario sin la @ y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en X** e inicia sesión en el navegador de tu Machine. La conexión se establece automáticamente cuando hayas iniciado sesión.

También puedes ejecutar `assistant connect x` en un terminal.

Si X cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Quitarla

- En el panel: abre **Conexiones**, selecciona X y pulsa **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a X en tu página de configuración.

## Cerrar su sesión en X

En X, abre Ajustes, Seguridad y acceso a la cuenta, Aplicaciones y sesiones, Sesiones y cierra la sesión del navegador de tu Machine.
