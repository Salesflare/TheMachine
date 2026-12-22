---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes como tú desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 3643ad23d6cc9ee7
---
## Qué lee

Las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes de grupo. Al conectar, lee los últimos 7 días y, a partir de ahí, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee enseguida.

Más adelante, llega aproximadamente un año de mensajes anteriores como [historial](history.md), poco a poco.

Los mensajes reenviados incluyen el nombre de quien los escribió; las publicaciones de una app, su contenido; y los archivos compartidos, su nombre. No lee el contenido de los archivos.

Las personas aparecen con su nombre y las apps, con el suyo. Nunca se muestra un ID de Slack. Si alguien ya no tiene una cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline), abre un canal de Slack o un mensaje directo de grupo y escribe en el cuadro de abajo. Para responder a un mensaje concreto, pasa el cursor por encima y selecciona **Responder en el hilo**, o toca el mensaje en el móvil. El mensaje al que respondes aparece resaltado. Si respondes a un mensaje que ya está en un hilo, tu respuesta seguirá en ese hilo. Selecciona **×** para volver al canal.

No se envía nada hasta que pulses **Enviar**. Pulsa Intro para añadir una línea. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, verás un aviso antes de enviar. Si la conexión no tiene permiso para publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea también puede preparar un borrador de mensaje directo para una persona. Si respondes al mensaje de Slack del que surgió una tarea, la respuesta se envía en el hilo de ese mensaje. El borrador indica **En el hilo** y espera tu aprobación.

Las reacciones de Slack aparecen en el mensaje. Si has iniciado sesión con Slack, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las seleccionas. Si conectaste Slack antes de que se añadieran las reacciones, no verás el botón para reaccionar. En la tarjeta de Slack aparecerá **Vuelve a conectar para añadir reacciones**. Vuelve a conectar cuando quieras usarlas. Si Slack está conectado mediante una clave de API de Maton, no se pueden enviar reacciones.

## The Machine en Slack

Si está disponible para tu equipo, menciona a The Machine o escríbele en Slack y tu propia Machine te responderá. En **Conexiones**, **Chat**, **The Machine en Slack** puedes ver en qué espacios de trabajo está. La persona propietaria o un administrador de un Fleet de trabajo puede seleccionar **Añadir a Slack**. Se abrirá la página de tu cuenta en el navegador y, después, podrás autorizarlo en Slack. Está disponible para algunos equipos mientras se prueba.

Pregúntale lo mismo que le preguntarías a Claude o ChatGPT con The Machine conectada: qué tareas tienes pendientes, qué hay para hoy, qué escribió alguien o cómo posponer, cambiar el nombre o completar una tarea. Usa las mismas herramientas que ellos, en tu Machine. Si una acción crea o envía algo, se convierte en una tarea. No se envía nada sin tu visto bueno. Si dices hola, das las gracias o escribes **help**, te responde al momento.

## Qué conserva

Lo que lee se queda en tu Machine hasta que lo elimines o elimines la Machine. El servicio de alojamiento no conserva copias de tus mensajes ni tus datos de inicio de sesión de Slack. Ningún modelo de IA se entrena con tus datos de Slack. The Machine usa IA, que puede cometer errores, así que no se envía nada sin tu aprobación.

Cuando llega un mensaje, Slack indica al servicio de alojamiento qué conversación tiene novedades. El servicio solo transmite ese aviso a tu Machine y no almacena nada.

## Conectarla

1. Ve a **Conexiones**, **Chat**, **Slack** y selecciona **Inicia sesión con Slack**. Después, autorízalo en Slack. Si usas tu propio ordenador, primero vincúlalo a tu cuenta en themachine.computer.
2. Primero llegan los mensajes nuevos y los mensajes directos: después se lee la conversación con un mensaje nuevo, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes anteriores se cargan a lo largo de unas horas.

Si ya tienes una conexión de Maton, seguirá funcionando. Ábrela en **Conexiones** y luego en **Chat**, y selecciona **Inicia sesión con Slack**. Inicia sesión con el mismo usuario de Slack y en el mismo espacio de trabajo para conservar el historial y los ajustes.

## Eliminarla

- En el panel: ve a **Conexiones**, abre Slack, selecciona **Detalles** y luego **Desconectar**. Se conservará lo que ya se haya importado.
- Si usas una Machine alojada, también puedes seleccionar **Quitar** junto a Slack en la página de configuración.

## Desinstalarla en Slack

Si has iniciado sesión con Slack, abre la página de administración de apps de tu espacio de trabajo en Slack y elimina The Machine. Dejará de leer de inmediato y te pedirá que vuelvas a iniciar sesión. Se conservará lo que ya se haya importado. Si usas Maton, elimina la conexión de Slack en Maton y borra la clave de API de Maton que proporcionaste. Un administrador de Slack también puede eliminar cualquiera de las dos apps del espacio de trabajo desde la sección de administración de apps.
