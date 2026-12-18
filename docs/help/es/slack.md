---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 0518bc059832e45b
---
## Qué lee

Las conversaciones en las que participas: canales, canales privados, mensajes directos y mensajes de grupo. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante llegan los mensajes antiguos, de aproximadamente un año, en [el historial](history.md), poco a poco.

Las personas aparecen con su nombre y las aplicaciones, con el suyo, nunca con un ID de Slack. Si la cuenta de Slack de alguien ya no existe, aparece como antiguo usuario de Slack.

## Qué puede enviar

En la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo grupal y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y selecciona **Responder en el hilo** o, si estás en un móvil, toca el mensaje. El mensaje al que respondes queda resaltado. Si respondes a un mensaje que ya está en un hilo, tu respuesta también aparecerá en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. La tecla Intro añade una línea nueva. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, verás un aviso antes de enviar. Si tu conexión no puede publicar o ya no eres miembro, la conversación es de solo lectura.

Una tarea aún puede preparar un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que surgió una tarea, la respuesta irá en el hilo de ese mensaje. El borrador indica **En el hilo** y espera tu visto bueno.

Las reacciones de Slack aparecen en el mensaje. Con Inicia sesión con Slack, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las seleccionas. Las conexiones iniciadas antes de que se añadieran las reacciones no tienen botón para reaccionar. En su tarjeta de Slack aparece **Reconectar para añadir reacciones**. Vuelve a conectarte cuando quieras usarlas. La conexión de Slack mediante una clave de API de Maton no puede enviar reacciones.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo borres o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni tus datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que no se envía nada sin tu visto bueno.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. El servicio solo transmite esa información a tu Machine y no guarda nada.

## Conectarlo

1. Selecciona **Conexiones**, **Chat**, **Slack** y, después, **Inicia sesión con Slack**. Autoriza el acceso en Slack. Si usas tu propio ordenador, primero vincula tu Machine a tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos: después se lee una conversación cuando recibe un mensaje, normalmente en unos minutos. Slack permite que las aplicaciones lean aproximadamente una conversación por minuto, así que los mensajes antiguos pueden tardar unas horas en aparecer.

Una conexión existente de Maton seguirá funcionando. Ábrela en **Conexiones** y luego en **Chat**, y pulsa **Inicia sesión con Slack**. Inicia sesión con el mismo usuario de Slack en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Eliminar la conexión

- En el panel: selecciona **Conexiones**, abre Slack y elige **Detalles** y luego **Desconectar**. Se conserva lo que ya se había importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

## Desinstalarla en Slack

Si has iniciado sesión con Slack, abre la página de administración de aplicaciones del espacio de trabajo en Slack y elimina The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Se conserva lo que ya se había importado. Si usas Maton, elimina la conexión de Slack en Maton y borra la clave de API de Maton que proporcionaste. Un administrador de Slack también puede eliminar cualquiera de las dos aplicaciones del espacio de trabajo desde la sección de administración de aplicaciones.
