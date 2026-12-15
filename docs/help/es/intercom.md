---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando se lo indicas, como si fueras tú.
covers: connector:intercom
code: connectors/intercom.py, intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f20834e97e4f9f49
---
## Qué lee

Las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas a medida que llegan. También lee a qué espacio de trabajo y compañero de equipo pertenece la cuenta con la que inicias sesión y, si tu equipo inició una conversación, a qué cliente se envió, para mostrar su nombre.

La bandeja de entrada y el visor de mensajes dejan espacio entre los párrafos de cada burbuja, también cuando usas una conexión de solo lectura que alguien ha compartido contigo. Los saltos de línea se mantienen. Las conversaciones antiguas recuperan su formato cuando se sincronizan con normalidad.

## Qué puede hacer

Con tu propio **Inicio de sesión con Intercom**, puede responder en una conversación como si fueras tú, pero solo después de que pulses **Enviar** en ese texto exacto. Nunca asigna, cierra ni etiqueta conversaciones, ni añade notas. Si compartes tu propio Intercom con tu Fleet, se conservan tus respuestas. Una conexión de Intercom que alguien comparte contigo a través de tu Fleet solo permite leer.

Los archivos adjuntos al borrador se envían con la respuesta y en la misma conversación: hasta 10 archivos y 18 MB en total. Ábrelos desde la tarea antes de enviar. Si Intercom no acepta un archivo, la tarea te lo indica y no se envía nada.

Esta conexión no admite reacciones a mensajes.

## Tareas de Intercom

Una tarea de Intercom muestra el cliente. **Leer mensaje** abre la conversación y, en el menú **⋮**, encontrarás **Abrir en Intercom**. Cada mensaje aparece bajo el nombre de quien lo escribió: el cliente por un lado y tu equipo y su bot por el otro, también si un compañero de equipo o una campaña inició la conversación. La respuesta se envía en esa conversación, con sus archivos adjuntos, a menos que pidas claramente usar otro canal.

Las conversaciones de una bandeja de entrada compartida de atención al cliente se quedan con el equipo, salvo que se te asignen, te pidan a ti o un compañero de equipo te las pase. Cuando un compañero de equipo se hace cargo de una conversación en Intercom, su tarea se cierra automáticamente y puedes **Deshacer** la acción. En una conexión de Intercom que alguien comparte contigo, tus conversaciones son las asignadas al compañero de equipo con cuya cuenta escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o responde y el cliente no ha vuelto a escribir, si la tarea solo pedía una respuesta. También cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, una tarea pospuesta o la respuesta de un bot no cuentan.

Si tu Machine no puede responder en Intercom (porque alguien la ha compartido contigo en modo de solo lectura, las respuestas no están activadas o no está conectada), el borrador se envía por correo en su lugar. La tarea te explica por qué y te pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Entonces, la tarea vuelve a aparecer como una respuesta en Intercom. No se envía nada hasta que lo envíes.

Tu propio Intercom y otro que alguien haya compartido contigo para el mismo espacio de trabajo no leen a la vez: la conexión compartida queda en pausa y sus conversaciones pasan a la tuya, una sola vez cada una.

## Conectarlo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero emparéjalo con tu cuenta.
2. Pulsa **Inicia sesión con Intercom**.
3. Autoriza The Machine (creada por Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿La conectaste antes de diciembre de 2026? Es posible que Intercom aún no permita que The Machine lea los contactos, así que las conversaciones iniciadas por tu equipo mostrarán «Remitente desconocido». Si ocurre, una tarea te pedirá que **Reconectar** una vez. Después, las conversaciones que ya haya importado también mostrarán el nombre del cliente, poco a poco.

¿Sigue apareciendo después de reconectar? Entonces no puedes autorizar apps en ese espacio de trabajo. Pídele a un administrador de Intercom con permiso para instalar apps que inicie sesión.

Intercom siempre se considera trabajo, para la empresa que aparece en el nombre de su espacio de trabajo.

## Compartir con tu Fleet de trabajo

En **Fleet**, abre tu Fleet de trabajo, ve a **Conexiones compartidas** y elige **Compartir Intercom**. Revisa los nombres y las direcciones de correo para elegir quién tendrá acceso. Pulsa **Inicia sesión para compartir**, inicia sesión en el mismo espacio de trabajo y autoriza **The Machine (Read Only)**. Cada compañero de equipo tendrá una cuenta independiente que solo permite leer. Tu conexión seguirá permitiendo responder. Si todavía no está disponible el inicio de sesión de solo lectura, el uso compartido queda en espera.

¿Ya estás compartiendo tu propia cuenta? En **Conexiones**, abre Intercom y elige **Cambiar a solo lectura**. Tus compañeros de equipo podrán seguir leyendo mientras inicias sesión. Sus Machines sustituirán la copia anterior la próxima vez que se sincronicen. Para revocar cualquier copia antigua que esté fuera de The Machine, desinstala **The Machine** en Intercom y vuelve a conectar tu cuenta para recuperar la opción de responder.

Cuando alguien se vaya o dejes de compartir, su Machine eliminará la copia compartida. Para revocar una cuenta de solo lectura en Intercom, ve a **Ajustes**, **Apps**, **Apps instaladas** y desinstala **The Machine (Read Only)**. Tus respuestas seguirán funcionando. Si todavía estás compartiendo la cuenta, vuelve a iniciar sesión para que tus compañeros de equipo puedan seguir leyendo.

Si compartiste un token que pegaste en la CLI, cuando alguien se vaya sustitúyelo por un token de una app específica de solo lectura. Revoca el token antiguo en Intercom.

## Quitarla

- En el panel: **Conexiones**, abre Intercom, **Detalles** y, después, **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- En una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

## Desinstalarla en Intercom

En Intercom, abre Ajustes, Apps y Apps instaladas, y elimina The Machine.
