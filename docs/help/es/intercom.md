---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando se lo indicas, en tu nombre.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## Qué lee

Las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días al conectarlo y, después, las nuevas a medida que llegan. También lee a qué espacio de trabajo y compañero pertenece la cuenta con la que inicias sesión y, si tu equipo inició una conversación, a qué cliente se envió, para mostrar su nombre.

## Qué puede hacer

Si conectas tu propio Intercom con **Iniciar sesión con Intercom**, puede responder en una conversación en tu nombre, pero solo después de que pulses **Enviar** en ese texto exacto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Un Intercom que te hayan compartido a través de tu Fleet solo permite leer.

## Tareas de Intercom

Una tarea de Intercom muestra al cliente. **Leer mensaje** abre la conversación y contiene un enlace a ella en Intercom. Los mensajes aparecen bajo el nombre de quien los escribió: el cliente por un lado, y tu equipo y su bot por el otro, también cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, salvo que pidas enviarla por correo.

Solo se convierten en tareas las conversaciones que tienes asignadas o que aún no tiene asignadas nadie. Cuando un compañero se hace cargo de una en Intercom, su tarea se cierra automáticamente y puedes pulsar **Deshacer**. En un Intercom que te han compartido, tus conversaciones son las asignadas al compañero con el que escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o responde y el cliente no ha vuelto a escribir, si la tarea solo pedía responder. Esto también cuenta si respondiste justo antes de que apareciera la tarea, antes de que The Machine leyera tu respuesta. Una nota, una conversación pospuesta o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque solo te lo han compartido para leer, las respuestas están desactivadas o no está conectado), el borrador se prepara para enviarlo por correo. La tarea explica por qué y te pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea vuelve a aparecer como una respuesta en Intercom. No se envía nada hasta que lo envíes.

Tu propio Intercom y otro que te hayan compartido para el mismo espacio de trabajo no leen ambos las conversaciones: el compartido queda en pausa y las conversaciones pasan al tuyo, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. En tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza a The Machine (creada por Salesflare) en Intercom. Volverás al lugar donde empezaste.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿Lo conectaste antes de diciembre de 2026? Puede que las conversaciones que inició tu equipo no muestren el nombre del cliente hasta que vuelvas a iniciar sesión. Si ocurre, una tarea te pedirá que pulses **Reconectar** una vez. Después, las conversaciones que ya se habían importado también mostrarán el nombre del cliente, poco a poco.

Intercom siempre cuenta como trabajo para la empresa que indica el nombre de su espacio de trabajo.

## Elimínalo

- En el panel: **Conexiones**, abre Intercom y pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstálalo en Intercom

En Intercom, abre Ajustes, Aplicaciones y Aplicaciones instaladas, y elimina The Machine.
