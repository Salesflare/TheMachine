---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c17781ad2df3d670
---
## Qué lee

Las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes de grupo. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todos los mensajes nuevos. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee de inmediato.

Más adelante, se importan poco a poco los mensajes de hasta hace un año, como [historial](history.md).

Las personas aparecen con su nombre y las aplicaciones, con el suyo, nunca con un ID de Slack. Si alguien ya no tiene cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo de grupo y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y elige **Responder en el hilo** o, desde el móvil, toca el mensaje. El mensaje al que respondes queda resaltado. Si respondes a un mensaje que ya está en un hilo, tu respuesta se añade a ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Enter añade una línea nueva. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, verás un aviso antes de enviar. Si tu conexión no permite publicar o ya no eres miembro, la conversación será de solo lectura.

Una tarea puede seguir preparando un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que surgió una tarea, la respuesta se añade al hilo de ese mensaje. El borrador indica **En el hilo** y espera tu aprobación.

Las reacciones de Slack aparecen en el mensaje. Con Inicia sesión con Slack, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las seleccionas. Si iniciaste sesión antes de que se añadieran las reacciones, no verás el botón para reaccionar. La tarjeta de Slack mostrará **Volver a conectar para añadir reacciones**. Vuelve a conectar cuando quieras usarlas. La conexión de Slack mediante una clave de API de Maton no permite enviar reacciones.

## The Machine en Slack

Si tu equipo tiene acceso, menciona a The Machine o escríbele en Slack para que tu propia Machine te responda. En **Conexiones**, **Chat**, **The Machine en Slack** puedes ver los espacios de trabajo en los que está. La persona propietaria o un administrador de un Fleet de trabajo puede pulsar **Añadir a Slack** ahí. Se abrirá la página de tu cuenta en el navegador y, después, podrás permitirlo en Slack. Por ahora, solo está disponible para algunos equipos mientras se prueba.

## Qué guarda

Lo que lee permanece en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que no se envía nada sin tu aprobación.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. El servicio solo envía ese aviso a tu Machine y no guarda nada.

## Conectarlo

1. Ve a **Conexiones**, **Chat**, **Slack** y, después, a **Inicia sesión con Slack**. Autoriza el acceso en Slack. Si usas tu propio ordenador, primero vincúlalo a tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos. Después se lee la conversación que tenga un mensaje nuevo, normalmente en unos minutos. Slack permite que las aplicaciones lean aproximadamente una conversación por minuto, así que los mensajes más antiguos se importan a lo largo de unas horas.

Las conexiones existentes de Maton seguirán funcionando. Ábrelas en **Conexiones** y, después, en **Chat**, y pulsa **Inicia sesión con Slack**. Inicia sesión como el mismo usuario de Slack en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Quitar la conexión

- En el panel: ve a **Conexiones**, abre Slack, selecciona **Detalles** y, después, **Desconectar**. Se conservará lo que ya se haya importado.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarlo en Slack

Si has iniciado sesión con Slack, abre la página Administrar aplicaciones de tu espacio de trabajo en Slack y quita The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Se conservará lo que ya se haya importado. Si usas Maton, quita la conexión de Slack en Maton y elimina la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las dos aplicaciones del espacio de trabajo desde Administrar aplicaciones.
