---
title: Resumen semanal
area: weekly
summary: Una vez por semana, descubre cómo le ha ido a tu Machine: tareas, promesas, personas y proyectos, y lo que ha detectado. Está activado de forma predeterminada.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: 557e58fdf70c3a2e
---
## Qué incluye

- Requiere tu atención: promesas que te hicieron y que están vencidas, y tus propias promesas vencidas o que vencen en las próximas dos semanas. Si tienes activados los objetivos, también incluye un objetivo muy importante que lleva 3 semanas sin tareas. Esto aparece como máximo una vez cada dos semanas, y el mismo objetivo, como máximo una vez cada seis semanas.
- La semana que viene: tus reuniones (con un enlace cuando la preparación esté lista), las tareas que vencen y las promesas que otras personas hicieron para entonces.
- Qué ha cambiado: cuántas tareas merecieron la pena en comparación con la semana anterior, con qué frecuencia **Hazlo** acertó a la primera, qué ajustes hizo a tu forma de escribir y a sus filtros, y cuántos borradores se enviaron tal como estaban.
- Para el equipo de The Machine: aprendizajes que compartir, si tienes alguno pendiente. Consulta [Compartir aprendizajes con el equipo](share-learnings.md).
- Personas y proyectos: proyectos que cobran o pierden impulso, quién es nuevo y quién ha dejado de dar señales.
- Entre bastidores: cuántas señales revisó esta semana y cuántas siguen pendientes.
- En [Telegram](telegram.md), las opciones aparecen a continuación, cada una en su propio mensaje: una fuente con mucha actividad y sin resultados (**Dejar de revisar** o **Seguir revisando**) y una tarea pospuesta más de una vez (**No hace falta**, **Hazlo** o **Mantener**). No cambia nada hasta que toques una opción.

Si dejas de revisar un remitente de un sistema de correo, sus informes de entrega no aparecerán en tu bandeja de entrada ni entre tus tareas. Tu Machine sigue detectando las [direcciones con errores de entrega](people.md#bounced), para que los seguimientos puedan usar una dirección que funcione.

## Cuándo y dónde

De forma predeterminada, una vez por semana, los viernes después de las 16:00 en tu zona horaria. Lo recibirás por [Telegram](telegram.md) o como notificación titulada "Tu semana" desde la [app móvil](phone-app.md) y la app del panel.

## Desactivarlo

Está activado de forma predeterminada. Desactívalo en Ajustes › Notificaciones con el interruptor **Resumen semanal**. Si lo has desactivado, seguirá desactivado. En tu propio ordenador también puedes configurar `weekly_recap` en config.json: `enabled` false con `chosen` true y, opcionalmente, `weekday` (del 1 al 7, el viernes es 5) y `at` ("16:00"). Consulta la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
