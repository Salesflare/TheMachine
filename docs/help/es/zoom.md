---
title: Zoom
area: connections
summary: Los resúmenes y las transcripciones de AI Companion de las reuniones que organizas, además de tus notas de My Notes. Solo lee.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## Qué lee

El resumen de AI Companion de cada reunión de Zoom que organizas y, si Zoom tiene una, su transcripción: las de los últimos 7 días cuando conectas la cuenta y, después, las nuevas que vayan llegando. También lee tu nombre y tu correo de Zoom para saber de quién son las reuniones.

Para tener resúmenes, necesitas un plan de pago de Zoom, tener AI Companion activado durante la reunión y no usar cifrado de extremo a extremo.

En las reuniones que organiza otra persona, Zoom guarda tus notas con IA (My Notes) en tu propia cuenta de Zoom. Tu Machine las lee en las reuniones de Zoom que aparecen en tu calendario, aunque las organice otra empresa, una vez que tu inicio de sesión de Zoom permita leer My Notes.

Zoom también te envía un correo cuando las notas están listas. Si se confirma que el correo es realmente de Zoom y contiene el resumen, la reunión lo muestra hasta que llega la copia de Zoom. Si solo contiene un enlace, la reunión muestra **Notas en Zoom**, que abre las notas en Zoom.

## Qué hace con ellas

Cada resumen se asocia a la reunión correspondiente de tu calendario. Aparece en **Notas** y la transcripción, en **Transcripción**, con la etiqueta **De Zoom**, junto a cualquier contenido que hayas añadido. Tu Machine crea tareas a partir de los próximos pasos que te corresponden. No se envía nada hasta que lo envías.

## Qué puede hacer

Solo lee y solo tus propias reuniones. Nunca crea, modifica ni elimina nada en Zoom. Tu inicio de sesión de Zoom se queda en tu Machine.

## Cómo conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Zoom, elige cuenta de trabajo o personal y pulsa **Conectar Zoom**.
3. Inicia sesión en Zoom y autoriza a The Machine (creada por Salesflare).

También puedes hacerlo desde el panel: **Conexiones**, **Reuniones**, elige Zoom y pulsa **Inicia sesión con Zoom**. Al terminar, volverás al panel.

En tu propio ordenador, una vez que la Machine esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Reuniones**, elige Zoom y pulsa **Inicia sesión con Zoom**.

Si ya tienes una conexión de Maton, seguirá funcionando. Abre esa conexión y pulsa **Inicia sesión con Zoom**. Usa la misma cuenta de Zoom para conservar el historial y los ajustes.

## Cómo desconectarlo

- Desde el panel: ve a **Conexiones**, abre Zoom y pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Zoom en la página de configuración.

## Cómo desinstalarlo de Zoom

Inicia sesión en marketplace.zoom.us, abre Gestionar y luego Aplicaciones añadidas, y elimina The Machine. Ya no podrá leer nada. Lo que ya haya importado se conservará en tu Machine hasta que lo elimines. Consulta [Cancelar y eliminar](cancel-and-delete.md).
