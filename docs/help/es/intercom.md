---
title: Intercom
area: connections
summary: Conversaciones con clientes en tu espacio de trabajo de Intercom. Solo responde cuando envías la respuesta, en tu nombre.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 38d3034b60dcf990
---
## Qué lee

Lee las conversaciones con clientes de tu espacio de trabajo de Intercom: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas que van llegando. También lee a qué espacio de trabajo y compañero corresponde la cuenta con la que inicias sesión. Si tu equipo inició una conversación, lee a qué cliente se envió para mostrar su nombre.

La bandeja de entrada y el visor de mensajes mantienen el espacio entre párrafos en cada bocadillo, también en las conexiones de solo lectura que comparten contigo. Los saltos de línea sencillos se mantienen. Las conversaciones antiguas recuperan el espaciado cuando se sincronizan con normalidad.

## Qué puede hacer

Con tu propio **Iniciar sesión con Intercom**, puede responder en una conversación en tu nombre, pero solo después de que pulses **Enviar** en ese texto concreto. Nunca asigna, cierra ni etiqueta conversaciones, ni escribe notas. Si compartes tu propio Intercom con tu Fleet, puedes seguir respondiendo. Si te comparten un Intercom a través de tu Fleet, solo puede leer.

Los archivos adjuntos al borrador se envían con la respuesta en la misma conversación: hasta 10 archivos y 18 MB en total. Ábrelos desde la tarea antes de enviar. Si Intercom rechaza un archivo, la tarea te lo indica y no se envía nada.

Esta conexión no admite reacciones a mensajes.

## Tareas de Intercom

Una tarea de Intercom muestra el nombre del cliente. **Leer mensaje** abre la conversación, y desde el menú **⋮** puedes elegir **Abrir en Intercom**. Cada mensaje aparece bajo el nombre de quien lo escribió: el cliente por un lado y tu equipo y su bot por otro, también si la conversación la inició un compañero o una campaña. La respuesta se envía en esa conversación, junto con sus archivos, salvo que pidas claramente usar otro canal.

Las conversaciones de una bandeja de entrada compartida de soporte se quedan con el equipo, salvo que te las asignen, pregunten por ti o un compañero te las pase. Cuando un compañero se hace cargo de una conversación en Intercom, su tarea se cierra automáticamente y puedes usar **Deshacer**. Si te han compartido un Intercom, tus conversaciones son las asignadas al compañero en cuyo nombre escribes.

Una tarea de Intercom también se cierra automáticamente si alguien del equipo cierra la conversación en Intercom o responde y el cliente no ha vuelto a escribir, siempre que la tarea solo pidiera responder. Esto también cuenta si respondiste justo antes de que llegara la tarea, antes de que The Machine leyera tu respuesta. Una nota, posponer la conversación o la respuesta de un bot nunca cuentan.

Si tu Machine no puede responder en Intercom (porque te lo han compartido en modo de solo lectura, las respuestas no están activadas o no está conectado), el borrador se envía por correo. La tarea explica el motivo y pregunta **¿Enviar por correo en su lugar?** Para responder en Intercom, pulsa **Conecta tu propio Intercom** en la tarea e inicia sesión. Después, la tarea se vuelve a crear como una respuesta en Intercom. No se envía nada hasta que lo envíes.

Si tienes tu propio Intercom y también te han compartido uno para el mismo espacio de trabajo, no se leen los dos: el compartido queda en pausa y sus conversaciones pasan al tuyo, una sola vez cada una.

## Conectarlo

1. En el panel: **Conexiones**, **Clientes**, Intercom. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Intercom. Si usas tu propio ordenador, vincula primero tu Machine a tu cuenta.
2. Pulsa **Iniciar sesión con Intercom**.
3. Autoriza The Machine (de Salesflare) en Intercom. Volverás al punto de partida.

Si inicias sesión en otro espacio de trabajo, se añadirá una segunda cuenta de Intercom.

¿Conectaste Intercom antes de diciembre de 2026? Puede que Intercom aún no permita que The Machine lea los contactos, así que las conversaciones iniciadas por tu equipo mostrarán «Remitente desconocido». En ese caso, una tarea te pedirá que pulses **Reconectar** una vez. Después, las conversaciones que ya se habían importado también mostrarán el nombre del cliente, poco a poco.

¿Sigue pasando después de reconectar? Entonces no puedes autorizar aplicaciones en ese espacio de trabajo. Pídele a un administrador de Intercom que pueda instalar aplicaciones que inicie sesión.

Intercom siempre se considera de trabajo, para la empresa cuyo nombre aparece en el espacio de trabajo.

## Compartir con tu Fleet de trabajo

En **Fleet**, abre tu Fleet de trabajo, ve a **Conexiones compartidas** y elige **Compartir Intercom**. Comprueba los nombres y las direcciones de correo para elegir quién tendrá acceso. Pulsa **Inicia sesión para compartir**, inicia sesión en el mismo espacio de trabajo y autoriza **The Machine (Read Only)**. Cada compañero iniciará sesión por separado y solo podrá leer. Tu propia conexión seguirá pudiendo responder. Si aún no está disponible el inicio de sesión de solo lectura, tendrás que esperar para compartirla.

¿Ya compartes tu propia cuenta? En **Conexiones**, abre Intercom y elige **Cambiar a solo lectura**. Tus compañeros podrán seguir leyendo mientras inicias sesión. Sus Machines reemplazarán la copia antigua la próxima vez que se sincronicen. Para revocar cualquier copia antigua fuera de The Machine, desinstala **The Machine** en Intercom y vuelve a conectar tu cuenta para recuperar la opción de responder.

Cuando alguien se vaya o dejes de compartir, su Machine eliminará la copia compartida. Para revocar un inicio de sesión de solo lectura en Intercom, ve a **Ajustes**, **Apps**, **Aplicaciones instaladas** y desinstala **The Machine (Read Only)**. Podrás seguir respondiendo desde tu propia cuenta. Si aún la compartes, inicia sesión de nuevo para que tus compañeros puedan seguir leyendo.

Si compartiste un token que pegaste en la CLI, cuando alguien se vaya, sustitúyelo por un token de una aplicación específica de solo lectura. Revoca el token antiguo en Intercom.

## Quitarla

- En el panel: **Conexiones**, abre Intercom, **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya había importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Intercom en la página de configuración.

## Desinstalarla en Intercom

En Intercom, abre Ajustes, Apps, Aplicaciones instaladas y elimina The Machine.
