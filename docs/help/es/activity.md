---
title: Actividad
area: settings
summary: Una lista con todo lo que The Machine ha hecho por ti, de lo más reciente a lo más antiguo: mensajes, documentos, respuestas de Fleet, aprendizajes, conexiones y más.
covers: settings:activity
code: machine/runs/activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 9047874a3edebf75
---
## Qué muestra

Abre **Ajustes** y **Actividad**. Cada línea muestra algo que ha hecho The Machine, de lo más reciente a lo más antiguo, agrupado por día:

- qué hizo y cómo terminó: enviado, rechazado, fallido o deshecho; en el caso de un mensaje que [se envía más tarde](send-later.md), también cuándo se programó, modificó o canceló
- cuándo, qué cuenta o app usó y [qué lo permitió](activity.md#what-allowed-it)
- un enlace a la tarea, si la hay
- si conectaste una IA, como ChatGPT o Claude: su nombre seguido de **(IA conectada)**, para distinguirla de The Machine

Aquí aparecen los mensajes y las respuestas, los cambios en documentos y calendarios, los pasos en la web, los arreglos que fusionó, los agentes de programación, las preguntas y respuestas de Fleet, los aprendizajes enviados al equipo de The Machine, las habilidades, las importaciones del Graph, los datos que pediste a tu chat que olvidara (con **Deshacer**), las conexiones añadidas o eliminadas y cada revisión de nuestro equipo en [Acceso de soporte](get-support.md#support-access), incluidas las rechazadas.

## Qué lo permitió

En cada mensaje, cambio en un documento o calendario, paso en la web y arreglo fusionado se indica qué permitió que se hiciera:

- **Aprobado en la tarea** o **Aprobado en Telegram**: tocaste Enviar, Confirmar o Fusionar
- **Aprobado por voz**: diste tu visto bueno en Hablar
- Si se trata de una [IA conectada](ai-connections.md#send-when-i-say-so), Actividad indica qué IA pidió el envío y cita las palabras que dijo haber recibido. Puedes deshacer el envío aquí hasta que empiece. Las palabras que dijo haber recibido no se incluyen en la exportación de conocimiento.
- **Aprobado con Siri**: diste el visto bueno a la propia confirmación de Siri en la app para iPhone
- **Se tocó «Hazlo»**: tocaste Hazlo en la tarea
- **Pedido en el chat**: lo pediste por escrito; se cita el inicio de tu mensaje. La cita solo aparece mientras esas palabras sigan en tu mensaje.
- **Seguimiento que envió por sí sola**, **Arreglo pequeño, lo fusionó ella sola**, **Documento privado nuevo, creado por sí sola** o **Preparado con antelación, por sí sola**: se hizo por uno de tus ajustes o por una de las reglas propias de The Machine
- **Sin aprobación registrada**: no se registró ninguna aprobación. También aparece en nuestros [informes de errores](error-reports.md), para que podamos encontrar qué hizo que no se registrara.

En los pasos en la web también aparece la ejecución de una tarea que hizo clic o escribió en una página, junto con qué la permitió. El trabajo que continúa después de posponerlo conserva la autorización que tenía antes.

Las líneas más antiguas, de antes de que empezáramos a registrar esto, conservan el texto anterior, como **Tras tu visto bueno**.

## Filtrar la lista

Elige un tipo en la lista de arriba, como **Mensajes** o **Fleet**. **Rechazado o bloqueado** muestra solo lo que no se hizo y por qué. Toca **Mostrar más** para cargar líneas anteriores.

## Otros lugares

El chat de cada tarea cuenta su propia historia; desde Actividad puedes abrirlo. En Fleet, **Actividad** muestra las mismas líneas de tus Fleets y aprendizajes. En los aprendizajes aparece la opción **Retirar**. En Ajustes, **Seguridad**, **Ver cada revisión en Actividad** abre las revisiones de nuestro equipo.

Actividad solo muestra lo que pasó. Nunca cambia lo que puede hacer The Machine.
