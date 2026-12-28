---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes desde tu cuenta, desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 8953d0e8d7467a75
---
## Qué lee

Lee las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes grupales. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee de inmediato.

Más adelante, llegan poco a poco los mensajes de aproximadamente un año de antigüedad, como parte del [historial](history.md).

Los mensajes reenviados incluyen quién los escribió; las publicaciones de una app, su contenido; y los archivos compartidos, su nombre. No se lee el contenido de los archivos.

Las personas aparecen con su nombre y las apps con el suyo, nunca con un ID de Slack. Si alguien ya no tiene una cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo grupal y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y elige **Responder en el hilo**, o tócalo desde el móvil. El mensaje al que respondes queda resaltado con un contorno. Si respondes a un mensaje que ya está en un hilo, la respuesta se queda en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Pulsa Intro para añadir una línea. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá un aviso antes de enviar. Si la conexión no permite publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea puede seguir preparando un borrador de mensaje directo para una persona. Las respuestas al mensaje de Slack del que surgió una tarea van en el hilo de ese mensaje. El borrador indica **En el hilo** y espera tu visto bueno.

Las reacciones de Slack aparecen en el mensaje. Si has iniciado sesión con la opción **Iniciar sesión con Slack**, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las pulsas. Si iniciaste sesión antes de que se añadieran las reacciones, no tendrás un botón para reaccionar. La tarjeta de Slack muestra **Vuelve a conectar para añadir reacciones**. Vuelve a conectar cuando quieras añadirlas. La conexión de Slack mediante una clave de API de Maton no permite enviar reacciones.

## The Machine en Slack

Cuando esté disponible para tu equipo, menciona a The Machine o escríbele en Slack para que tu Machine te responda. En **Conexiones**, **Chat**, **The Machine en Slack** puedes ver los espacios de trabajo en los que está. La persona propietaria o administradora de un Fleet de trabajo puede pulsar **Añadir a Slack**. Se abrirá la página de tu cuenta en el navegador y, después, podrás autorizar la conexión en Slack. Está disponible para algunos equipos mientras se prueba.

Pregúntale lo mismo que le preguntarías a Claude o ChatGPT con The Machine conectada: qué tareas tienes pendientes, qué hay para hoy, qué escribió alguien, o si puede posponer, cambiar el nombre o completar una tarea. Usa las mismas herramientas que ellos, en tu Machine. Si una acción escribe o envía algo, se convierte en una tarea. No se envía nada sin tu visto bueno. Si le dices hola, le das las gracias o escribes **help**, te responde al momento.

Ejemplos y respuestas en un canal: [Pregúntale a The Machine en Slack y Telegram](ask-in-chat.md).

## Qué guarda

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni los datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que no se envía nada sin tu aprobación.

Cuando llega un mensaje, Slack le indica al servicio de alojamiento en qué conversación hay novedades. El servicio solo transmite esa información a tu Machine y no guarda nada.

## Conectarlo

1. Ve a **Conexiones**, **Chat**, **Slack** y luego pulsa **Iniciar sesión con Slack**. Autoriza la conexión en Slack. Si usas tu propio ordenador, primero vincula tu Machine con tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos. Las conversaciones con mensajes nuevos se leen a continuación, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes antiguos van llegando a lo largo de unas horas.

Las conexiones existentes de Maton seguirán funcionando. Ábrela en **Conexiones** y luego ve a **Chat** y pulsa **Iniciar sesión con Slack**. Inicia sesión como el mismo usuario de Slack y en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Quitar la conexión

- Desde el panel: ve a **Conexiones**, abre Slack, pulsa **Detalles** y luego **Desconectar**. Se conserva lo que ya se había importado.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarla de Slack

Si has iniciado sesión con Slack, abre la página de administración de apps de tu espacio de trabajo en Slack y quita The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Se conserva lo que ya se había importado. Si usas Maton, quita la conexión de Slack en Maton y elimina la clave de API de Maton que proporcionaste. Una persona administradora de Slack también puede quitar cualquiera de las apps del espacio de trabajo desde la página de administración de apps.
