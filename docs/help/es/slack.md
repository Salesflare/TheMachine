---
title: Slack
area: connections
summary: Los canales y mensajes directos en los que participas. Solo envía mensajes directos cuando los apruebas.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## Qué lee

Las conversaciones en las que participas: canales, canales privados, mensajes directos y mensajes de grupo. Lee los últimos 7 días cuando la conectas y, después, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes de un canal, The Machine lo lee enseguida.

Más adelante, importa poco a poco el historial de aproximadamente un año de mensajes anteriores como [historial](history.md).

Las personas aparecen con su nombre y las apps con el suyo, nunca con un ID de Slack. Si alguien ya no tiene una cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Un mensaje directo a una persona, en tu nombre, y solo después de que lo apruebes en la tarea. Si una tarea viene de un mensaje de Slack, la respuesta se añade al hilo de ese mensaje, ya sea en un mensaje directo o en un canal. El borrador indica **En el hilo**. Nunca inicia una publicación nueva en un canal.

## Qué guarda

Lo que lee se queda en tu Machine hasta que lo eliminas o eliminas la Machine. El servicio de alojamiento no guarda ninguna copia de tus mensajes ni tus datos de inicio de sesión de Slack, y ningún modelo de IA se entrena con tus mensajes de Slack. The Machine usa IA, que puede equivocarse, así que puedes revisar cada mensaje antes de que se envíe.

Cuando llega un mensaje, Slack le indica al servicio de alojamiento en qué conversación hay novedades. El servicio solo transmite esa información a tu Machine y no guarda nada.

## Conectarla

1. Ve a **Conexiones**, **Chat**, **Slack** y, después, **Iniciar sesión con Slack**. A continuación, autoriza la conexión en Slack. Si usas tu propio ordenador, primero vincula la cuenta con la de themachine.computer.
2. Primero llegan los mensajes nuevos, incluidos los mensajes directos. Las conversaciones con mensajes nuevos se leen a continuación, normalmente en unos minutos. Slack permite que las apps lean aproximadamente una conversación por minuto, así que los mensajes anteriores se cargan a lo largo de unas horas.

También puedes usar una clave de API de Maton: inicia sesión en maton.ai, conecta Slack allí y copia tu clave de API de Maton desde Inicio. Después, abre **O usa una clave de API de Maton** debajo de Slack y pégala, o ejecuta `assistant connect slack` en tu propio ordenador. Una conexión de Slack hecha a través de Maton seguirá funcionando como hasta ahora.

## Quitarla

- En el panel: ve a **Conexiones**, abre Slack y selecciona **Detalles** y, después, **Desconectar**. Lo que ya haya importado se queda.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Slack en la página de configuración.

## Desinstalarla en Slack

Si has iniciado sesión con Slack, abre la página de administración de aplicaciones de tu espacio de trabajo en Slack y elimina The Machine. Dejará de leer al instante y te pedirá que vuelvas a iniciar sesión. Lo que ya haya importado se queda. Si la has conectado a través de Maton, elimina la conexión de Slack en Maton y borra la clave de API de Maton que proporcionaste. Un administrador de Slack también puede eliminar cualquiera de las dos apps del espacio de trabajo desde la sección de administración de aplicaciones.
