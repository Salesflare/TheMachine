---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos desde un dispositivo vinculado. Solo se envían respuestas cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: bf29edf282ea292c
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. La Machine lo guarda todo, y solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin texto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

## Leer fotos y notas de voz

La opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que la Machine lea las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las que se envían en tus chats personales. Los chats se consideran de trabajo o personales según cómo se comparten, así que un chat con tu familia sigue siendo personal.

La Machine descarga cada foto una sola vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada si la protección de mensajes está activada, y eliminada cuando se borra su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

La nota de voz se transcribe y solo se guarda el texto, cifrado como el mensaje. El audio se elimina enseguida. Se usa el servicio de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno, la nota de voz aparece como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se procesan las que lleguen después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activarlo. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Un texto o un archivo con un pie de foto opcional a un chat que ya exista, solo después de que lo apruebes en la tarea. Antes de enviarlo, la tarea muestra el archivo y puedes abrirlo. El archivo puede pesar hasta 18 MB. Al responder al mensaje de WhatsApp que originó una tarea, se cita ese mensaje si alguien escribió después o si es un grupo. El borrador indica **Como respuesta**.

Si una tarea te llega por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. La Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado es muy poco probable que cause problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre Ajustes en WhatsApp, ve a Dispositivos vinculados, pulsa Vincular un dispositivo y escanea el código QR.
4. En menos de un minuto, WhatsApp aparecerá como conectado. El historial de chats seguirá llegando después, y la tarjeta contará los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Lo estás configurando en el teléfono y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre Ajustes en WhatsApp, ve a Dispositivos vinculados, pulsa Vincular un dispositivo, luego **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada cuya suma de verificación se ha comprobado ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, conservará el nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta mostrará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio de antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, la configuración te avisará. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

La Machine solicita a WhatsApp las fotos de perfil de las personas de tu Graph que no tienen una, hasta un máximo de 50 al día, mediante la sincronización que mantiene WhatsApp al día. No se les envía nada. Si alguien oculta su foto, seguirá sin aparecerte.

## Quitarla

- En una Machine alojada: pulsa **Quitar** junto a ella en la página de configuración. Tu Machine se desvincula y borra lo que había guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y pulsa **Detalles**. Luego pulsa **Desconectar**. Después, desvincúlala también en tu teléfono.

## Desvincularla en WhatsApp

En tu teléfono, abre Ajustes en WhatsApp, ve a Dispositivos vinculados, toca tu Machine y cierra la sesión.
