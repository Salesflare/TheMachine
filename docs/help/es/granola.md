---
title: Granola
area: connections
summary: Notas y transcripciones de las reuniones que has tenido en Granola. Solo las lee.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## Qué lee

Las notas y transcripciones de las reuniones en las que has participado, de los últimos 7 días al conectar y, después, las nuevas que vayan llegando. Las notas que aún se estén escribiendo se importan cuando Granola las termina.

Cada elemento se añade a la reunión correspondiente del Calendario, la que indica Granola o, si no, la que coincida en horario. Las notas de Granola aparecen en Notas y la transcripción, en Transcripción, marcadas como **De Granola**. Lo que hayas añadido tú se conserva.

Después de la reunión, The Machine las lee para detectar qué se prometió, qué se decidió o qué sigue pendiente, como «Te enviaré la presentación», y crea tareas solo cuando hay próximos pasos claros. Las personas de la reunión se vinculan a tu [Graph](graph.md) mediante su dirección de correo.

## Qué puede hacer

Nada en Granola. Solo lee, y nunca modifica, comparte ni elimina una nota.

## Qué necesita

Una clave de API personal de Granola. Granola ofrece claves de API en sus planes Business y Enterprise. La clave puede leer tus propias notas y las que se han compartido contigo, tal como las ves en Granola.

## Conectarla

1. En la aplicación de escritorio de Granola: **Ajustes**, **Conectores**, **Claves de API**. Crea una clave con acceso a las notas personales y cópiala.
2. En el panel: **Conexiones**, **Reuniones**, Granola. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Granola. En tu ordenador, `assistant connect granola` también te lo pide.
3. Pega la clave, elige **Trabajo** o **Personal** y pulsa **Conectar**.

La clave se comprueba en el momento. Si Granola deja de aceptarla más adelante, Granola te pedirá una clave nueva en **Conexiones**.

## Quitarla

- En el panel: **Conexiones**, abre Granola y selecciona **Detalles** y, después, **Desconectar**. Lo que ya se haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Granola en la página de configuración.

## Revocar la clave en Granola

En la aplicación de escritorio de Granola: **Ajustes**, **Conectores**, **Claves de API** y elimina la clave.
