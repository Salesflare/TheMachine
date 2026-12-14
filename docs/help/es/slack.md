---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes en tu nombre desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 5bf3b07b04dc9495
---
## Qué lee

Las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes grupales. Al conectarlo, lee los últimos 7 días y, después, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Consulta un canal inactivo aproximadamente una vez al día; si una tarea necesita los mensajes más recientes, The Machine lo consulta de inmediato.

Más adelante, llegan poco a poco los mensajes de aproximadamente un año, como [historial](history.md).

Las personas aparecen con su nombre y las apps con el suyo, nunca con un ID de Slack. Si alguien ya no tiene cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo grupal y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y selecciona **Responder en el hilo**, o tócalo en el móvil. El mensaje al que respondes aparece enmarcado. Si respondes a un mensaje que ya está en un hilo, tu respuesta también se envía en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Con Intro, añades una línea. Si escribes `@name`, no se avisará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá un aviso antes de enviar el mensaje. Si tu conexión no puede publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea también puede redactar un mensaje directo para una persona. Si respondes al mensaje de Slack del que surgió una tarea, la respuesta se envía en el hilo de ese mensaje. El borrador indica **En el hilo** y espera tu aprobación.

Las reacciones de Slack aparecen en el mensaje. Con Inicia sesión con Slack, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las pulsas. Si iniciaste sesión antes de que se añadieran las reacciones, no aparece el botón para reaccionar. En la tarjeta de Slack aparece **Vuelve a conectar para añadir reacciones**. Vuelve a conectarte cuando quieras usarlas. Una conexión de Slack mediante una clave de API de Maton no puede enviar reacciones.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni los datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que ves cada mensaje antes de que se envíe.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. El servicio solo reenvía esa información a tu Machine y no guarda nada.

## Conectarlo

1. Selecciona **Conexiones**, **Chat**, **Slack** y, después, **Inicia sesión con Slack**. Autoriza la conexión en Slack. Si usas tu propio ordenador, vincúlala primero a tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos: después se consulta una conversación con un mensaje nuevo, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes más antiguos van llegando a lo largo de unas horas.

Una conexión existente de Maton seguirá funcionando. Ábrela en **Conexiones** y, después, en **Chat**, y pulsa **Inicia sesión con Slack**. Inicia sesión con el mismo usuario de Slack en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Quitarla

- En el panel: selecciona **Conexiones**, abre Slack y selecciona **Detalles** y, después, **Desconectar**. Lo que ya se haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarla en Slack

Si has iniciado sesión con Slack, abre la página de gestión de apps del espacio de trabajo en Slack y elimina The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Lo que ya se haya importado se conserva. Si usas Maton, elimina la conexión de Slack en Maton y borra la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las dos apps del espacio de trabajo desde la sección de gestión de apps.
