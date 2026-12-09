---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde como tú cuando se lo indicas.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f9a54fc30297158e
---
## Qué lee

Lee las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas que van llegando. También lee a qué espacio de trabajo y compañero pertenece la cuenta con la que inicias sesión. Si tu equipo inició una conversación, lee a qué cliente se envió para mostrar su nombre.

## Qué puede hacer

Si conectas tu propio Intercom con **Iniciar sesión con Intercom**, puede responder en una conversación como tú, pero solo después de que pulses **Enviar** en ese texto exacto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Una conexión de Intercom que te hayan compartido a través de tu Fleet solo permite leer.

## Tareas de Intercom

Una tarea de Intercom muestra al cliente. **Leer mensaje** abre la conversación e incluye un enlace a ella en Intercom. Cada mensaje aparece bajo el nombre de quien lo escribió: el cliente a un lado, y tu equipo y su bot al otro. También ocurre así cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, a menos que pidas enviarla por correo.

Solo se convierten en tareas las conversaciones asignadas a ti o que aún no están asignadas a nadie. Cuando un compañero se hace cargo de una conversación en Intercom, su tarea se cierra automáticamente y puedes pulsar **Deshacer**. En una conexión de Intercom que te hayan compartido, tus conversaciones son las asignadas al compañero con el que escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom, o cuando responde y el cliente no ha vuelto a escribir, si la tarea solo pedía responder. Esto también cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, posponer la tarea o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque solo tiene permiso de lectura, no están activadas las respuestas o no está conectada), el borrador se prepara para enviarlo por correo en su lugar. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea vuelve a redactarse como respuesta en Intercom. No se envía nada hasta que lo envíes tú.

Si tienes tu propio Intercom y otro compartido contigo para el mismo espacio de trabajo, no leen ambos: la conexión compartida queda inactiva y sus conversaciones pasan a la tuya, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, vincula primero la Machine a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza a The Machine (creada por Salesflare) en Intercom. Volverás al lugar donde empezaste.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿La conectaste antes de diciembre de 2026? Puede que una conversación iniciada por tu equipo no muestre ningún cliente hasta que vuelvas a iniciar sesión. Si ocurre, una tarea te pedirá que pulses **Reconectar** una vez.

Intercom siempre cuenta como trabajo para la empresa cuyo nombre aparece en el espacio de trabajo.

## Quítalo

- En el panel: **Conexiones**, abre Intercom y pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstálalo en Intercom

En Intercom, abre **Ajustes**, Apps, Aplicaciones instaladas y elimina The Machine.
