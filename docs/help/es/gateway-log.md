---
title: Salud de Machine
area: connections
summary: El registro propio de tu Machine, para que detecte sus propios problemas. Solo lo lee.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: b4accfe20895b234
---
## Qué lee

El registro propio de tu Machine: ejecuciones fallidas, traspasos rechazados, mensajes de Telegram que no se enviaron y errores propios de The Machine. Una tarea te avisa cuando hay algo que arreglar.

Puede aparecer una tarea cuando los registros locales confirman que tu mensaje en el chat privado del bot de Telegram quedó sin respuesta. Puede que The Machine se detuviera antes de enviar una respuesta o que Telegram no pudiera entregarla. La tarea indica la fecha y la hora en que escribiste. Abre ese chat y responde a tu mensaje original. El texto de la solicitud no se incluye en la revisión.

Mientras aún se pueda volver a intentar enviar una respuesta o no esté claro si se entregó, la alerta permanece en Salud de Machine. Si más adelante se confirma que se envió una respuesta, la tarea se cierra sola.

En tu propio ordenador, Salud de Machine también puede mostrarte **Termina de instalar la última actualización**: una parte de una actualización necesita un reinicio breve por la noche, pero no se pudo hacer durante varias noches. Pídeselo en su chat y The Machine lo termina. La tarea se cierra sola cuando esa parte está instalada.

Si falla la actualización nocturna o tu Machine lleva más de una semana sin estar al día (el ordenador está apagado o en suspensión todas las noches, algo se ejecuta todas las noches o la actualización está desactivada), aparece una tarea, **Hay que revisar la actualización**, con el motivo. Tu versión sigue funcionando. Pídeselo en su chat y The Machine lo revisa. La tarea se cierra sola cuando se instala la actualización.

## Correcciones que una actualización dejó a un lado

Cuando The Machine se actualiza y una de sus propias correcciones deja de ser compatible con la nueva versión, la actualización la aparta y continúa, para que tu Machine nunca se quede con una versión antigua. Una tarea, **Rehacer una corrección que la actualización dejó a un lado**, indica de qué corrección se trata.

**Rehacer** hace que tu Machine vuelva a crearla en la nueva versión, como cualquier corrección propia: ves el cambio y tocas **Fusionar corrección**. Una vez fusionada, se descarta la copia antigua. También puedes cerrar la tarea.

## Tus archivos que una actualización conservó

Cuando una nueva versión incluye un archivo con el mismo nombre que uno que añadiste, la actualización cambia el nombre del tuyo en vez de sobrescribirlo y continúa. Una tarea indica cuántos archivos conservó y muestra el nombre antiguo y el nuevo de cada uno. Ciérrala cuando los hayas revisado.

## Qué puede hacer

Comprueba los registros locales. No vuelve a enviar mensajes.

## Conectarla

- En una Machine alojada, está en la página de configuración, dentro de **Más fuentes**, con el nombre Salud de Machine. Una por cada Machine.
- En tu propio ordenador: **Conexiones**, **Otras**, Salud de Machine. También puedes ejecutar `assistant connect gateway`.

## Quitarla

- En el panel: **Conexiones**, ábrela y selecciona **Detalles** y luego **Desconectar**.
- En una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

No hace falta desinstalar nada en ningún otro sitio.
