---
title: X
area: connections
summary: Tus menciones, respuestas y mensajes directos de X, leídos en el navegador de tu Machine. Solo se envían cuando los apruebas.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: a92b40a9e9adfc4b
---
## Qué lee

Tus menciones, respuestas y mensajes directos de X, en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído y no puede leer los mensajes cifrados de X Chat.

## Qué puede enviar

Un mensaje directo cuando pulsas **Enviar** en [Bandeja de entrada](inbox.md), o una respuesta o un mensaje directo que apruebas en una tarea. Tu Machine usa la cuenta asociada a la conversación y espera si todavía está cambiando de cuenta por otra solicitud de X.

X está trasladando las cuentas a una nueva aplicación web. Si tu cuenta ya está en ella, tu Machine todavía no puede enviar respuestas. Por eso, si apruebas una respuesta, se detiene antes de publicarla y te lo indica. Los mensajes directos sí se envían.

Esto no se hace a través de la API oficial de X. Es muy poco probable que leer y enviar alguna respuesta que hayas aprobado cause problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje directo al que están asociadas. Para reaccionar a un mensaje directo, usa X. Esta conexión no puede enviar reacciones.

## Conéctalo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre X, escribe tu nombre de usuario sin la @, inicia sesión en X desde el navegador de tu Machine cuando te lo pida y pulsa **Conectar**.

En tu propio ordenador:

1. En el panel, abre **Conexiones**, luego **Chat** y elige X.
2. Elige **Trabajo** e indica la empresa, o **Personal**. Escribe tu nombre de usuario sin la @ y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en X** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

También puedes ejecutar `assistant connect x` en un terminal.

Si X cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Desconéctalo

- En el panel: abre **Conexiones**, abre X y selecciona **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a X en tu página de configuración.

## Cierra la sesión en X

En X, abre Ajustes, Seguridad y acceso a la cuenta, Aplicaciones y sesiones, Sesiones y cierra la sesión del navegador de tu Machine.
