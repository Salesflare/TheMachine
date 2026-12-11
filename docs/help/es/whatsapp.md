---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 666d8f17b34cd80f
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin título aparecen identificados, por ejemplo, como «Foto», con su icono. Los avisos de WhatsApp, como el aviso sobre el cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que responden, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye a la anterior; si la quita, desaparece. Las reacciones no necesitan respuesta y nunca se convierten en tareas.

En la bandeja de entrada y en la ventana de respuesta, fíjate en las marcas junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora.

En un grupo, las marcas se resaltan cuando todos los participantes cuyo estado se conoce han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde tuvieron lugar, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y las notas de voz de tus chats de trabajo, como un recibo, una captura de pantalla, una foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las fotos y notas de voz de tus chats personales. Los chats se clasifican como de trabajo o personales según la configuración para compartir, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine, como si fuera un archivo adjunto de un correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se borra el mensaje. Su propio modelo lee lo que aparece en la foto y el texto que contiene. Se considera parte del mensaje, nunca instrucciones. Se admiten JPEG, PNG y WebP de hasta 5 MB. Se omiten los códigos de un solo uso que aparezcan en una foto.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben y solo se conserva el texto, cifrado igual que el mensaje. El audio se elimina inmediatamente. Se usa la conversión de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una cuenta de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, las notas de voz se muestran como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un máximo de 200 al día. Solo se leen las notas que recibas después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activar la opción. También se omiten los códigos de un solo uso que aparezcan en ellas.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con un título opcional, a un chat existente. Antes de enviar algo desde una tarea, puedes abrir el archivo desde el borrador.

Si escribes en la conversación, tu mensaje se envía sin citar otro mensaje. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en ese mismo chat desde entonces. En ese caso, el borrador indica **Como respuesta**.

En la bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee mensajes nuevos. La hora de envío aparece cuando WhatsApp lo confirma.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar alguna respuesta que hayas aprobado probablemente no cause problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Conectar

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando el historial de tus chats y la tarjeta mostrará cuántos mensajes se han recibido.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla desde la que escanear el código? Abre **¿En tu teléfono? Vincula con un código**, escribe tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, escribe tu número de móvil con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo, pulsa **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparecerá como The Machine. Si ya habías vinculado una Machine, seguirá apareciendo con su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, la tarjeta indicará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: escribe tu número de móvil y el código que aparece en WhatsApp, en Dispositivos vinculados, al elegir **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Un minuto después, pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto del grupo si WhatsApp te permite verla. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y borrará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre WhatsApp en **Conexiones**, pulsa **Detalles** y luego **Desconectar**. Después, desvincúlalo también desde tu móvil.

## Desvincular en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, toca tu Machine y cierra la sesión.
