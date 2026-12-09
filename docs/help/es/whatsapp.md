---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 246ba1dfd860d644
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo los de hace años. Tu Machine lo conserva todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, notas de voz o archivos sin texto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye a la anterior; si la retira, desaparece. Las reacciones nunca necesitan una respuesta ni se convierten en tareas.

Las llamadas aparecen en el chat donde se hicieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Está desactivado hasta que lo actives. En **Conexiones**, abre WhatsApp y pulsa **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** permite leer también las de tus chats personales. Los chats se consideran de trabajo o personales según cómo se compartan, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine, como un archivo adjunto de correo: cifrada si la protección de mensajes está activada y eliminada cuando desaparece su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. Se admiten JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído desaparecen junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben y solo se conserva el texto, cifrado como el mensaje. El audio se elimina justo después. Se usa el servicio de voz a texto que ya tiene tu conexión de IA: una clave de OpenAI o un inicio de sesión de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno, la nota de voz se queda como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se procesan las notas que lleguen después de activar esta opción. Si desactivas cualquiera de los interruptores, se descartan las fotos y notas de voz que estén pendientes, aunque vuelvas a activarlo. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Un texto o un archivo con un texto opcional, en un chat que ya exista, solo después de que lo apruebes en la tarea. Antes de enviarlo, la tarea muestra el archivo y puedes abrirlo. El archivo puede ocupar hasta 18 MB. Si respondes al mensaje de WhatsApp del que procede una tarea, se cita ese mensaje cuando se haya escrito algo después o si es un grupo. El borrador indica **Como respuesta**.

Si una tarea te llegó por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacer esto. Leer mensajes y enviar alguna respuesta que hayas aprobado probablemente no te causará problemas. Los envíos masivos o automatizados pueden hacer que bloqueen tu cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y escanea el código QR.
4. En menos de un minuto, aparecerá como conectado. Después, seguirá llegando el historial de chats y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Lo estás configurando en tu teléfono y no tienes otra pantalla desde la que escanear? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo, luego **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada cuya suma de verificación se ha comprobado ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparecerá como The Machine. Si ya habías vinculado una Machine, seguirá apareciendo con su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta mostrará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que tus chats se conservarán. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Pulsa **Reintentar** un minuto después para obtener un código nuevo.

## Fotos

The Machine pide a WhatsApp las fotos de perfil de las personas de tu Graph que no tienen ninguna, hasta un máximo de 50 al día, mediante la sincronización que mantiene WhatsApp al día. No se les envía nada. Si alguien oculta su foto para ti, seguirá sin aparecer.

## Desconectarlo

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, WhatsApp y **Detalles**, y pulsa **Desconectar**. Después, desvincúlalo también en tu teléfono.

## Desvincularlo en WhatsApp

En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, toca tu Machine y cierra la sesión.
