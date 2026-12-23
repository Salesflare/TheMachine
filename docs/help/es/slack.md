---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes en tu nombre desde la bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 2692138da5604a7c
---
## Qué lee

Las conversaciones en las que participas: canales, canales privados, mensajes directos y mensajes grupales. Al conectarlo, lee los últimos 7 días y, a partir de entonces, todos los mensajes nuevos. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales poco activos aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante, recibe poco a poco cerca de un año de mensajes antiguos como [historial](history.md).

Los mensajes reenviados llegan con el nombre de quien los escribió, las publicaciones de una app, con su contenido, y los archivos compartidos, con su nombre. No lee el contenido de los archivos.

Las personas aparecen con su nombre y las apps, con el suyo, nunca con un ID de Slack. Si la cuenta de Slack de alguien ya no existe, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo grupal y escribe en el cuadro de abajo. Para responder a un mensaje concreto, pasa el cursor por encima y selecciona **Responder en el hilo**, o toca el mensaje en el móvil. El mensaje al que respondes queda resaltado. Si respondes a un mensaje que ya está en un hilo, tu respuesta se añade a ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. La tecla Enter añade una línea nueva. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá un aviso antes de enviar. Si la conexión no puede publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea también puede crear un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que surgió una tarea, la respuesta se envía en el hilo de ese mensaje. El borrador indica **En el hilo** y espera a que des tu visto bueno.

Las reacciones de Slack aparecen en el mensaje. Con **Inicia sesión con Slack**, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las pulsas. Si iniciaste sesión antes de que se añadieran las reacciones, no aparecerá el botón para reaccionar. La tarjeta de Slack lo indica con **Vuelve a conectar para añadir reacciones**. Vuelve a conectar cuando quieras añadirlas. Slack conectado mediante una clave de API de Maton no puede enviar reacciones.

## The Machine en Slack

Si tu equipo tiene acceso, menciona a The Machine o escríbele en Slack y tu propia Machine te responderá. En **Conexiones**, **Chat**, **The Machine en Slack** puedes ver los espacios de trabajo en los que está. El propietario o un administrador de un Fleet de trabajo puede pulsar **Añadir a Slack** desde ahí. Se abrirá la página de tu cuenta en el navegador y, después, podrás dar permiso en Slack. Está disponible para algunos equipos mientras se prueba.

Pregúntale lo mismo que le preguntarías a Claude o ChatGPT con The Machine conectada: qué tareas tienes pendientes, qué hay para hoy, qué ha escrito alguien, o pídele que posponga, cambie el nombre o complete una tarea. Usa las mismas herramientas que esos asistentes, en tu Machine. El trabajo que escribe o envía algo se convierte en una tarea, y no se envía nada sin tu visto bueno. Si dices hola, das las gracias o escribes **help**, te responde al momento.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo borres o elimines la Machine. El servicio de alojamiento no guarda copias de tus mensajes ni datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que no se envía nada sin tu visto bueno.

Cuando llega un mensaje, Slack avisa al servicio de alojamiento de qué conversación tiene novedades. Este solo envía esa información a tu Machine y no guarda nada.

## Conectarlo

1. Ve a **Conexiones**, **Chat**, **Slack** y selecciona **Inicia sesión con Slack**. Después, da permiso en Slack. Si usas tu propio ordenador, vincúlala primero a tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos: después se lee la conversación que tenga un mensaje nuevo, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes antiguos se cargan a lo largo de unas horas.

Las conexiones existentes de Maton siguen funcionando. Ábrela desde **Conexiones** y luego **Chat**, y pulsa **Inicia sesión con Slack**. Inicia sesión con el mismo usuario de Slack y en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Quitarla

- En el panel: ve a **Conexiones**, abre Slack y selecciona **Detalles** y luego **Desconectar**. Se conserva lo que ya se haya importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

## Desinstalarla de Slack

Si iniciaste sesión con Slack, abre la página de gestión de apps del espacio de trabajo en Slack y quita The Machine. Dejará de leer al instante y te pedirá que vuelvas a iniciar sesión. Se conserva lo que ya se haya importado. Si usas Maton, elimina la conexión de Slack en Maton y borra la clave de API de Maton que proporcionaste. Un administrador de Slack también puede quitar cualquiera de las dos apps del espacio de trabajo desde la sección de gestión de apps.
