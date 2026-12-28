---
title: Zoom
area: connections
summary: Resúmenes y transcripciones de AI Companion de las reuniones que organizas, y tus propias notas de My Notes. Solo lectura.
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## Qué lee

El resumen de AI Companion de cada reunión de Zoom que organizas y, si Zoom tiene una, su transcripción: las de los últimos 7 días cuando conectas Zoom y, después, las nuevas a medida que llegan. También lee tu nombre y tu correo de Zoom para saber de quién son las reuniones.

Para tener resúmenes, necesitas un plan de pago de Zoom, AI Companion activado durante la reunión y que no haya cifrado de extremo a extremo.

Si otra persona organiza la reunión, Zoom guarda tus notas de IA (My Notes) en tu propia cuenta de Zoom. Tu Machine las lee en las reuniones de Zoom de tu calendario, también cuando las organiza otra empresa, siempre que hayas autorizado la lectura de My Notes al iniciar sesión en Zoom.

Zoom también te envía un correo cuando las notas están listas. Si comprobamos que el correo es realmente de Zoom y que contiene el resumen, la reunión lo muestra hasta que llega la copia de Zoom. Si el correo solo incluye un enlace, la reunión muestra **Notas en Zoom**, que abre las notas en Zoom.

## Qué hace con ellas

Asocia cada resumen a la reunión correspondiente de tu calendario. Aparece en **Notas** de esa reunión, y la transcripción aparece en **Transcripción**, marcada como **De Zoom**, junto a lo que hayas añadido. Tu Machine crea tareas a partir de los próximos pasos que te corresponden. No se envía nada hasta que lo envías tú.

## Qué puede hacer

Solo lee, y solo tus propias reuniones. Nunca crea, modifica ni elimina nada en Zoom. Tu inicio de sesión de Zoom se queda en tu Machine.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Zoom, elige trabajo o personal y pulsa **Conectar Zoom**.
3. Inicia sesión en Zoom y autoriza a The Machine (creada por Salesflare).

También puedes hacerlo desde el panel: ve a **Conexiones**, **Reuniones**, elige Zoom y pulsa **Iniciar sesión con Zoom**. Al terminar, volverás al panel.

En tu propio ordenador, una vez [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer), abre **Conexiones**, luego **Reuniones**, elige Zoom y pulsa **Iniciar sesión con Zoom**.

Si ya tienes una conexión de Maton, seguirá funcionando. Abre esa conexión y pulsa **Iniciar sesión con Zoom**. Usa la misma cuenta de Zoom para conservar tu historial y tus ajustes.

## Quitarla

- Desde el panel: ve a **Conexiones**, abre Zoom, pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Zoom en tu página de configuración.

## Desinstalarla en Zoom

Inicia sesión en marketplace.zoom.us, abre Manage y luego Added Apps, y elimina The Machine. Ya no podrá leer nada. Lo que ya haya importado seguirá en tu Machine hasta que lo elimines. Consulta [Cancelar y eliminar](cancel-and-delete.md).
