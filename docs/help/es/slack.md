---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## Qué lee

Las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes de grupo. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee un canal tranquilo aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante, llegan poco a poco los mensajes de aproximadamente un año de antigüedad, como parte del [historial](history.md).

Las personas aparecen con su nombre y las aplicaciones con el suyo, nunca con un ID de Slack. Si alguien ya no tiene cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo grupal y escribe en el cuadro de abajo. Para responder a un mensaje concreto, pasa el cursor por encima y elige **Responder en el hilo** o, desde el móvil, toca el mensaje. El mensaje al que respondes aparece delineado. Si respondes a un mensaje que ya está en un hilo, tu respuesta se queda en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Enter añade una línea nueva. Si escribes `@name`, no se avisará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá una advertencia antes de enviar. Si tu conexión no puede publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea puede seguir preparando un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que salió una tarea, la respuesta irá en el hilo de ese mensaje. El borrador muestra **En el hilo** y espera tu visto bueno.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tu Slack. The Machine usa IA, que puede equivocarse, así que puedes revisar todos los mensajes antes de que se envíen.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. Este solo reenvía esa información a tu Machine y no guarda nada.

## Conectarlo

1. Ve a **Conexiones**, **Chat**, **Slack** y, después, a **Iniciar sesión con Slack**. Autoriza el acceso en Slack. Si usas tu propio ordenador, primero vincúlalo con tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos: después se lee la conversación que tenga un mensaje nuevo, normalmente en unos minutos. Slack permite que las aplicaciones lean aproximadamente una conversación por minuto, así que los mensajes más antiguos llegan a lo largo de unas horas.

También puedes usar una clave de API de Maton: inicia sesión en maton.ai, conecta Slack allí y copia tu clave de API de Maton desde Inicio. Después, abre **O usa una clave de API de Maton** en Slack y pégala, o ejecuta `assistant connect slack` en tu propio ordenador. Una conexión de Slack a través de Maton sigue funcionando como hasta ahora.

## Quitar la conexión

- En el panel de control: ve a **Conexiones**, abre Slack y selecciona **Detalles** y, después, **Desconectar**. Lo que ya haya importado se queda.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarlo en Slack

Si has iniciado sesión con Slack, abre la página de administración de aplicaciones de tu espacio de trabajo en Slack y quita The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Lo que ya haya importado se queda. Si usas Maton, quita la conexión de Slack en Maton y elimina la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las dos aplicaciones del espacio de trabajo desde la sección de administración de aplicaciones.
