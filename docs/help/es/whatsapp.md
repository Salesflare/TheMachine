---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a0c1871aa01c8062
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo conserva todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin pie de foto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que responden, como en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye a la anterior; si la retira, desaparece. Las reacciones nunca requieren una respuesta ni se convierten en tareas.

Las llamadas aparecen en el chat donde tuvieron lugar, como en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y toca **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, una foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** permite leerlas también en tus chats personales. Los chats se consideran de trabajo o personales según el uso compartido, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando desaparece el mensaje. Su propio modelo lee lo que aparece en la foto y el texto que contiene. Eso se considera parte del mensaje, nunca instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben y solo se conserva el texto, cifrado como el mensaje. El audio se elimina enseguida. Se usa el servicio de voz a texto que ya tenga tu conexión de IA: una clave de OpenAI o una cuenta de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno, la nota de voz aparece como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se procesan las que recibas después de activar la opción. Si desactivas cualquiera de los dos ajustes, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activarla. Si contienen un código de un solo uso, se omite.

## Qué puede enviar

Un texto o un archivo con un pie de foto opcional a un chat que ya exista, solo después de que lo apruebes en la tarea. Antes de enviarlo, la tarea muestra el archivo para que puedas abrirlo. El archivo puede ocupar hasta 18 MB. Si una tarea responde a un mensaje de WhatsApp, se cita ese mensaje cuando alguien ha escrito algo después o cuando es un grupo. El borrador muestra **Como respuesta**.

Si una tarea te llegó por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado tiene muy pocas probabilidades de causar problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo. Escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando tu historial de chats y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde se interrumpió.

¿Estás configurándolo en tu móvil y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo. Después, toca **Vincular con número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se ofrecerá instalar el conector de WhatsApp, una versión fijada cuya suma de comprobación se ha verificado ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados aparecerá como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, en su tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, al tocar **Vincular con número de teléfono**. Se vinculará en el mismo sitio que antes, así que tus chats se conservarán. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Pulsa **Reintentar** un minuto después para obtener un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto de un grupo si WhatsApp te permite verla. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

## Eliminar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y toca **Detalles**. Después, toca **Desconectar**. Desvincúlala también desde tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
