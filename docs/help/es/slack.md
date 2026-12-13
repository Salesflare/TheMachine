---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 4d32dda44775365b
---
## Qué lee

Las conversaciones en las que participas: canales, canales privados, mensajes directos y mensajes de grupo. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad más o menos una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante se cargará aproximadamente un año de mensajes anteriores como [historial](history.md), poco a poco.

Las personas aparecen con su nombre y las apps, con el suyo, nunca con un ID de Slack. Si la cuenta de Slack de alguien ya no existe, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo de grupo y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y elige **Responder en el hilo**, o toca el mensaje desde el móvil. El mensaje al que respondes aparece resaltado con un borde. Si respondes a un mensaje que ya está en un hilo, tu respuesta también irá en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Enter añade una línea nueva. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá un aviso antes de enviar. Si tu conexión no puede publicar o ya no participas en la conversación, solo podrás leerla.

Una tarea también puede redactar un mensaje directo para una persona. Si respondes al mensaje de Slack del que procede una tarea, la respuesta irá en el hilo de ese mensaje. El borrador indica **En el hilo** y espera a que lo apruebes.

Las reacciones de Slack aparecen en el mensaje. Si has iniciado sesión con Slack, puedes añadir o retirar tus propias reacciones desde el panel. Solo se envían cuando las seleccionas. Si iniciaste sesión antes de que se añadieran las reacciones, no verás el botón para reaccionar. La tarjeta de Slack indica **Volver a conectar para añadir reacciones**. Vuelve a conectar cuando quieras añadirlas. Si lees Slack con una clave de API de Maton, no puedes enviar reacciones.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni tus datos de inicio de sesión de Slack. Tampoco se entrena ningún modelo de IA con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, por eso puedes revisar cada mensaje antes de enviarlo.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. El servicio solo envía esa información a tu Machine y no guarda nada.

## Conectarlo

1. Ve a **Conexiones**, **Chat**, **Slack** y luego a **Iniciar sesión con Slack**. Después, autoriza el acceso en Slack. Si usas tu propio ordenador, emparéjalo primero con tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos: a continuación se lee una conversación que tenga un mensaje nuevo, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes anteriores se cargan a lo largo de unas horas.

O usa una clave de API de Maton: inicia sesión en maton.ai, conecta Slack y copia la clave de API de Maton desde Inicio. Después, abre **O usa una clave de API de Maton** en Slack y pégala, o ejecuta `assistant connect slack` en tu propio ordenador. Si conectas Slack a través de Maton, seguirá funcionando igual.

## Quitarla

- En el panel: ve a **Conexiones**, abre Slack y selecciona **Detalles** y luego **Desconectar**. Lo que ya se haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarla en Slack

Si has iniciado sesión con Slack, abre la página Manage apps de tu espacio de trabajo en Slack y quita The Machine. Dejará de leer al momento y te pedirá que vuelvas a iniciar sesión. Lo que ya se haya importado se conserva. Si usas Maton, quita la conexión de Slack en Maton y elimina la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las apps del espacio de trabajo desde Manage apps.
