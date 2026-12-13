---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 879c96712559122b
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin descripción aparecen como lo que son, por ejemplo, «Foto», junto con su icono. Los avisos de WhatsApp, como el aviso de cifrado o el de alguien que se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye a la anterior. Si la retira, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en las marcas junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si no se conoce el estado, solo aparece la hora.

En un grupo, las marcas se resaltan cuando todas las personas de las que se conoce el estado de entrega han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde se hicieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la has hecho tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, una pregunta hablada.

**También en chats personales** permite leer también las de tus chats personales. Los chats se consideran de trabajo o personales según cómo se compartan, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una vez y la guarda en tu Machine como si fuera un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando desaparece su mensaje. Su propio modelo lee lo que aparece en la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído desaparecen junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

Las notas de voz se transcriben y solo se conserva el texto, cifrado igual que el mensaje. El audio se elimina justo después. Se usa el servicio de voz a texto que ya tenga tu conexión de IA: una clave de OpenAI o un inicio de sesión de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno, la nota de voz aparece como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se leen las que recibes después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activarlo. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con una descripción opcional, a un chat que ya exista. Antes de enviar desde una tarea, puedes abrir el archivo del borrador.

Si escribes en la conversación, el mensaje se envía sin citar otro. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. En ese caso, el borrador indica **Como respuesta**.

En la Bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar mensajes mientras tu Machine lee los nuevos. La hora de la respuesta aparece cuando WhatsApp confirma que se ha enviado.

Si una tarea te ha llegado por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado tiene muy pocas probabilidades de causar problemas. En cambio, los envíos masivos o automatizados pueden hacer que bloqueen la cuenta.

Pasa el cursor por un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Elige otra vez el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectar WhatsApp

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando tu historial de chats y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla donde escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y luego **Vincular con el número de teléfono**. Introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados aparecerá como The Machine. Si ya habías vinculado una Machine, seguirá apareciendo con el nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta indicará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para recibir un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto de un grupo si WhatsApp te la facilita. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a las personas que no tiene guardadas, verás sus iniciales hasta que guarde tu número. Mientras sigáis hablando, la foto se vuelve a buscar cada pocos días.

## Quitar WhatsApp

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre WhatsApp en **Conexiones**, ve a **Detalles** y pulsa **Desconectar**. Después, desvincúlalo también en tu móvil.

## Desvincular WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, toca tu Machine y cierra la sesión.
