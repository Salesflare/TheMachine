---
title: Fireflies
area: connections
summary: Resúmenes y transcripciones de las reuniones que grabó Fireflies. Solo tiene acceso de lectura.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## Qué lee

Los resúmenes y las transcripciones que Fireflies creó de las reuniones en las que participaste: los de los últimos 7 días al conectarlo y, después, los nuevos a medida que estén disponibles. Las reuniones que Fireflies aún esté resumiendo se importan cuando termina.

Cada uno se añade a la reunión correspondiente en tu Calendario: la que Fireflies identifica, o, si no, la reunión que tenga el mismo enlace de Zoom o Google Meet, o la que sea a la misma hora. El resumen, las tareas pendientes y las palabras clave de Fireflies aparecen en Notas; la transcripción, con sus participantes, en Transcripción. Ambas llevan la marca **De Fireflies**. Lo que añadas tú se conserva.

Después de la reunión, The Machine los lee para detectar lo que se prometió, se decidió o quedó pendiente, como «Te enviaré la presentación», y solo crea tareas cuando los siguientes pasos están claros. Las personas de la reunión se vinculan a tu [Graph](graph.md) por su dirección de correo.

## Qué puede hacer

Nada en Fireflies. Solo lee y nunca cambia, comparte ni elimina una reunión.

## Qué necesita

Tu clave de API de Fireflies. Lee las reuniones que puedes ver en Fireflies, pero solo se importan aquellas en las que participaste. El plan gratuito de Fireflies permite 500 solicitudes a la API al día, suficiente para que The Machine compruebe cada 15 minutos y lea cada reunión una sola vez.

## Conectarlo

1. En Fireflies: **Integraciones**, **Fireflies API**. Copia tu clave de API.
2. En el panel: **Conexiones**, **Reuniones**, Fireflies. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Fireflies. En tu propio ordenador, `assistant connect fireflies` también te la pide.
3. Pega la clave, elige **Trabajo** o **Personal** y pulsa **Conectar**.

La clave se comprueba enseguida y la conexión recibe el nombre de tu dirección de Fireflies. Si más adelante Fireflies deja de aceptar la clave, Fireflies, en **Conexiones**, te pedirá una nueva. Si Fireflies está ocupado o no está disponible durante un tiempo, volverá a intentarlo automáticamente.

## Quitarla

- En el panel: **Conexiones**, abre Fireflies, **Detalles** y, después, **Desconectar**. Lo que ya haya importado seguirá ahí.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Fireflies en la página de configuración.
