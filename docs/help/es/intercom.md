---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Responde como tú, pero solo después de que la envíes.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 820cee3d0cd1a5e6
---
## Qué lee

Las conversaciones con clientes de tu espacio de trabajo de Intercom: los últimos 7 días al conectarlo y, después, las nuevas a medida que llegan. También lee a qué espacio de trabajo y compañero pertenece el inicio de sesión y, si tu equipo inició una conversación, a qué cliente se envió, para mostrar su nombre.

## Qué puede hacer

Con tu propio **Inicio de sesión con Intercom**, puede responder en una conversación como tú, pero solo después de que pulses **Enviar** en ese texto exacto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Si compartes tu propio Intercom con tu Fleet, se mantienen las respuestas. Un Intercom que se comparte contigo a través de tu Fleet solo permite leer.

## Tareas de Intercom

Una tarea de Intercom muestra al cliente. **Leer mensaje** abre la conversación, y el menú **⋮** incluye **Abrir en Intercom**. Cada mensaje aparece bajo el nombre de quien lo escribió: el cliente a un lado, y tu equipo y su bot al otro. Esto también ocurre cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, salvo que pidas enviarla por correo.

Solo se convierten en tareas las conversaciones que tienes asignadas o que aún no están asignadas a nadie. Cuando un compañero se hace cargo de una en Intercom, su tarea se cierra automáticamente y puedes usar **Deshacer**. En un Intercom que se comparte contigo, tus conversaciones son las asignadas al compañero con el que escribes.

Una tarea de Intercom también se cierra automáticamente si alguien del equipo cierra la conversación en Intercom o la responde y el cliente no ha vuelto a escribir, siempre que la tarea solo pidiera responder. Esto también cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, una pausa o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque se comparte contigo solo para leer, las respuestas están desactivadas o no está conectada), el borrador se envía por correo en su lugar. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea se vuelve a redactar como respuesta en Intercom. No se envía nada hasta que lo envíes.

Si tienes tu propio Intercom y otro compartido contigo para el mismo espacio de trabajo, no leen los dos: el compartido queda en pausa y las conversaciones pasan al tuyo, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza a The Machine (de Salesflare) en Intercom. Volverás al lugar donde empezaste.

Si inicias sesión en otro espacio de trabajo, se añade una segunda cuenta de Intercom.

¿Te conectaste antes de diciembre de 2026? Es posible que Intercom aún no permita que The Machine lea los contactos. En ese caso, una conversación iniciada por tu equipo mostrará «Remitente desconocido». Si ocurre, una tarea te pedirá que **Reconectar** una vez. Después, las conversaciones que ya se habían importado también mostrarán el nombre del cliente, poco a poco.

¿Sigue apareciendo después de reconectar? Entonces no puedes autorizar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom que pueda instalar aplicaciones que inicie sesión.

Intercom siempre cuenta como trabajo, para la empresa que aparece en el nombre de su espacio de trabajo.

## Comparte con tu Fleet de trabajo

En **Fleet**, abre tu Fleet de trabajo, ve a **Conexiones compartidas** y elige **Compartir Intercom**. Comprueba los nombres y las direcciones de correo para elegir quién tendrá acceso. Pulsa **Inicia sesión para compartir**, inicia sesión en el mismo espacio de trabajo y autoriza **The Machine (solo lectura)**. Cada compañero tendrá un inicio de sesión independiente que solo permite leer. Tu conexión seguirá permitiendo responder. Si aún no está disponible el inicio de sesión de solo lectura, tendrás que esperar para compartirla.

¿Ya compartes tu propio inicio de sesión? En **Conexiones**, abre Intercom y elige **Cambiar a solo lectura**. Tus compañeros podrán seguir leyendo mientras inicias sesión. La próxima vez que se sincronicen, la Machine de cada compañero sustituirá la copia anterior. Para revocar cualquier copia antigua fuera de The Machine, desinstala **The Machine** en Intercom y vuelve a conectar tu conexión para recuperar las respuestas.

Cuando alguien se vaya o dejes de compartir, su Machine eliminará la copia compartida. Para revocar un inicio de sesión de solo lectura en Intercom, ve a **Ajustes**, **Apps**, **Aplicaciones instaladas** y desinstala **The Machine (solo lectura)**. Tus respuestas seguirán funcionando. Si aún compartes la conexión, vuelve a iniciar sesión para que tus compañeros puedan seguir leyendo.

Si compartiste un token pegado en la CLI, cuando alguien se vaya tendrás que sustituirlo por un token de una aplicación de solo lectura específica. Revoca el token antiguo en Intercom.

## Elimínalo

- En el panel: **Conexiones**, abre Intercom, **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstálalo en Intercom

En Intercom, abre **Ajustes**, **Apps**, **Aplicaciones instaladas** y elimina The Machine.
