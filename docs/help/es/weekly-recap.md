---
title: Resumen semanal
area: weekly
summary: Una vez a la semana, un resumen breve de cómo te ha ido, qué te necesita y qué viene después. Activado de forma predeterminada.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: ef5cc184e6ef7bd7
---
## Qué incluye

Un mensaje breve, para leer en 20 segundos:

- Una línea sobre cómo te ha ido la semana: cuántas tareas has hecho, o si ha sido una semana tranquila, ajetreada o la primera. Si has estado fuera una semana, indica cuántas tareas pueden esperar y cuántas no. Si una fuente ha dejado de funcionar, indica desde cuándo no llega nada nuevo.
- **Te necesita**: como máximo, tres cosas. Primero, una fuente en la que volver a iniciar sesión; después, lo que has prometido y las tareas que vencen; por último, lo que te deben los demás y lo que está listo para recibir tu visto bueno. Si tienes activados los objetivos, a veces también aparece un objetivo muy importante que no ha recibido ninguna tarea en 3 semanas.
- **La semana que viene**: como máximo, tres cosas, primero las que tienen una tarea o una fecha y después tus reuniones con otras personas.

Una semana tranquila ocupa dos líneas.

## Toda la semana

Toca **Ver toda la semana** o la notificación para abrir Tu semana en el panel. Además de lo que dice el mensaje, verás:

- Qué más te necesita y qué más tienes previsto para la semana que viene.
- Proyectos que han tenido más actividad y personas nuevas cuyo nombre ya conoces.
- **¿Sigue siendo útil?**: una fuente con mucha actividad que no ha generado tareas (**Dejar de revisar** o **Seguir revisando**) y una tarea que has pospuesto más de una vez (**No hace falta**, **Hazlo** o **Mantener**). No cambia nada hasta que eliges. Con **Deshacer**, se vuelve a revisar una fuente.
- Para el equipo de The Machine: aprendizajes que compartir, si tienes alguno pendiente. Consulta [Compartir aprendizajes con el equipo](share-learnings.md).

Si dejas de revisar un remitente de un sistema de correo, sus informes de entrega no aparecerán en tu bandeja de entrada ni entre tus tareas. Tu Machine sigue detectando las [direcciones con errores de entrega](people.md#bounced), para que los seguimientos puedan usar una dirección que funcione.

## Cuándo y dónde

Una vez a la semana, los viernes después de las 16:00 en tu zona horaria de forma predeterminada, pero no el día que configuras The Machine. Llega por [Telegram](telegram.md) o como una notificación titulada «Tu semana» desde la [app para móvil](phone-app.md) y la app del panel. Si el texto de las notificaciones está desactivado, la notificación solo indica que tu semana está disponible.

Tu Machine cuenta qué tipos de líneas abres durante cuatro semanas para mostrar primero las más útiles. Los recuentos se quedan en tu Machine y no indican qué línea has abierto.

## Desactivarlo

Está activado de forma predeterminada. Desactívalo en Ajustes › Notificaciones con el interruptor **Resumen semanal**. Si lo has desactivado, seguirá desactivado. En tu propio ordenador también puedes configurar `weekly_recap` en config.json: `enabled` false con `chosen` true y, opcionalmente, `weekday` (del 1 al 7, el viernes es 5) y `at` ("16:00"). Consulta la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
