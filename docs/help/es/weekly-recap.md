---
title: Resumen semanal
area: weekly
summary: Una vez por semana, un resumen de lo que ha hecho tu Machine: tareas, promesas, personas, proyectos y lo que ha observado. Activado de forma predeterminada.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: f8f5e9c29dbbae14
---
## Qué incluye

- Necesita tu atención: promesas que te hicieron y ya vencieron, y tus propias promesas que ya vencieron o vencen en las próximas dos semanas. Si tienes los objetivos activados, también incluye un objetivo muy importante sin tareas desde hace 3 semanas, como máximo una vez cada dos semanas y el mismo objetivo como máximo una vez cada seis semanas.
- La semana que viene: tus reuniones (con un enlace cuando la preparación esté lista), las tareas que vencen y las promesas que otras personas hicieron para entonces.
- Qué ha cambiado: cuántas tareas merecieron la pena, en comparación con la semana anterior; cuántas veces **Hazlo** acertó a la primera; qué ajustes hizo en tu forma de escribir y en sus filtros, y cuántos borradores se enviaron tal como estaban.
- Para el equipo de The Machine: aprendizajes que compartir, si tienes alguno pendiente. Consulta [Compartir aprendizajes con el equipo](share-learnings.md).
- Personas y proyectos: proyectos que cobran impulso o lo pierden, quién es nuevo y quién ha dejado de dar señales.
- Entre bastidores: cuántas señales revisó esta semana y cuántas siguen pendientes.
- En [Telegram](telegram.md), tienes opciones para elegir, cada una en su propio mensaje: una fuente muy activa pero sin resultados (**Dejar de revisar** o **Seguir revisando**) y una tarea pospuesta más de una vez (**No hace falta**, **Hazlo** o **Mantener**). Nada cambia hasta que toques una opción.

## Cuándo y dónde

Una vez a la semana, los viernes después de las 16:00 en tu zona horaria, de forma predeterminada. Lo recibirás por [Telegram](telegram.md) o como una notificación titulada "Tu semana" desde la [app para móvil](phone-app.md) y la app del panel. También te llegará por correo si el correo está activado para **Resumen matutino** en Ajustes › Notificaciones. Si usas el nivel [Cuidadoso](security-levels.md) o tienes desactivado **Texto en las notificaciones**, no te llegará por correo.

## Desactivarlo

Está activado de forma predeterminada. Desactívalo con el interruptor **Resumen semanal** en Ajustes › Notificaciones. Si lo desactivaste, seguirá desactivado. En tu propio ordenador también puedes configurar `weekly_recap` en config.json: `enabled` false con `chosen` true y, si quieres, `weekday` (del 1 al 7; el viernes es 5) y `at` ("16:00"). Consulta la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
