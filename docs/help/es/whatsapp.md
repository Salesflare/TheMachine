---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, que se leen como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fbbc0ddf84e377ba
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin texto se muestran tal cual, por ejemplo, como «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que responden, igual que en WhatsApp. Tócalo para ver quién reaccionó y con qué. Si alguien cambia una reacción, la nueva sustituye a la anterior. Si la retira, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

## Leer fotos y notas de voz

Está desactivado hasta que lo actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las de tus chats personales. Los chats se consideran de trabajo o personales según cómo se compartan, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada si la protección de mensajes está activada, y eliminada cuando se borra el mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso se considera parte del mensaje, nunca instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si la foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben y solo se conserva el texto, cifrado como el mensaje. El audio se elimina al momento. Se usa la función de voz a texto que ya tenga tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz se queda como «Audio enviado».

Hasta 10 minutos y 3 MB, 200 al día, y solo notas de voz que lleguen después de activarlo. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, aunque vuelvas a activarlo. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Un texto o un archivo con un texto opcional, en un chat que ya exista, y solo después de que lo apruebes en la tarea. Antes de enviarlo, la tarea muestra el archivo y puedes abrirlo. El archivo puede ocupar hasta 18 MB. Si respondes al mensaje de WhatsApp del que procede una tarea, se cita ese mensaje cuando alguien haya escrito algo después o cuando sea un grupo. El borrador indica **Como respuesta**.

Si una tarea te llegó por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Es muy poco probable que leer los mensajes y enviar de vez en cuando una respuesta que hayas aprobado cause problemas. El envío masivo o automatizado puede provocar que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre **Ajustes** en WhatsApp, luego **Dispositivos vinculados** y **Vincular un dispositivo**, y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después se seguirá importando el historial de chats, y la tarjeta indicará cuántos mensajes quedan mientras tanto.
   Si tarda demasiado en conectarse, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, escribe tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, escribe tu número de móvil con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre **Ajustes** en WhatsApp, luego **Dispositivos vinculados**, **Vincular un dispositivo** y **Vincular con el número de teléfono**, e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada cuyo checksum se ha comprobado ([fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparecerá como The Machine. Si ya habías vinculado una Machine, conservará allí el nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, en su tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: escribe tu número y luego el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que tus chats se conservarán. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso en la configuración. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

The Machine pide a WhatsApp las fotos de perfil de las personas de tu Graph que no tienen una, con un máximo de 50 al día, a través de la sincronización que mantiene WhatsApp al día. No se les envía nada. Si alguien oculta su foto, seguirá sin aparecerte.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvincula y elimina todo lo que había guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, luego WhatsApp y **Detalles**, y pulsa **Desconectar**. Después, desvincúlala también desde tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre WhatsApp, luego **Ajustes** y **Dispositivos vinculados**. Toca tu Machine y cierra la sesión.
