---
title: Slack
area: connections
summary: Lee las conversaciones de Slack en las que participas y envía mensajes desde tu cuenta, desde la Bandeja de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 4d64ab169f79744d
---
## Qué lee

Lee las conversaciones de las que formas parte: canales, canales privados, mensajes directos y mensajes grupales. Al conectarlo, lee los últimos 7 días y, a partir de ahí, todo lo nuevo. Nunca se une a un canal ni abre una conversación por su cuenta. Lee los canales con poca actividad aproximadamente una vez al día. Si una tarea necesita los mensajes más recientes, The Machine los lee de inmediato.

Más adelante, llegan poco a poco los mensajes de aproximadamente un año de antigüedad, como parte del [historial](history.md).

Slack no indica cuándo recibe una respuesta nueva un mensaje antiguo. The Machine sigue los hilos que conoce durante 30 días y busca la primera respuesta a los mensajes de la última semana. Las respuestas posteriores solo aparecen si también se enviaron al canal.

Los mensajes reenviados incluyen quién los escribió; las publicaciones de una app, su contenido; y los archivos compartidos, su nombre. No se lee el contenido de los archivos.

Las personas aparecen con su nombre y las apps con el suyo, nunca con un ID de Slack. Si alguien ya no tiene una cuenta de Slack, aparece como antiguo usuario de Slack.

## Qué puede enviar

Desde la [Bandeja de entrada](people.md#reply-from-the-timeline) o una tarea, abre una conversación de Slack y escribe en el cuadro de la parte inferior. El cuadro indica si escribes en un hilo (**Responder en el hilo**) o para todas las personas de la conversación (**Mensaje** y el nombre de la persona o del canal).

Las respuestas de un hilo aparecen debajo del mensaje al que responden, conectadas por una línea. En un canal puedes ver cuántas hay, por ejemplo, **3 respuestas**; selecciónalo para leerlas. Los mensajes antiguos que reciben una respuesta nueva aparecen donde llegó esa respuesta. Si también se envía una respuesta al canal, solo aparece una vez, junto con el hilo al que responde.

Si abres una respuesta de un hilo, tu respuesta se añade a ese hilo. Desde una tarea, una respuesta en un canal o un mensaje directo grupal siempre empieza en el hilo del mensaje correspondiente. Selecciona **×** para escribir en la conversación en su lugar.

Para responder a otro mensaje en su hilo, pasa el cursor por encima y elige **Responder en el hilo**. En el móvil, toca el mensaje. El mensaje al que respondes queda resaltado y se incluye lo que ya habías escrito.

No se envía nada hasta que pulses **Enviar**. En un canal o mensaje directo grupal, Enter añade una línea nueva. Si escribes `@name`, no se notificará a nadie. Si escribes `@channel`, `@here` o `@everyone`, aparecerá un aviso antes de enviar. Si tu conexión no permite publicar o ya no formas parte de la conversación, solo podrás leerla.

Una tarea puede seguir preparando un borrador de mensaje directo para una persona. Las respuestas al mensaje de Slack del que surgió una tarea van en el hilo de ese mensaje. El borrador indica **En el hilo** y espera tu visto bueno.

Las reacciones de Slack aparecen en el mensaje como los emojis que son. Si inicias sesión con Slack, puedes añadir o quitar tus propias reacciones desde el panel. Solo se envían cuando las seleccionas. Si iniciaste sesión antes de que se añadieran las reacciones, no verás el botón para reaccionar. En la tarjeta de Slack aparecerá **Vuelve a conectar para añadir reacciones**. Vuelve a conectar cuando quieras usarlas. Si Slack se conectó mediante una clave de API de Maton, no se pueden enviar reacciones.

Los emojis personalizados de tu espacio de trabajo, como `:party-blob:`, aparecen como imágenes en Chat, la Bandeja de entrada y los mensajes que abras, también en las reacciones. Al conectar Slack, también se añaden. En las búsquedas y el texto copiado siempre aparece su nombre.

Si ya habías conectado Slack, al abrir por primera vez un mensaje con uno de esos emojis, aparecerá **¿Mostrar los emojis personalizados de tu espacio de trabajo?** Pulsa **Permitir** y permite el acceso en Slack. Volverás al mensaje y verás las imágenes. Solo te lo pregunta una vez. Si pulsas **No**, en Slack, dentro de **Conexiones**, seguirá apareciendo **Permitir emojis**. Si no lo permites, verás los nombres y todo lo demás seguirá funcionando igual.

## The Machine en Slack

Si está disponible para tu equipo, menciona a The Machine o escríbele en Slack y tu propia Machine te responderá. En **Conexiones**, **Chat**, **The Machine en Slack** puedes ver los espacios de trabajo en los que está. El propietario o una persona administradora de un Fleet de trabajo puede pulsar **Añadir a Slack** y luego **Permitir** en la página de Slack. Está disponible para algunos equipos mientras la probamos.

Si en la fila pone que todavía no puede leer archivos, pulsa **Permitir archivos**. Si pone que todavía no puede ver las reacciones, pulsa **Permitir reacciones**. Todo lo demás funciona sin esos permisos.

Pregúntale lo mismo que le preguntarías a Claude o ChatGPT con The Machine conectada: qué tareas tienes pendientes, qué hay para hoy, qué escribió alguien, o si puede posponer, cambiar el nombre o completar una tarea. Usa las mismas herramientas que ellos, en tu Machine. Si una acción escribe o envía algo, se convierte en una tarea. No se envía nada sin tu visto bueno. Si le dices hola, le das las gracias o escribes **help**, te responde al momento.

En los mensajes directos con ella, puede reaccionar a lo que escribes en vez de responderte, por ejemplo, con un corazón cuando le das las gracias. Esta función está disponible para algunos equipos mientras la probamos. Si tu equipo lo permite, también ve las reacciones que pones a sus mensajes, así que un 👍 puede servirte para responder. Ignora cualquier otra reacción. Consulta [Reacciona con un emoji](main-chat.md#react-with-an-emoji).

Ejemplos y respuestas en un canal: [Pregúntale a The Machine en Slack y Telegram](ask-in-chat.md).

## Qué guarda

Lo que lee se queda en tu Machine hasta que lo borres o elimines la Machine. Si se elimina en Slack un mensaje de la última semana, también se elimina aquí, normalmente en menos de un día. El servicio de alojamiento no guarda copias de tus mensajes ni tus datos de inicio de sesión de Slack, y tus mensajes de Slack no se usan para entrenar ningún modelo de IA. The Machine usa IA, que puede equivocarse, así que no se envía nada sin tu visto bueno.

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
