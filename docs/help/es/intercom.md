---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando tú envías el mensaje, en tu nombre.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 1d52ea0388eb30f0
---
## Qué lee

Lee las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas a medida que llegan. También lee a qué espacio de trabajo y compañero pertenece la sesión iniciada y, si tu equipo empezó una conversación, a qué cliente se envió, para mostrar su nombre.

## Qué puede hacer

Si conectas tu propio Intercom con **Inicia sesión con Intercom**, puede responder en una conversación en tu nombre, pero solo después de que pulses **Enviar** para enviar ese texto concreto. Nunca asigna conversaciones, las cierra, añade etiquetas ni escribe notas. Si compartes un Intercom con tu Fleet, solo lo consulta.

## Tareas de Intercom

Una tarea de Intercom muestra el nombre del cliente. **Leer mensaje** abre la conversación e incluye un enlace a ella en Intercom. Cada mensaje aparece debajo del nombre de quien lo escribió: el cliente en un lado, y tu equipo y su bot en el otro, también cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, a menos que pidas que se envíe por correo.

Solo se convierten en tareas las conversaciones que tienes asignadas o que aún no tiene asignadas nadie. Cuando un compañero se hace cargo de una conversación en Intercom, su tarea se cierra automáticamente y aparece **Deshacer**. En un Intercom que tienes compartido, tus conversaciones son las asignadas al compañero en cuyo nombre escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o responde y el cliente no ha escrito desde entonces, si la tarea solo pedía una respuesta. Esto también cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, posponer la tarea o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque solo tienes acceso de lectura, las respuestas no están activadas o no está conectado), el borrador se envía por correo. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea se vuelve a crear como una respuesta en Intercom. No se envía nada hasta que tú lo envíes.

Si tienes tu propio Intercom y otro compartido para el mismo espacio de trabajo, no se leen los dos: el compartido queda en pausa y sus conversaciones pasan al tuyo, una sola vez cada una.

## Conectarlo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Inicia sesión con Intercom**.
3. Da permiso a The Machine (creada por Salesflare) en Intercom. Volverás a la página donde empezaste.

Si inicias sesión en otro espacio de trabajo, se añade una segunda cuenta de Intercom.

¿La conectaste antes de diciembre de 2026? Es posible que Intercom aún no permita que The Machine lea los contactos. En ese caso, las conversaciones iniciadas por tu equipo muestran «Remitente desconocido». Si ocurre, una tarea te lo indicará y te pedirá que pulses **Reconectar** una vez, también si compartes la conexión con tu equipo. Después, las conversaciones que ya se habían importado también mostrarán el nombre del cliente, de una en una.

¿Sigue apareciendo «Remitente desconocido» después de volver a conectar? Entonces no puedes aprobar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom con permiso para instalar aplicaciones que inicie sesión.

Intercom siempre cuenta como trabajo, para la empresa que aparece en el nombre de su espacio de trabajo.

## Quitar la conexión

- En el panel: **Conexiones**, abre Intercom y pulsa **Detalles** y después **Desconectar**. Dejará de leer. Se conservará lo que ya había importado.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstalarlo en Intercom

En Intercom, abre Settings, Apps, Installed apps y elimina The Machine.
