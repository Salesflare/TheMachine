---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 91091da39132d38c
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz o los archivos sin texto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si se cambia una reacción, sustituye a la anterior; si se retira, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en las marcas junto a la hora de tus mensajes. Una marca gris significa que se ha enviado, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído.

En un grupo, las marcas se resaltan cuando todos los participantes de los que se tiene confirmación de lectura han leído el mensaje. Si no hay confirmación de lectura, las marcas siguen en gris. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde se hicieron, como en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** permite leer también las fotos y notas de voz de tus chats personales. Un chat se considera de trabajo o personal según cómo se comparta, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada si la protección de mensajes está activada y eliminada cuando se borra su mensaje. Su propio modelo lee lo que aparece en la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. Se admiten JPEG, PNG y WebP de hasta 5 MB. Si la foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben y solo se conserva el texto, cifrado igual que el mensaje. El audio se elimina justo después. Se usa la conversión de voz a texto que ya tienes con tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se leen las que lleguen después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, aunque vuelvas a activar la opción. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Un texto o un archivo con un texto opcional, a un chat que ya exista, y solo cuando lo apruebes en la tarea. Antes de enviarlo, la tarea muestra el archivo para que puedas abrirlo. Los archivos pueden ocupar hasta 18 MB. Si respondes a un mensaje de WhatsApp del que salió una tarea, se cita ese mensaje cuando después se haya dicho algo más o cuando sea de un grupo. El borrador indica **Como respuesta**.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado tiene muy pocas probabilidades de causar problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular dispositivo y escanea el código QR.
4. En menos de un minuto, WhatsApp aparecerá como conectado. Después, seguirá llegando tu historial de chats y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu teléfono y no tienes otra pantalla desde la que escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular dispositivo y, después, **Vincular con número de teléfono**. Introduce el código.

O ejecuta `assistant connect whatsapp` y escanea el código que aparece en el terminal. La primera vez, se ofrece instalar el conector de WhatsApp, una versión fijada y comprobada con su suma de verificación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, en su tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con número de teléfono**. Se vinculará en el mismo sitio que antes, así que tus chats se conservarán. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Al cabo de un minuto, pulsa **Reintentar** para obtener un código nuevo.

## Imágenes

La sincronización de WhatsApp busca imágenes de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las imágenes se guardan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la imagen de un grupo si WhatsApp te permite verla. De lo contrario, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

## Quitarla

- En una Machine alojada: pulsa **Quitar** junto a ella en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, WhatsApp y **Detalles**. Luego pulsa **Desconectar**. Después, desvincúlala también desde tu teléfono.

## Desvincularla en WhatsApp

En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, toca tu Machine y cierra la sesión.
