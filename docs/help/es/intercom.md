---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando envías el mensaje, haciéndose pasar por ti.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 5d948a157a78c1b0
---
## Qué lee

Las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando lo conectas y, después, las nuevas que van llegando. También lee a qué espacio de trabajo y compañero pertenece la sesión iniciada y, si tu equipo inició una conversación, a qué cliente se envió para mostrar su nombre.

La bandeja de entrada y el visor de mensajes dejan espacio entre párrafos de cada burbuja, también en una conexión de solo lectura que se ha compartido contigo. Los saltos de línea sencillos se mantienen. Las conversaciones antiguas recuperan el espaciado cuando se sincronizan con normalidad.

## Qué puede hacer

Con tu propio **Inicio de sesión con Intercom**, puede responder en una conversación haciéndose pasar por ti, pero solo después de que pulses **Enviar** en ese texto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Si compartes tu propio Intercom con tu Fleet, se conservan tus respuestas. Un Intercom que se haya compartido contigo a través de tu Fleet solo permite leer.

## Tareas de Intercom

Una tarea de Intercom muestra al cliente. **Leer mensaje** abre la conversación, y en su menú **⋮** encontrarás **Abrir en Intercom**. Cada mensaje aparece bajo el nombre de quien lo escribió: el cliente en un lado y tu equipo y su bot en el otro, también cuando un compañero o una campaña inició la conversación. La respuesta se envía en esa conversación, salvo que pidas enviarla por correo.

Solo se convierten en tareas las conversaciones que tienes asignadas o que aún no tiene asignadas nadie. Cuando un compañero se encarga de una conversación en Intercom, la tarea se cierra automáticamente y aparece **Deshacer**. En un Intercom compartido contigo, las conversaciones que te corresponden son las asignadas al compañero con cuya identidad escribes.

Una tarea de Intercom también se cierra automáticamente cuando alguien del equipo cierra la conversación en Intercom o la responde y el cliente no vuelve a escribir, si la tarea solo pedía una respuesta. También cuenta si respondiste justo antes de que apareciera la tarea, antes de que The Machine leyera tu respuesta. Una nota, una pausa o la respuesta de un bot nunca cuentan.

Si tu Machine no puede responder en Intercom (porque solo tienes acceso de lectura, las respuestas no están activadas o no está conectado), el borrador se envía por correo. La tarea explica por qué y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea se vuelve a crear como una respuesta en Intercom. No se envía nada hasta que lo envías.

Si tienes tu propio Intercom y otro compartido contigo para el mismo espacio de trabajo, no se leen los dos: el compartido queda en pausa y sus conversaciones pasan al tuyo, una sola vez cada una.

## Conéctalo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, si tienes una Machine alojada, en su página de configuración, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, primero vincula la Machine a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza The Machine (creada por Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añade una segunda cuenta de Intercom.

¿Lo conectaste antes de diciembre de 2026? Puede que Intercom aún no permita que The Machine lea los contactos, así que las conversaciones que inició tu equipo aparecen con el remitente «Remitente desconocido». En ese caso, una tarea te pedirá que **Reconectar** una vez. Después, las conversaciones que ya había importado también mostrarán el nombre del cliente, poco a poco.

¿Sigue apareciendo? Entonces no puedes autorizar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom que pueda instalar aplicaciones que inicie sesión.

Intercom siempre se considera de trabajo, para la empresa que indica el nombre de su espacio de trabajo.

## Compártelo con tu Fleet de trabajo

En **Fleet**, abre tu Fleet de trabajo, ve a **Conexiones compartidas** y elige **Compartir Intercom**. Comprueba los nombres y las direcciones de correo para elegir quién tendrá acceso. Pulsa **Inicia sesión para compartir**, inicia sesión en el mismo espacio de trabajo y autoriza **The Machine (solo lectura)**. Cada compañero tendrá una sesión independiente que solo permite leer. Tu propia conexión seguirá permitiendo responder. Si aún no está disponible el inicio de sesión de solo lectura, tendrás que esperar para compartirlo.

¿Ya compartes tu propia sesión? En **Conexiones**, abre Intercom y elige **Cambiar a solo lectura**. Tus compañeros podrán seguir leyendo mientras inicias sesión. La próxima vez que se sincronicen, sus Machines sustituirán la copia anterior. Para revocar cualquier copia antigua fuera de The Machine, desinstala **The Machine** en Intercom y vuelve a conectar tu propia conexión para recuperar la opción de responder.

Cuando alguien se vaya o dejes de compartir, su Machine eliminará la copia compartida. Para revocar una sesión de solo lectura en Intercom, ve a **Ajustes**, **Apps**, **Aplicaciones instaladas** y desinstala **The Machine (solo lectura)**. Tus respuestas seguirán funcionando. Si sigues compartiendo, vuelve a iniciar sesión para que tus compañeros puedan seguir leyendo.

Si compartiste un token que pegaste en la CLI, cuando alguien se vaya, sustitúyelo por un token de una aplicación específica de solo lectura. Revoca el token anterior en Intercom.

## Elimínalo

- En el panel: **Conexiones**, abre Intercom, **Detalles** y luego **Desconectar**. Dejará de leer. Se conservará lo que ya había importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

## Desinstálalo en Intercom

En Intercom, abre Settings, Apps, Installed apps y elimina The Machine.
