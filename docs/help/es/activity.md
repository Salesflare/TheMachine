---
title: Actividad
area: settings
summary: Una lista de todo lo que The Machine ha hecho por ti, de lo más reciente a lo más antiguo: mensajes, documentos, respuestas de Fleet, aprendizajes, conexiones y más.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 5800e9964ab89419
---
## Qué muestra

Abre **Ajustes** y **Actividad**. Cada línea corresponde a algo que hizo The Machine, ordenado por día de lo más reciente a lo más antiguo:

- qué hizo y cómo terminó: enviado, rechazado, fallido o deshecho; en el caso de un mensaje que [se envía más tarde](send-later.md), también cuándo se programó, modificó o canceló
- cuándo, qué cuenta o app usó y [qué lo permitió](activity.md#what-allowed-it)
- un enlace a su tarea, si la hay
- si se trata de una IA que conectaste, como ChatGPT o Claude: su nombre seguido de **(IA conectada)**, para que puedas distinguirla de la propia The Machine

Incluye mensajes y respuestas, cambios en documentos y calendarios, pasos en la web, arreglos que fusionó, agentes de programación, preguntas y respuestas de Fleet, aprendizajes enviados al equipo de The Machine, habilidades, importaciones de Graph, datos que pediste a tu chat que olvidara (con **Deshacer**), conexiones añadidas o eliminadas y cada revisión de nuestro equipo en [Acceso de asistencia](get-support.md#support-access), incluso las rechazadas.

## Qué lo permitió

Cada mensaje, cambio en un documento o calendario, paso en la web y arreglo fusionado indica qué permitió que se llevara a cabo:

- **Aprobado en la tarea** o **Aprobado en Telegram**: tocaste Enviar, Confirmar o Fusionar
- **Aprobado por voz**: dijiste que sí en Talk
- Para una [IA conectada](ai-connections.md#send-when-i-say-so), Actividad indica qué IA solicitó el envío y cita las palabras que comunicó. Puedes deshacer el envío aquí hasta que empiece. Las palabras comunicadas no se incluyen en la exportación de conocimiento.
- **Aprobado con Siri**: diste el visto bueno a la propia confirmación de Siri en la app para iPhone
- **Se tocó «Hazlo»**: tocaste Hazlo en la tarea
- **Pedido en el chat**: lo pediste con palabras, y se muestra el principio de tu mensaje entre comillas. La cita solo aparece mientras esas palabras sigan en tu mensaje.
- **Seguimiento que envió por sí sola**, **Arreglo pequeño, lo fusionó ella sola**, **Documento privado nuevo, creado por sí sola** o **Preparado con antelación, por sí sola**: lo permitió un ajuste tuyo o una de las reglas propias de The Machine
- **Sin aprobación registrada**: no se registró nada para esa acción. También aparece en nuestros [informes de errores](error-reports.md), para que podamos encontrar el paso que se pasó por alto.

Pasos en la web también muestra las ejecuciones de una tarea que hicieron clic o escribieron en una página, junto con lo que permitió cada ejecución. Si un trabajo continúa después de posponerlo, conserva lo que lo permitió antes de posponerlo.

Las líneas antiguas, de antes de que se registrara esta información, mantienen el texto anterior, como **Tras tu OK**.

## Filtrar

Elige un tipo en la lista de arriba, como **Mensajes** o **Fleet**. **Rechazado o bloqueado** muestra solo lo que no se llevó a cabo y por qué. **Mostrar más** carga líneas anteriores.

## Otros lugares

El chat de una tarea sigue contando lo que pasó; Actividad incluye un enlace. En Fleet, **Actividad** muestra las mismas líneas de tus Fleets y aprendizajes, con la opción **Retirar** para un aprendizaje. En Ajustes, **Seguridad**, **Ver cada revisión en Actividad** abre las revisiones de nuestro equipo.

Actividad solo muestra lo que ocurrió. Nunca cambia lo que The Machine puede hacer.
