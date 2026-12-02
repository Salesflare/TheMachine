---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: ea1b918ba5a97a62
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo conserva todo, pero solo los mensajes de los últimos 7 días se convierten en tareas.

Una foto, un mensaje de voz o un archivo sin texto adjunto se muestra tal cual, por ejemplo, como «Foto», con su icono. Los avisos de WhatsApp, como el aviso sobre el cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

## Leer fotos y notas de voz

Esta función está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y, después, **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las de tus chats personales. Un chat se considera de trabajo o personal según cómo se comparta, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se borra su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Una nota de voz se transcribe y solo se conserva el texto, cifrado igual que el mensaje. El audio se elimina inmediatamente. Se usa el servicio de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno, la nota de voz se queda como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un máximo de 200 al día. Solo se procesan las notas de voz que lleguen después de activar la función. Si desactivas cualquiera de los interruptores, se descartan las fotos y notas de voz que sigan pendientes, incluso si vuelves a activarlo. Si una contiene un código de un solo uso, se omite.

## Qué puede enviar

Un texto o un archivo con un texto opcional, en un chat que ya exista, solo después de que lo apruebes en la tarea. Antes de enviarlo, la tarea muestra el archivo y puedes abrirlo. El archivo puede ocupar hasta 18 MB. Si una tarea responde a un mensaje de WhatsApp, se cita ese mensaje cuando se haya dicho algo más después o cuando sea en un grupo; el borrador indica **Como respuesta**.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Es muy poco probable que leer mensajes y enviar alguna respuesta que hayas aprobado ocasione problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y, después, **Chat**. Elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando tu historial de chats y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla desde la que escanear? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones** y, después, **Chat**. Elige WhatsApp, introduce tu número de móvil con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y, después, **Vincular con el número de teléfono**. Introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparecerá como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta mostrará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de móvil y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y volverá a iniciarse después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Pulsa **Reintentar** un minuto después para obtener un código nuevo.

## Fotos de perfil

The Machine pide a WhatsApp las fotos de perfil de las personas de tu Graph que no tienen una, con un máximo de 50 al día, mediante la sincronización que mantiene WhatsApp al día. No se les envía nada. Si alguien oculta su foto, seguirá sin aparecerte.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que había guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, WhatsApp y **Detalles**. Después, pulsa **Desconectar**. Desvincúlala también en tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
