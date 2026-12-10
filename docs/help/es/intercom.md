---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando se lo indicas, como si fueras tú.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 964a0a9b33dd3561
---
## Qué lee

Las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas que van llegando. También lee a qué espacio de trabajo y compañero pertenece el inicio de sesión y, si tu equipo inició una conversación, a qué cliente se envió para mostrar su nombre.

## Qué puede hacer

Con tu propio **Iniciar sesión con Intercom**, puede responder en una conversación como si fueras tú, pero solo después de que pulses **Enviar** para ese texto concreto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Una conexión de Intercom que te hayan compartido a través de tu Fleet solo permite leer.

## Tareas de Intercom

Una tarea de Intercom muestra al cliente. **Leer mensaje** abre la conversación, con **Abrir en Intercom** en el menú **⋮**. Los mensajes aparecen bajo el nombre de quien los escribió: el cliente a un lado y tu equipo y su bot al otro, incluso si la conversación la inició un compañero o una campaña. La respuesta se envía en esa conversación, a menos que pidas enviarla por correo.

Solo se convierten en tareas las conversaciones que tienes asignadas o que todavía no están asignadas a nadie. Cuando un compañero se hace cargo de una en Intercom, la tarea se cierra automáticamente y aparece **Deshacer**. En una conexión de Intercom que te hayan compartido, tus conversaciones son las asignadas al compañero con el que escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o responde y el cliente no vuelve a escribir, si la tarea solo pedía responder. Esto también cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, una tarea pospuesta o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque la conexión es compartida y solo permite leer, las respuestas no están activadas o no está conectada), el borrador se envía por correo. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. La tarea se vuelve a crear como una respuesta en Intercom. No se envía nada hasta que lo hagas.

Si tienes tu propio Intercom y otro compartido para el mismo espacio de trabajo, no se leen ambos: el compartido queda en pausa y sus conversaciones pasan al tuyo, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza a The Machine (creada por Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿La conectaste antes de diciembre de 2026? Es posible que Intercom todavía no permita que The Machine lea los contactos, así que las conversaciones que inició tu equipo aparecen con el remitente «Desconocido». Si ocurre, una tarea te lo indicará y te pedirá que **Reconectar** una vez, también si compartes la conexión con tu equipo. Después, las conversaciones que ya se hayan importado también mostrarán el nombre del cliente, poco a poco.

¿Sigue apareciendo «Desconocido» después de volver a conectar? Entonces no puedes autorizar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom que pueda instalar aplicaciones que inicie sesión.

Intercom siempre cuenta como trabajo, para la empresa que indique el nombre de su espacio de trabajo.

## Quitar la conexión

- En el panel: **Conexiones**, abre Intercom, **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstalarla en Intercom

En Intercom, abre Ajustes, Aplicaciones, Aplicaciones instaladas y quita The Machine.
