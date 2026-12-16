---
title: X
area: connections
summary: Tus menciones, respuestas y mensajes directos de X, en el navegador de tu Machine. Solo se envían cuando das tu visto bueno.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: bdd4089feebbc102
---
## Qué lee

Tus menciones, respuestas y mensajes directos de X, en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído y no puede leer los mensajes cifrados de X Chat.

Un mensaje de las [Notificaciones de Android](android.md) puede adelantar la siguiente comprobación durante tus horas de vigilia. Si coincide con un chat de la [Bandeja de entrada](inbox.md), se muestra una vista previa hasta que llega el mensaje completo.

## Qué puede enviar

Un mensaje directo cuando pulsas **Enviar** en la [Bandeja de entrada](inbox.md), o una respuesta o un mensaje directo que apruebas en una tarea. Tu Machine usa la cuenta conectada a la conversación y espera si todavía está cambiando de cuenta para atender otra solicitud de X.

X está pasando las cuentas a una nueva aplicación web. Si ya tienes acceso, tu Machine aún no puede enviar respuestas. Por eso, una respuesta que apruebes se detiene antes de publicarse y te lo indica. Los mensajes directos sí se envían.

Esto no se hace a través de la API oficial de X. Leer y enviar de vez en cuando una respuesta que hayas aprobado es muy poco probable que cause problemas. Los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje directo al que corresponden. Para reaccionar a un mensaje directo, usa X. Esta conexión no puede enviar reacciones.

## Conéctalo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre X, escribe tu nombre de usuario sin la @ e inicia sesión en X desde el navegador de tu Machine cuando te lo pida. Después, pulsa **Conectar**.

En tu propio ordenador:

1. En el panel, abre **Conexiones**, luego **Chat** y elige X.
2. Elige **Trabajo** con la empresa o **Personal**, escribe tu nombre de usuario sin la @ y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en X** e inicia sesión desde el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

También puedes ejecutar `assistant connect x` en un terminal.

Si X cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Quitarla

- En el panel: abre **Conexiones**, selecciona X y ve a **Detalles**. Después, pulsa **Desconectar**. Dejará de leer. Se conservará lo que ya haya recibido.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a X en tu página de configuración.

## Cerrar la sesión en X

En X, abre Ajustes, Seguridad y acceso a la cuenta, Aplicaciones y sesiones, Sesiones y cierra la sesión del navegador de tu Machine.
