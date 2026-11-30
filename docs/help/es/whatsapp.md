---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fe885fc79f89424e
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo conserva todo, y solo los mensajes de los últimos 7 días se convierten en tareas.

Las fotos, los mensajes de voz y los archivos sin texto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y pulsa **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las fotos y notas de voz de tus chats personales. Los chats se consideran de trabajo o personales según cómo se compartan, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la conserva en tu Machine como un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se elimina el mensaje. El modelo propio de The Machine lee lo que aparece en la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si aparece un código de un solo uso en una foto, se omite.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

La nota de voz se transcribe y solo se conserva el texto, cifrado como el mensaje. El audio se elimina justo después. Se usa la opción de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

Se admiten notas de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se procesan las notas de voz que recibas después de activar esta opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que estén pendientes, aunque vuelvas a activarla. Si aparece un código de un solo uso en una nota, se omite.

## Qué puede enviar

Un texto o un archivo con un texto opcional, en un chat que ya exista, y solo después de que lo apruebes en la tarea. Antes de enviar, la tarea muestra el archivo para que puedas abrirlo. El archivo puede pesar hasta 18 MB. Si respondes al mensaje de WhatsApp del que procede una tarea, se cita ese mensaje cuando alguien haya escrito después o cuando sea en un grupo. El borrador indica **Como respuesta**.

Si una tarea te llega por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacer esto. Leer mensajes y enviar alguna respuesta que hayas aprobado es muy poco probable que cause problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y escanea el código QR.
4. En menos de un minuto, WhatsApp aparecerá como conectado. Después se seguirá cargando el historial de chats, y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla desde la que escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, selecciona WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y luego **Vincular con el número de teléfono**, e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, te ofrece instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, allí conservará su nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, en la tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y luego el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo lugar que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para recibir un código nuevo.

## Fotos de perfil

The Machine pide a WhatsApp las fotos de perfil de las personas de tu Graph que no tienen una, con un límite de 50 al día, mediante la sincronización que mantiene WhatsApp al día. No se les envía nada. Si alguien oculta su foto, seguirá sin aparecerte.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya conservado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y ve a **Detalles**. Luego pulsa **Desconectar**. Después, desvincúlala también en tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
