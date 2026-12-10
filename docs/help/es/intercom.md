---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando envías la respuesta, como si fueras tú.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 9a2a6697452ff12d
---
## Qué lee

Lee las conversaciones con clientes de tu espacio de trabajo de Intercom de los últimos 7 días cuando la conectas y, después, las nuevas según llegan. También lee a qué espacio de trabajo y compañero de equipo corresponde la sesión, y, si tu equipo inició una conversación, a qué cliente se envió para mostrar su nombre.

## Qué puede hacer

Si conectas tu propio **Iniciar sesión con Intercom**, puede responder en una conversación como si fueras tú, pero solo después de que pulses **Enviar** en ese texto exacto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Si compartes tu propio Intercom con tu Fleet, se conservan tus respuestas. Un Intercom que compartan contigo a través de tu Fleet solo puede leer.

## Tareas de Intercom

Una tarea de Intercom muestra el nombre del cliente. **Leer mensaje** abre la conversación, y en su menú **⋮** encontrarás **Abrir en Intercom**. Los mensajes aparecen agrupados por remitente: el cliente por un lado, y tu equipo y su bot por otro. Esto también se aplica cuando un compañero de equipo o una campaña inició la conversación. La respuesta se envía en esa conversación, a menos que pidas enviarla por correo.

Solo se crean tareas para las conversaciones que tienes asignadas o que aún no están asignadas a nadie. Cuando un compañero de equipo se hace cargo de una en Intercom, la tarea se cierra sola y aparece **Deshacer**. En un Intercom que compartan contigo, tus conversaciones son las que están asignadas al compañero de equipo con el que escribes.

Una tarea de Intercom también se cierra sola cuando alguien del equipo cierra la conversación en Intercom, o responde y el cliente no vuelve a escribir, si la tarea solo pedía responder. Esto también cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, una tarea pospuesta o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque solo tienes acceso de lectura, las respuestas no están activadas o no está conectado), el borrador se envía por correo. La tarea explica por qué y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea vuelve a crearse como respuesta en Intercom. No se envía nada hasta que lo envíes.

Tu propio Intercom y otro que compartan contigo para el mismo espacio de trabajo no leen a la vez: el compartido queda en pausa y sus conversaciones se incorporan a tu Intercom, una sola vez cada una.

## Conectarlo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, vincúlala primero a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza a The Machine (creada por Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿La conectaste antes de diciembre de 2026? Es posible que Intercom aún no permita que The Machine lea los contactos, así que las conversaciones que haya iniciado tu equipo mostrarán «Remitente desconocido». Si ocurre, una tarea te lo indicará y te pedirá que pulses **Reconectar** una vez. Esto también se aplica si compartes la conexión con tu equipo. Después, el nombre del cliente aparecerá también en las conversaciones que ya se hayan importado, poco a poco.

¿Sigue apareciendo después de reconectar? Entonces no puedes autorizar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom que pueda instalarlas que inicie sesión.

Intercom siempre cuenta como trabajo, para la empresa que aparece en el nombre de su espacio de trabajo.

## Quitarla

- En el panel: **Conexiones**, abre Intercom, **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstalarla en Intercom

En Intercom, abre Ajustes, Aplicaciones, Aplicaciones instaladas y elimina The Machine.
