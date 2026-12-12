---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando envías el mensaje, y en tu nombre.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: c7f4718f3633acbf
---
## Qué lee

Las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, a partir de ahí, las nuevas que van llegando. También lee a qué espacio de trabajo y compañero corresponde el inicio de sesión y, si tu equipo inició una conversación, a qué cliente iba dirigida para mostrar su nombre.

La bandeja de entrada y el visor de mensajes mantienen los espacios entre párrafos de cada burbuja, también en una conexión de solo lectura que hayan compartido contigo. Los saltos de línea sencillos se mantienen. Las conversaciones más antiguas recuperan el espaciado cuando llegan mediante una sincronización normal.

## Qué puede hacer

Si conectas tu propia cuenta con **Iniciar sesión con Intercom**, puede responder en una conversación en tu nombre, pero solo después de que pulses **Enviar** en ese texto exacto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Si compartes tu propio Intercom con tu Fleet, se conservan tus respuestas. Si alguien comparte contigo un Intercom a través de su Fleet, solo puedes leerlo.

Esta conexión no admite reacciones a mensajes.

## Tareas de Intercom

Una tarea de Intercom muestra el cliente, y **Leer mensaje** abre la conversación. En el menú **⋮** también encontrarás **Abrir en Intercom**. Cada mensaje aparece debajo del nombre de quien lo escribió: el cliente a un lado, y tu equipo y su bot al otro. Esto también se aplica cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, a menos que pidas enviarla por correo.

Solo se convierten en tareas las conversaciones que tienes asignadas o que aún no están asignadas a nadie. Cuando un compañero se hace cargo de una conversación en Intercom, su tarea se cierra automáticamente y puedes usar **Deshacer**. En un Intercom que hayan compartido contigo, tus conversaciones son las asignadas al compañero con el que escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o responde y el cliente no vuelve a escribir, si la tarea solo pedía responder. Esto también cuenta si respondiste justo antes de que apareciera la tarea, antes de que The Machine leyera tu respuesta. Una nota, una acción de posponer o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom porque solo tienes acceso de lectura, las respuestas están desactivadas o no está conectada, el borrador se envía por correo. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea se vuelve a crear como una respuesta en Intercom. No se envía nada hasta que tú lo envíes.

Si tienes tu propio Intercom y otro compartido para el mismo espacio de trabajo, no se leen los dos: el compartido queda en pausa y sus conversaciones pasan al tuyo, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero emparéjalo con tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Da permiso a The Machine (de Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿Conectaste Intercom antes de diciembre de 2026? Es posible que Intercom aún no permita que The Machine lea los contactos, así que las conversaciones que haya iniciado tu equipo mostrarán «Remitente desconocido». En ese caso, una tarea te pedirá que pulses **Reconectar** una vez. Después, también aparecerá el nombre del cliente en las conversaciones que ya se hayan importado, poco a poco.

¿Sigue apareciendo después de reconectar? Entonces no puedes dar permiso a las apps en ese espacio de trabajo. Pídele a un administrador de Intercom con permiso para instalar apps que inicie sesión.

Intercom siempre cuenta como trabajo, para la empresa que indica el nombre de su espacio de trabajo.

## Compártelo con tu Fleet de trabajo

En **Fleet**, abre tu Fleet de trabajo, ve a **Conexiones compartidas** y elige **Compartir Intercom**. Revisa los nombres y las direcciones de correo para elegir quién tendrá acceso. Pulsa **Inicia sesión para compartir**, inicia sesión en el mismo espacio de trabajo y da permiso a **The Machine (solo lectura)**. Cada compañero tendrá un inicio de sesión independiente que solo permite leer. Tu propia conexión seguirá permitiendo responder. Si todavía no está disponible el inicio de sesión de solo lectura, tendrás que esperar para compartirlo.

¿Ya estás compartiendo tu propio inicio de sesión? En **Conexiones**, abre Intercom y elige **Cambiar a solo lectura**. Tus compañeros podrán seguir leyendo mientras inicias sesión. Sus Machines reemplazarán la copia anterior la próxima vez que se sincronicen. Para revocar cualquier copia antigua fuera de The Machine, desinstala **The Machine** en Intercom y vuelve a conectar tu propia cuenta para recuperar la opción de responder.

Cuando alguien se vaya o dejes de compartir, su Machine eliminará la copia compartida. Para revocar un inicio de sesión de solo lectura en Intercom, ve a **Ajustes**, **Apps**, **Aplicaciones instaladas** y desinstala **The Machine (solo lectura)**. Tus propias respuestas seguirán funcionando. Si sigues compartiendo, vuelve a iniciar sesión para que tus compañeros puedan seguir leyendo.

Si compartiste un token que pegaste en la CLI, cuando alguien se vaya, sustitúyelo por un token de una app específica de solo lectura. Revoca el token antiguo en Intercom.

## Elimínalo

- En el panel: **Conexiones**, abre Intercom, **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

## Desinstálalo en Intercom

En Intercom, ve a Ajustes, Apps, Aplicaciones instaladas y elimina The Machine.
