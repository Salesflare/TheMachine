---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando tú envías el mensaje, en tu nombre.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 32c0d9170bd3d466
---
## Qué lee

Lee las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas que van llegando. También lee a qué espacio de trabajo y compañero pertenece la sesión, y, si tu equipo inició una conversación, a qué cliente se envió para mostrar su nombre.

La bandeja de entrada y el visor de mensajes dejan espacio entre los párrafos de cada mensaje, también en una conexión de solo lectura que hayan compartido contigo. Los saltos de línea simples se mantienen. Las conversaciones antiguas recuperan el espaciado cuando vuelven a sincronizarse con normalidad.

## Qué puede hacer

Si conectas tu propio Intercom con **Iniciar sesión con Intercom**, puede responder en una conversación en tu nombre, pero solo después de que pulses **Enviar** en ese texto concreto. Nunca asigna conversaciones, las cierra, les añade etiquetas ni escribe notas. Si compartes tu propio Intercom con tu Fleet, se conservan tus respuestas. Si te comparten un Intercom a través de tu Fleet, solo puede leer.

Esta conexión no admite reacciones a los mensajes.

## Tareas de Intercom

Una tarea de Intercom muestra el nombre del cliente, y **Leer mensaje** abre la conversación. En el menú **⋮** aparece la opción **Abrir en Intercom**. Cada mensaje aparece bajo el nombre de quien lo escribió: el cliente por un lado y tu equipo y su bot por el otro, también cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, salvo que pidas enviarla por correo.

Una conversación de una bandeja de entrada de soporte compartida sigue siendo del equipo, a menos que te la asignen, te la pidan o un compañero te la pase. Cuando un compañero se hace cargo de una conversación en Intercom, su tarea se cierra automáticamente y aparece **Deshacer**. En un Intercom que te hayan compartido, tus conversaciones son las que están asignadas al compañero en cuyo nombre escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o la responde y el cliente no ha vuelto a escribir, si la tarea solo pedía una respuesta. También cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, una conversación pospuesta o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque solo te lo han compartido para leer, las respuestas no están activadas o no está conectado), el borrador se prepara para enviarlo por correo. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea se vuelve a crear como respuesta en Intercom. No se envía nada hasta que lo envíes tú.

Si tienes tu propio Intercom y otro te lo han compartido para el mismo espacio de trabajo, no se leen los dos: el compartido queda en pausa y sus conversaciones pasan al tuyo, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza a The Machine (creada por Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿Conectaste la cuenta antes de diciembre de 2026? Puede que Intercom aún no permita que The Machine lea los contactos, así que las conversaciones iniciadas por tu equipo aparecerán con el remitente «Desconocido». Si ocurre, una tarea te pedirá que pulses **Reconectar** una vez. Después, las conversaciones que ya se importaron también mostrarán el nombre del cliente, poco a poco.

¿Sigue apareciendo «Desconocido» después de reconectar? No puedes autorizar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom que pueda instalar aplicaciones que inicie sesión.

Intercom siempre cuenta como trabajo, para la empresa que indica el nombre de su espacio de trabajo.

## Compártelo con tu Fleet de trabajo

En **Fleet**, abre tu Fleet de trabajo, ve a **Conexiones compartidas** y elige **Compartir Intercom**. Revisa los nombres y las direcciones de correo para elegir quién tendrá acceso. Pulsa **Inicia sesión para compartir**, inicia sesión en el mismo espacio de trabajo y autoriza **The Machine (solo lectura)**. Tus compañeros iniciarán sesión por separado y solo podrán leer. Tu propia conexión seguirá respondiendo. Si todavía no está disponible el inicio de sesión de solo lectura, no se podrá compartir por ahora.

¿Ya estás compartiendo tu propia sesión? En **Conexiones**, abre Intercom y elige **Cambiar a solo lectura**. Tus compañeros podrán seguir leyendo mientras inicias sesión. Sus Machines sustituirán la copia anterior la próxima vez que se sincronicen. Para revocar cualquier copia antigua fuera de The Machine, desinstala **The Machine** en Intercom y vuelve a conectar tu cuenta para recuperar la opción de responder.

Cuando alguien se vaya o dejes de compartir, su Machine eliminará la copia compartida. Para revocar una sesión de solo lectura en Intercom, ve a **Ajustes**, **Apps**, **Apps instaladas** y desinstala **The Machine (solo lectura)**. Tus propias respuestas seguirán funcionando. Si todavía compartes la cuenta, vuelve a iniciar sesión para que tus compañeros puedan seguir leyendo.

Si compartiste un token que pegaste en la CLI, cuando alguien se vaya sustitúyelo por un token de una aplicación de solo lectura específica. Revoca el token anterior en Intercom.

## Elimínalo

- En el panel: **Conexiones**, abre Intercom, **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstálalo en Intercom

En Intercom, abre Settings, Apps, Installed apps y quita The Machine.
