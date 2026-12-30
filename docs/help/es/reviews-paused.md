---
title: Sin tareas nuevas
area: troubleshooting
summary: Las revisiones están desactivadas, en espera o se han detenido al alcanzar el límite de uso de tu modelo. Cómo saber qué ocurre y qué hacer.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
translated: 738650342d89de5b
---
Las tareas aparecen gracias a las revisiones: tu Machine revisa lo que llega en unos 15 minutos como mucho.

## Te acabas de registrar

En una Machine alojada nueva, las revisiones se activan automáticamente cuando conectas tu IA y el correo. Tareas muestra una barra de progreso durante la primera revisión, sin indicar una cantidad hasta que empieza a leer. Cuando ya se conoce el tiempo, indica aproximadamente cuánto falta: «Las primeras tareas llegarán en unos 2 min». Si falta algún paso, **Te necesita** te lo indica, por ejemplo, con **Conectar correo**, y enlaza a ese paso.

Mientras lee, Tareas muestra cuánto ha avanzado («Ha leído 20 de 132 mensajes. Leyendo los siguientes 40…»), algunas de las personas y organizaciones que ha encontrado y tu primera tarea en cuanto aparece. El número cuenta los mensajes que ha terminado de leer. La barra sigue avanzando mientras lee los siguientes. Los nombres proceden de tu correo y solo tú puedes verlos.

Si la primera revisión no encuentra nada para ti, te indica qué ha leído y te sugiere los siguientes pasos, como conectar un servicio del que recibes correos a menudo o preguntar qué ha cambiado esta semana. Esta información permanece visible hasta una semana, o hasta que llegue tu primera tarea, e indica cuántos mensajes ha leído hasta entonces.

Si de la semana pasada salen menos de tres tareas, la primera revisión continúa con los correos del último mes, una sola vez. Lee hasta 40 de esos correos: preguntas que nunca respondiste, y facturas y reservas con fecha futura. Tareas te lo indica mientras revisa. Una tarea de esos correos indica cuánto tiempo hace que se escribió. Si [Historial](history.md) está desactivado para un buzón, se omite.

## Las revisiones están desactivadas

En la parte superior de Tareas aparece «Las revisiones están desactivadas, así que aún no llegan tareas». En una Machine alojada, pulsa **Activar las revisiones**. En tu propio ordenador, ejecuta `./install.sh --activate`.

## El límite de tu modelo

Para reservar margen para tus propios chats, las revisiones se pausan cuando alcanzan aproximadamente el 65 % del límite de 5 horas de tu plan de IA y el 90 % del límite semanal. Si tienes un modelo de respaldo en otro plan, las revisiones no esperan. Consulta [Modelo](model.md).

Mientras las revisiones están en espera, la parte superior del panel indica hasta cuándo, por ejemplo: «Las revisiones esperan hasta las 07:15 para ahorrar tu semana de ChatGPT». **Revisar ahora** inicia una revisión igualmente. En **Ajustes**, **Modelo** puedes consultar tus límites.

No se pierde nada: los mensajes recibidos se revisan en cuanto es posible. Tras una espera larga, primero se revisan los mensajes recientes de personas, y cada revisión también procesa parte de los más antiguos.

Hasta que se ponga al día, las tareas nuevas llegan sin borrador, para que tu plan se destine primero a tus mensajes. Los borradores llegan después y las tareas urgentes no esperan. Pulsa **Hazlo** para generar uno ahora.

## Por la noche

De 00:00 a 06:30, las revisiones se pausan y los mensajes nuevos quedan en espera. Se revisan todos juntos a las 06:30, antes del resumen de la mañana. **Revisiones** indica «En pausa por la noche, se pone al día a las 06:30». Usa la app, escribe en el chat o pulsa una tarea para que las revisiones vuelvan a ejecutarse hasta que lleves una hora sin usarla. **Revisar ahora** inicia una revisión inmediatamente.

## Ha fallado una ejecución

**Ejecuciones recientes**, en **Conexiones**, **Revisiones**, muestra cada ejecución. Si una falla, se vuelve a intentar automáticamente. Si tu IA deja de responder, por ejemplo, porque ha caducado el inicio de sesión, vuelve a iniciar sesión en **Ajustes**, **Modelo**. Las revisiones se reanudarán enseguida.

Si una ejecución se detuvo al alcanzar el límite de uso de tu plan de IA, indica **Se ha alcanzado el límite de uso de la IA.** y cuándo se restablece. Es una pausa, no un fallo: los mensajes quedan en espera y se revisan después del restablecimiento. No se envía nada a [informes de errores](error-reports.md).

## Apartados

Cuando una revisión deja un mensaje de lado dos veces, pasa a estar apartado. **Conexiones**, **Revisiones** indica cuántos hay, y **Apartados** los muestra.

Si un mensaje hace que fallen todas las revisiones mientras tu IA funciona, también se aparta para que se revisen los demás.

Si el mensaje es de una persona que te escribe a ti, de alguien a quien conoces o de un cliente, se vuelve a revisar unos 3 días después de haber llegado. Esa revisión lo convierte en una tarea o lo cierra. Lo que hayas descartado o pospuesto seguirá así.
