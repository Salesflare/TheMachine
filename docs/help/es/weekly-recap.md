---
title: Resumen semanal
area: weekly
summary: Una vez a la semana, un resumen de cómo le ha ido a tu Machine: tareas, promesas, personas y proyectos, y lo que ha detectado. Activado de forma predeterminada.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: fc1426c5d6d0ef50
---
## Qué incluye

- Requiere tu atención: promesas que te hicieron y que están atrasadas, y promesas tuyas que están atrasadas o vencen en las próximas dos semanas. Con Goals activado, también incluye un objetivo muy importante sin tareas en tres semanas, como máximo una vez cada dos semanas y el mismo objetivo, como máximo una vez cada seis semanas.
- La semana que viene: tus reuniones (con un enlace cuando la preparación esté lista), las tareas que vencen y las promesas que otras personas hicieron para entonces.
- Qué ha cambiado: cuántas tareas merecieron la pena, en comparación con la semana anterior; cuántas veces acertó **Hazlo** a la primera; qué ha ajustado en tu forma de escribir y en sus filtros; y cuántos borradores se enviaron tal como estaban.
- Para el equipo de The Machine: aprendizajes que compartir, si hay alguno pendiente. Consulta [Compartir aprendizajes con el equipo](share-learnings.md).
- Personas y proyectos: qué proyectos están ganando o perdiendo impulso, quién es nuevo y quién lleva tiempo sin dar señales.
- Entre bastidores: cuántas señales ha revisado esta semana y cuántas siguen pendientes.
- En [Telegram](telegram.md), recibirás opciones, cada una en su propio mensaje: una fuente con mucha actividad y sin resultados (**Dejar de revisar** o **Seguir revisando**) y una tarea pospuesta más de una vez (**No hace falta**, **Hazlo** o **Mantener**). No cambia nada hasta que pulses una opción.

Si dejas de revisar el remitente de un sistema de correo, sus informes de entrega no aparecerán en tu bandeja de entrada ni entre tus tareas. Tu Machine seguirá detectando [direcciones rechazadas](people.md#bounced), para que puedas hacer seguimientos con una dirección que funcione.

## Cuándo y dónde

De forma predeterminada, una vez a la semana, los viernes después de las 16:00 en tu zona horaria. Lo recibirás en [Telegram](telegram.md) o como una notificación titulada «Tu semana» desde la [app para móvil](phone-app.md) y la app del panel. También lo recibirás por correo si el correo está activado para **Resumen matutino** en Ajustes › Notificaciones. Con [Cuidado](security-levels.md) o si **Texto en las notificaciones** está desactivado, no lo recibirás por correo.

## Desactivarlo

Está activado de forma predeterminada. Desactívalo con el interruptor **Resumen semanal** en Ajustes › Notificaciones. Si lo desactivaste, seguirá desactivado. En tu propio ordenador, también puedes configurar `weekly_recap` en config.json: `enabled` en false con `chosen` en true, y, de forma opcional, `weekday` (del 1 al 7, el viernes es el 5) y `at` ("16:00"). Consulta la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
