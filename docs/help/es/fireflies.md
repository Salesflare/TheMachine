---
title: Fireflies
area: connections
summary: Resúmenes y transcripciones de las reuniones que grabó Fireflies. Solo lectura.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## Qué lee

Los resúmenes y las transcripciones de las reuniones de Fireflies en las que participaste: los últimos 7 días al conectarlo y, después, las nuevas reuniones que vaya grabando. Las reuniones que Fireflies todavía esté resumiendo se añaden cuando termina.

Cada una se añade a su reunión en tu Calendario: a la que Fireflies le asigna el nombre, o, si no, a la que tiene el mismo enlace de Zoom o Google Meet, o a la que coincide en hora. El resumen, las tareas pendientes y las palabras clave de Fireflies aparecen en Notas, y la transcripción con sus participantes, en Transcripción. Se marcan como **De Fireflies**. Lo que hayas añadido tú se conserva.

Después de la reunión, The Machine los lee para detectar lo que se prometió, decidió o sigue pendiente, como «Te enviaré la presentación», y crea tareas solo cuando los próximos pasos están claros. Los participantes de la reunión se vinculan a tu [Graph](graph.md) mediante su correo.

## Qué puede hacer

Nada en Fireflies. Solo lee, y nunca cambia, comparte ni elimina una reunión.

## Qué necesita

Tu clave de API de Fireflies. Lee las reuniones que puedes ver en Fireflies, pero solo añade aquellas en las que participaste. El plan gratuito de Fireflies permite 500 solicitudes a la API al día, más que suficientes: The Machine comprueba cada 15 minutos y lee cada reunión una sola vez.

## Conectarlo

1. En Fireflies: **Integraciones**, **API de Fireflies**. Copia tu clave de API.
2. En el panel: **Conexiones**, **Reuniones**, Fireflies. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Fireflies. En tu propio ordenador, `assistant connect fireflies` también te la pide.
3. Pega la clave, elige **Trabajo** o **Personal** y pulsa **Conectar**.

Comprueba la clave al momento y asigna a la conexión el nombre de tu dirección de Fireflies. Si más adelante Fireflies rechaza la clave, Fireflies te pedirá una nueva en **Conexiones**. Si Fireflies está ocupado o sin conexión durante un tiempo, lo vuelve a intentar automáticamente.

## Quitarla

- En el panel: **Conexiones**, abre Fireflies, pulsa **Detalles** y, después, **Desconectar**. Se conserva todo lo que ya haya añadido.
- En una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.
