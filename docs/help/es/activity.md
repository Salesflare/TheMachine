---
title: Actividad
area: settings
summary: Una lista de todo lo que hizo The Machine por ti, empezando por lo más reciente: mensajes, documentos, respuestas de Fleet, aprendizajes, conexiones y mucho más.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: a1d2f4138bada157
---
## Qué muestra

Abre **Ajustes** y **Actividad**. Cada línea muestra algo que hizo The Machine, empezando por lo más reciente y agrupado por día:

- qué hizo y cómo terminó: enviado, rechazado, fallido o deshecho; si es un mensaje que [se enviará más tarde](send-later.md), también cuándo se programó, modificó o canceló
- cuándo ocurrió, qué cuenta o app usó y [qué lo permitió](activity.md#what-allowed-it)
- un enlace a su tarea, si la hay
- si es una IA que conectaste, como ChatGPT o Claude: su nombre seguido de **(IA conectada)**, para distinguirla de The Machine

La lista incluye mensajes y respuestas, cambios en documentos y calendarios, pasos en la web, arreglos que fusionó, agentes de programación, preguntas y respuestas de Fleet, aprendizajes enviados al equipo de The Machine, habilidades, importaciones de Graph, datos que pediste a tu chat que olvidara (con **Deshacer**), conexiones añadidas o eliminadas y cada revisión de nuestro equipo en [Acceso del equipo de asistencia](get-support.md#support-access), incluidas las rechazadas.

## Qué lo permitió

Cada mensaje, cambio en un documento o calendario, paso en la web y arreglo fusionado indica qué permitió que se hiciera, tal como ocurrió:

- **Aprobado en la tarea** o **Aprobado en Telegram**: tocaste Enviar, Confirmar o Fusionar
- **Aprobado por voz**: dijiste que sí en Talk
- **Aprobado con Siri**: aceptaste la confirmación de Siri en la app para iPhone
- **Se tocó «Hazlo»**: tocaste **Hazlo** en la tarea
- **Pedido en el chat**: lo pediste por escrito. Se muestra el inicio de tu mensaje entre comillas. La cita solo aparece mientras esas palabras sigan en tu mensaje.
- **Seguimiento que envió por sí sola**, **Arreglo pequeño, lo fusionó ella sola**, **Documento privado nuevo, creado por sí sola** o **Preparado con antelación, por sí sola**: lo permitió un ajuste tuyo o una de las reglas propias de The Machine
- **Sin aprobación registrada**: no quedó constancia de ninguna aprobación. También se envía a nuestros [informes de errores](error-reports.md), para que podamos encontrar el paso que se pasó por alto.

En «Pasos en la web» también se muestra la ejecución de una tarea que hizo clic o escribió en una página, junto con lo que la permitió. El trabajo que continúa después de posponerlo conserva lo que lo permitió antes de posponerlo.

Las líneas antiguas, de antes de que empezáramos a registrar esta información, conservan sus textos anteriores, como **Tras tu OK**.

## Filtrarlo

Elige un tipo en la lista de arriba, como **Mensajes** o **Fleet**. **Rechazado o bloqueado** muestra solo lo que no se llegó a hacer y el motivo. **Mostrar más** carga líneas anteriores.

## Otros sitios

El chat de una tarea cuenta su propia historia y Actividad enlaza a él. En Fleet, **Actividad** muestra las mismas líneas de tus Fleets y aprendizajes; para un aprendizaje, aparece **Retirar**. En Ajustes, **Seguridad**, **Ver cada revisión en Actividad** abre las revisiones de nuestro equipo.

Actividad solo muestra lo que ocurrió. Nunca cambia lo que puede hacer The Machine.
