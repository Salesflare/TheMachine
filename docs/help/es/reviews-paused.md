---
title: Sin tareas nuevas
area: troubleshooting
summary: Las revisiones están desactivadas, en espera o se han detenido al alcanzar el límite de uso de tu modelo. Cómo saberlo y qué hacer.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, model_budget.py, machine/app/ahead_hold.py
order: 3
translated: 8278a00d7cf9890a
---
Las tareas salen de las revisiones: tu Machine analiza lo que ha llegado en los últimos 15 minutos, aproximadamente.

## Te acabas de registrar

En una Machine alojada nueva, las revisiones se inician automáticamente cuando conectas la IA y el correo. En Tareas aparece una barra de progreso durante el primer análisis, sin mostrar ningún número hasta que empiece a leer. Cuando ya se sabe cuánto tardará, indica un tiempo aproximado: «Primeras tareas en unos 2 min». Si falta algún paso, **Te necesita** indica cuál, por ejemplo **Conectar correo**, e incluye un enlace a ese paso.

Mientras lee, Tareas muestra cuánto ha avanzado («Ha leído 20 de 132 mensajes. Leyendo los siguientes 40…»), algunas de las personas y organizaciones que ha encontrado y tu primera tarea en cuanto aparece. El número cuenta los mensajes que ya ha terminado de leer; la barra sigue avanzando mientras lee los siguientes. Los nombres proceden de tu correo y solo los ves tú.

Si el primer análisis no encuentra nada para ti, indica qué ha leído y ofrece los siguientes pasos, como conectar un servicio del que recibes muchos correos o preguntar qué ha cambiado esta semana.

## Las revisiones están desactivadas

En la parte superior de Tareas aparece «Las revisiones están desactivadas, así que aún no llegan tareas». En una Machine alojada, pulsa **Activar las revisiones**. En tu ordenador, ejecuta `./install.sh --activate`.

## El límite de tu modelo

Para dejar margen para tus chats, las revisiones se pausan cuando alcanzan aproximadamente el 65 % del límite de 5 horas de tu plan de IA y el 90 % del límite semanal. Si tienes un modelo de respaldo en otro plan, las revisiones no esperan. Consulta [Modelo](model.md).

Mientras las revisiones esperan, en la parte superior del panel se indica hasta cuándo, por ejemplo: «Las revisiones esperan hasta las 07:15 para reservar tu cuota semanal de ChatGPT». **Revisar ahora** inicia una revisión de todos modos. En **Ajustes**, **Modelo** puedes ver tus límites.

No se pierde nada: se revisa lo que ha llegado en cuanto se puede. Si la espera se alarga, primero se revisan los mensajes recientes de personas y cada revisión también procesa algunos de los más antiguos.

Hasta que se ponga al día, las tareas nuevas llegan sin borrador para que tu plan se dedique primero a revisar tus mensajes. Los borradores llegan más tarde, y las tareas urgentes no esperan. Pulsa **Hazlo** para obtener uno ahora.

## Por la noche

De las 00:00 a las 06:30, las revisiones se pausan y los mensajes nuevos quedan en espera. Se revisan todos juntos a las 06:30, antes del resumen de la mañana. **Revisiones** indica «En pausa por la noche. Se pondrá al día a las 06:30». Usa la app, escribe en el chat o pulsa una tarea para que se reanuden las revisiones, que seguirán hasta que lleves una hora sin usar la app. **Revisar ahora** inicia una revisión de inmediato.

## Falló una ejecución

**Ejecuciones recientes**, en **Conexiones**, **Revisiones**, muestra cada ejecución. Si una falla, se vuelve a intentar automáticamente. Si la IA deja de responder, por ejemplo, porque ha caducado la sesión, vuelve a iniciar sesión en **Ajustes**, **Modelo**. Las revisiones se reanudarán enseguida.

Si una ejecución se detiene al alcanzar el límite de uso de tu plan de IA, muestra **Se ha alcanzado el límite de uso de la IA.** e indica cuándo se restablece. Es una pausa, no un fallo: los mensajes quedan en espera y se revisan después del restablecimiento. No se envía nada a los [informes de errores](error-reports.md).

## Apartados

Cuando una revisión pospone un mensaje dos veces, se aparta. **Conexiones**, **Revisiones** indica cuántos hay y **Apartados** los muestra.

Si un mensaje hace que fallen todas las revisiones mientras la IA funciona, también se aparta para que se revisen los demás.

Los mensajes de alguien que te escribe, de alguien que conoces o de un cliente se vuelven a revisar una vez, unos 3 días después de recibirlos. Esa revisión crea una tarea o la cierra. Lo que hayas descartado o pospuesto se queda así.
