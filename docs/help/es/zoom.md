---
title: Zoom
area: connections
summary: Los resúmenes y las transcripciones de AI Companion de las reuniones que organizas, y tus propias notas de My Notes. Solo lee.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## Qué lee

El resumen de AI Companion de cada reunión de Zoom que organizas y su transcripción, si Zoom la tiene: los últimos 7 días desde que conectas Zoom y, después, las nuevas a medida que llegan. También lee tu nombre y tu correo de Zoom para saber de quién son las reuniones.

Para ver los resúmenes, necesitas un plan de pago de Zoom, tener AI Companion activado durante la reunión y no usar el cifrado de extremo a extremo.

En las reuniones que organiza otra persona, Zoom guarda tus notas de AI Companion (My Notes) en tu propia cuenta de Zoom. Tu Machine las lee para las reuniones de Zoom que aparecen en tu calendario, incluso si las organiza otra empresa, cuando el inicio de sesión de Zoom permite leer My Notes.

Zoom también te envía un correo cuando las notas están listas. Cuando se verifica que el correo es realmente de Zoom y contiene el resumen, la reunión lo muestra hasta que llega la copia de Zoom. Si solo contiene un enlace, la reunión muestra **Notas en Zoom**, que abre las notas en Zoom.

## Qué hace con ellas

Asocia cada resumen con la reunión correspondiente de tu calendario. Aparece en **Notas** de esa reunión y la transcripción, en **Transcripción**, marcada como **De Zoom**, junto a lo que hayas añadido. Tu Machine crea tareas a partir de los siguientes pasos que te corresponden. No se envía nada hasta que tú lo envíes.

## Qué puede hacer

Solo lee y solo tus propias reuniones. Nunca crea, modifica ni elimina nada en Zoom. Tu inicio de sesión de Zoom permanece en tu Machine.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Zoom, elige trabajo o personal y pulsa **Conectar Zoom**.
3. Inicia sesión en Zoom y autoriza a The Machine, desarrollada por Salesflare.

O, en el panel: **Conexiones**, **Reuniones**, elige Zoom y pulsa **Iniciar sesión con Zoom**. Al terminar, volverás al panel.

En tu propio ordenador, cuando esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Reuniones**, elige Zoom y pulsa **Iniciar sesión con Zoom**.

## Quitarla

- En el panel: **Conexiones**, abre Zoom, pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Zoom en la página de configuración.

## Desinstalarla en Zoom

Inicia sesión en marketplace.zoom.us, abre Manage y luego Added Apps, y elimina The Machine. Ya no podrá leer nada. Lo que ya haya importado seguirá en tu Machine hasta que lo elimines. Consulta [Cancelar y eliminar](cancel-and-delete.md).
