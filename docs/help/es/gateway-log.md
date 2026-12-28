---
title: Salud de tu Machine
area: connections
summary: El registro propio de tu Machine, para que detecte sus propios problemas. Solo lo consulta.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: fedb39372df30011
---
## Qué consulta

El registro propio de tu Machine: ejecuciones fallidas, traspasos rechazados, mensajes de Telegram que no se enviaron y errores de The Machine. Una tarea te avisa cuando hay que arreglar algo.

Puede aparecer una tarea cuando los registros locales confirman que nadie respondió a tu mensaje en el chat privado del bot de Telegram. Puede que The Machine se haya detenido antes de enviar una respuesta o que Telegram no haya podido entregarla. La tarea indica la fecha y la hora en que escribiste. Abre ese chat y responde a tu mensaje original. El texto de la solicitud no se incluye en la revisión.

Mientras todavía se pueda reintentar una respuesta o no se sepa con certeza si se entregó, la alerta permanece en Salud de tu Machine. Si más tarde se confirma la respuesta, la tarea se cierra automáticamente.

En tu propio ordenador, Salud de tu Machine también puede mostrarte **Termina de instalar la última actualización**: una parte de una actualización necesita un breve reinicio por la noche, pero durante algunas noches no se pudo hacer. Pregunta en su chat y The Machine termina de instalarla. La tarea se cierra automáticamente cuando esa parte está instalada.

Si falla la actualización nocturna o tu Machine lleva más de una semana sin actualizarse (porque el ordenador está apagado o en reposo todas las noches, porque algo se ejecuta todas las noches o porque la actualización está desactivada), recibirás una tarea, **Hay que revisar la actualización**, que indica el motivo. Se cierra automáticamente cuando se instala la actualización.

La mayoría de las actualizaciones fallidas no requieren que hagas nada: se vuelven a intentar la noche siguiente. Si puedes hacer algo, como actualizar Node.js o reiniciar el ordenador, la tarea te lo indica. También puedes preguntar en su chat y The Machine lo investiga.

## Correcciones apartadas por una actualización

Cuando The Machine se actualiza y una de sus propias correcciones ya no encaja con la nueva versión, la actualización la aparta y sigue adelante. Así, tu Machine nunca se queda con una versión antigua. Una tarea, **Rehacer una corrección que la actualización dejó a un lado**, indica de qué corrección se trata.

Con **Rehacer**, tu Machine vuelve a crearla para la nueva versión, como con cualquier corrección propia: verás el cambio y podrás pulsar **Fusionar corrección**. Cuando se fusione, se eliminará la copia anterior. También puedes cerrar la tarea.

## Archivos tuyos que conservó una actualización

Si una nueva versión incluye un archivo con el mismo nombre que uno que añadiste, la actualización cambia el nombre del tuyo en vez de sobrescribirlo y sigue adelante. Una tarea indica cuántos archivos conservó y enumera cada nombre anterior y nuevo. Ciérrala cuando los hayas revisado.

## Qué puede hacer

Comprueba los registros locales. No vuelve a enviar mensajes.

## Conectarla

- En una Machine alojada, está en la página de configuración, en **Más fuentes**, como Salud de tu Machine. Hay una por Machine.
- En tu propio ordenador: **Conexiones**, **Otras**, Salud de tu Machine. O ejecuta `assistant connect gateway`.

## Quitarla

- En el panel: **Conexiones**, abre Salud de tu Machine y pulsa **Detalles** y luego **Desconectar**.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Salud de tu Machine en la página de configuración.

No hace falta desinstalar nada en ningún otro sitio.
