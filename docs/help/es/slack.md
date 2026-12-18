---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: f0a2d92c75e5b916
---
## Qué lee

Las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes de grupo. Lee los últimos 7 días cuando conectas Slack y, a partir de entonces, todos los mensajes nuevos. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante, llegan los mensajes antiguos de aproximadamente un año, poco a poco, como parte del [historial](history.md).

Las personas aparecen con su nombre y las apps, con el suyo. Nunca aparecen con un ID de Slack. Si alguien ya no tiene cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo de grupo y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y elige **Responder en el hilo**, o toca el mensaje desde el móvil. El mensaje al que respondes aparece resaltado. Si respondes a un mensaje que ya está en un hilo, tu respuesta también aparece en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Pulsa Intro para añadir una línea. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá una advertencia antes de enviar. Si tu conexión no permite publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea también puede preparar un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que surgió una tarea, la respuesta irá en el hilo de ese mensaje. El borrador indica **En el hilo** y espera a que lo apruebes.

Las reacciones de Slack aparecen en el mensaje. Si has iniciado sesión con Slack, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando pulsas el botón. Si iniciaste sesión antes de que se añadieran las reacciones, no tendrás un botón para reaccionar. En la tarjeta de Slack aparecerá **Volver a conectar para añadir reacciones**. Vuelve a conectar Slack cuando quieras añadirlas. Si has conectado Slack con una clave de API de Maton, no puedes enviar reacciones.

## The Machine en Slack

Si está disponible para tu equipo, menciona a The Machine o escríbele en Slack y tu Machine te responderá. En **Conexiones**, **Chat**, **The Machine en Slack** puedes ver los espacios de trabajo en los que está. El propietario o un administrador de un Fleet de trabajo puede pulsar **Añadir a Slack**. Se abrirá la página de tu cuenta en el navegador y, después, podrás autorizarlo en Slack. Está disponible para algunos equipos mientras se prueba.

Pregúntale lo mismo que le preguntarías a Claude o ChatGPT con The Machine conectada: qué tareas tienes pendientes, qué tienes para hoy, qué ha escrito alguien, o pídele que posponga, cambie el nombre o termine una tarea. Usa las mismas herramientas que Claude o ChatGPT, en tu Machine. Si una acción escribe o envía algo, se convierte en una tarea y no se envía nada sin tu visto bueno. Si dices hola, das las gracias o escribes **help**, te responde enseguida.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni tus datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede cometer errores, así que no se envía nada sin tu aprobación.

Cuando llega un mensaje, Slack le indica al servicio de alojamiento en qué conversación hay novedades. El servicio solo transmite esa información a tu Machine y no guarda nada.

## Conectarlo

1. Ve a **Conexiones**, **Chat**, **Slack** y pulsa **Inicia sesión con Slack**. Después, autorízalo en Slack. Si usas tu propio ordenador, primero vincula Slack con tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos. Las conversaciones con mensajes nuevos se leen a continuación, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes antiguos pueden tardar unas horas en aparecer.

Si ya tienes una conexión de Maton, seguirá funcionando. Ábrela en **Conexiones**, **Chat** y pulsa **Inicia sesión con Slack**. Inicia sesión con el mismo usuario de Slack y en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Desconectarlo

- En el panel: ve a **Conexiones**, abre Slack, pulsa **Detalles** y después **Desconectar**. Lo que ya se haya importado se conservará.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarlo de Slack

Si has iniciado sesión con Slack, abre la página de administración de apps del espacio de trabajo en Slack y quita The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Lo que ya se haya importado se conservará. Si usas Maton, quita la conexión de Slack en Maton y elimina la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las dos apps del espacio de trabajo desde la sección de administración de apps.
