---
title: Zoom
area: connections
summary: Resúmenes y transcripciones de AI Companion de las reuniones que organizas, y tus propias notas de Mis notas. Solo lee.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## Qué lee

El resumen de AI Companion de cada reunión de Zoom que organizas y su transcripción, si Zoom la tiene: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas que vayan llegando. También lee tu nombre y correo de Zoom para saber de quién son las reuniones.

Para tener resúmenes necesitas un plan de pago de Zoom, tener AI Companion activado durante la reunión y que no haya cifrado de extremo a extremo.

Si otra persona organiza una reunión, Zoom guarda tus notas de IA (Mis notas) en tu propia cuenta de Zoom. Tu Machine las lee en las reuniones de Zoom que aparecen en tu calendario, también si las organiza otra empresa, cuando el inicio de sesión de Zoom te permite leer Mis notas.

Zoom también te envía un correo cuando las notas están listas. Si se verifica que el correo es realmente de Zoom y contiene el resumen, la reunión lo muestra hasta que llega la copia de Zoom. Si solo incluye un enlace, la reunión muestra **Notas en Zoom**, que las abre en Zoom.

## Qué hace con ellas

Cada resumen se vincula con la reunión correspondiente de tu calendario. Aparece en **Notas** de esa reunión, y la transcripción en **Transcripción**, con la marca **De Zoom**, junto a lo que hayas añadido. Tu Machine crea tareas a partir de los próximos pasos que te corresponden. No se envía nada hasta que lo envíes.

## Qué puede hacer

Solo lee, y solo tus propias reuniones. Nunca crea, cambia ni elimina nada en Zoom. Tu inicio de sesión de Zoom permanece en tu Machine.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Zoom, elige trabajo o uso personal y pulsa **Conectar Zoom**.
3. Inicia sesión en Zoom y permite el acceso a The Machine (creada por Salesflare).

También puedes hacerlo desde el panel: **Conexiones**, **Reuniones**, elige Zoom y pulsa **Inicia sesión con Zoom**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Reuniones**, elige Zoom y pulsa **Inicia sesión con Zoom**.

Una conexión existente de Maton seguirá funcionando. Abre esa conexión y pulsa **Inicia sesión con Zoom**. Usa la misma cuenta de Zoom para conservar el historial y los ajustes.

## Quitarla

- En el panel: abre **Conexiones**, abre Zoom y pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a ella en tu página de configuración.

## Desinstalarla en Zoom

Inicia sesión en marketplace.zoom.us, abre Manage y luego Added Apps, y quita The Machine. Ya no podrá leer nada. Lo que ya haya importado permanecerá en tu Machine hasta que lo elimines. Consulta [Cancelar y eliminar](cancel-and-delete.md).
