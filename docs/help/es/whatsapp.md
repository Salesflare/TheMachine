---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, como dispositivo vinculado. Solo responde cuando lo apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2884836e7a6b62c0
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo los de varios años. Tu Machine lo guarda todo, y solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin texto se muestran como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o el de alguien que se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién reaccionó y con qué. Si alguien cambia una reacción, sustituye la anterior. Si la quita, desaparece. Las reacciones no necesitan respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en las marcas que aparecen junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora.

En un grupo, las marcas se resaltan cuando todas las personas de las que se conoce el estado de entrega han leído el mensaje. Abrir aquí la conversación no envía una confirmación de lectura.

Las llamadas aparecen en el chat en el que ocurrieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas no se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta función está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, una foto de una carta o un formulario, una pregunta hablada.

**También en chats personales** hace que también lea las fotos y notas de voz de tus chats personales. Los chats se consideran de trabajo o personales según cómo se comparten, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada cuando está activada la protección de mensajes y eliminada cuando se borra el mensaje. Su propio modelo lee lo que aparece en la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben y solo se conserva el texto, cifrado como el mensaje. El audio se elimina inmediatamente. Para transcribirlo se usa la conexión de IA que ya tengas para convertir voz en texto: una clave de OpenAI o una cuenta de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz se muestra como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se procesan las que lleguen después de activar la función. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que sigan pendientes, aunque vuelvas a activarlo. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con un texto opcional, a un chat que ya exista. Antes de enviar desde una tarea, puedes abrir el archivo del borrador.

Si escribes en la conversación, tu mensaje se envía sin citar otro. El borrador de una tarea cita el mensaje original solo si alguien más ha escrito en el mismo chat desde entonces. En ese caso, el borrador indica **Como respuesta**.

En la Bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee mensajes nuevos. La hora de envío aparece cuando WhatsApp lo confirma.

Si una tarea te llegó por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado es muy poco probable que cause problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

Pasa el cursor por encima de un mensaje o manténlo pulsado para reaccionar desde tu WhatsApp vinculado. Elige el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectar

En una Machine alojada:

1. En el panel, abre **Conexiones** y luego **Chat**. Elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre Ajustes en WhatsApp, ve a Dispositivos vinculados, pulsa Vincular un dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después seguirá llegando el historial de chats, y su tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones** y luego **Chat**. Elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre Ajustes en WhatsApp, ve a Dispositivos vinculados, pulsa Vincular un dispositivo y luego **Vincular con el número de teléfono**. Introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Una Machine que ya estuviera vinculada conserva allí su nombre antiguo hasta que vuelvas a vincularla.

Si WhatsApp desconecta tu Machine, su tarjeta indicará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos

La sincronización de WhatsApp busca fotos de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto de un grupo si WhatsApp te la proporciona. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y luego **Detalles**. Pulsa **Desconectar**. Después, desvincúlala también desde tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre Ajustes en WhatsApp, ve a Dispositivos vinculados, toca tu Machine y cierra sesión.
