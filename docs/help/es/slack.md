---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: d84a4dd3068f6f84
---
## Qué lee

Las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes grupales, de los últimos 7 días cuando conectas Slack y, después, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad más o menos una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante, se carga poco a poco el historial de aproximadamente un año de mensajes anteriores: [historial](history.md).

Las personas aparecen con su nombre y las aplicaciones, con el suyo. Nunca se muestra un ID de Slack. Si alguien ya no tiene una cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo grupal y escribe en el cuadro de la parte inferior. Para responder a un mensaje concreto, pasa el cursor por encima y selecciona **Responder en el hilo**, o toca el mensaje desde el móvil. El mensaje al que respondes aparece resaltado con un contorno. Si respondes a un mensaje que ya está en un hilo, tu respuesta también se publica en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Pulsa Intro para añadir una línea. Escribir `@name` no notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá un aviso antes de enviar el mensaje. Si tu conexión no puede publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea también puede preparar un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que salió una tarea, la respuesta se publica en el hilo de ese mensaje. El borrador muestra **En el hilo** y espera tu visto bueno.

Las reacciones de Slack aparecen en el mensaje. Solo puedes enviar o quitar reacciones si ya has iniciado sesión con una cuenta de Slack que tenga permiso para añadirlas. La conexión estándar no solicita ese permiso.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni los datos de inicio de sesión de Slack. Ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que puedes revisar cada mensaje antes de enviarlo.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. El servicio solo transmite esa información a tu Machine y no guarda nada.

## Conectar Slack

1. Ve a **Conexiones**, **Chat**, **Slack** y, después, selecciona **Iniciar sesión con Slack** y autoriza la conexión en Slack. Si usas tu propio ordenador, primero vincúlala a tu cuenta en themachine.computer.
2. Primero se cargan los mensajes nuevos y los mensajes directos: las conversaciones con mensajes nuevos se leen a continuación, normalmente en unos minutos. Slack permite que las aplicaciones lean aproximadamente una conversación por minuto, así que los mensajes anteriores se cargan a lo largo de varias horas.

También puedes usar una clave de API de Maton: inicia sesión en maton.ai, conecta Slack allí y copia tu clave de API de Maton desde Inicio. Luego, abre **O usa una clave de API de Maton** en Slack y pégala, o ejecuta `assistant connect slack` en tu propio ordenador. Si conectas Slack a través de Maton, seguirá funcionando como hasta ahora.

## Quitar Slack

- En el panel: abre **Conexiones**, selecciona Slack y ve a **Detalles**. Luego, selecciona **Desconectar**. Lo que ya se haya importado se queda.
- Si tienes una Machine alojada, también puedes seleccionar **Quitar** junto a Slack en la página de configuración.

## Desinstalar Slack

Si iniciaste sesión con Slack, abre la página de administración de aplicaciones de tu espacio de trabajo en Slack y quita The Machine. Dejará de leer enseguida y te pedirá que vuelvas a iniciar sesión. Lo que ya se haya importado se queda. Si usas Maton, quita la conexión de Slack en Maton y elimina la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las dos aplicaciones del espacio de trabajo desde la sección de administración de aplicaciones.
