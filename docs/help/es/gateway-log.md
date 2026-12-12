---
title: Salud de Machine
area: connections
summary: El registro propio de tu Machine, para que detecte sus propios problemas. Solo lectura.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: c75c98082e880fb9
---
## Qué lee

El registro propio de tu Machine: ejecuciones fallidas, traspasos rechazados, mensajes de Telegram que no se enviaron y errores de The Machine. Una tarea te avisa cuando hay algo que arreglar.

Puede aparecer una tarea cuando los registros locales confirman que tu mensaje en el chat privado del bot de Telegram quedó sin respuesta. Puede que The Machine se detuviera antes de responder o que Telegram no pudiera entregar la respuesta. La tarea indica la fecha y la hora en que escribiste. Abre ese chat y responde a tu mensaje original. El texto de la solicitud no se incluye en la revisión.

Mientras todavía se pueda volver a intentar enviar una respuesta o no esté claro si se entregó, la alerta permanece en Salud de Machine. Si más tarde se confirma una respuesta, la tarea se cierra sola.

En tu propio ordenador, Salud de Machine también puede mostrarte **Termina de instalar la última actualización**: una parte de una actualización necesita un breve reinicio nocturno, pero durante varias noches no se pudo hacer. Pídeselo en su chat y The Machine lo termina. La tarea se cierra sola cuando esa parte queda instalada.

## Correcciones que una actualización dejó a un lado

Cuando The Machine se actualiza y una de sus propias correcciones ya no encaja con la nueva versión, la actualización la aparta y continúa, para que tu Machine nunca se quede en una versión antigua. Una tarea, **Rehacer una corrección que la actualización dejó a un lado**, indica de qué corrección se trata.

**Rehacer** hace que tu Machine vuelva a crearla en la nueva versión, como cualquier corrección propia: verás el cambio y tocarás **Integrar corrección**. Una vez integrada, se elimina la copia anterior. También puedes cerrar la tarea.

## Tus archivos que conservó una actualización

Cuando una nueva versión incluye un archivo con el mismo nombre que uno que añadiste, la actualización cambia el nombre del tuyo en vez de sobrescribirlo y continúa. Una tarea indica cuántos archivos conservó y muestra cada nombre anterior y nuevo. Ciérrala cuando los hayas revisado.

## Qué puede hacer

Comprueba los registros locales. No vuelve a enviar mensajes.

## Conectarla

- En una Machine alojada, está en la página de configuración, en **Más fuentes**, como Salud de Machine. Hay una por Machine.
- En tu propio ordenador: **Conexiones**, **Otras**, Salud de Machine. También puedes ejecutar `assistant connect gateway`.

## Quitarla

- En el panel: **Conexiones**, ábrela, **Detalles** y luego **Desconectar**.
- En una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

No hay nada más que desinstalar.
