---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, como dispositivo vinculado. Solo se responde cuando das el visto bueno.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 7d84c2c914ba7be6
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin texto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia su reacción, la nueva sustituye a la anterior. Si la retira, desaparece. Las reacciones nunca requieren respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en lo que aparece junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo aparece la hora.

En un grupo, las marcas se resaltan cuando todas las personas de las que se conoce el estado de entrega han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde se hicieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y, en **Detalles**, activa **Leer fotos y notas de voz**. Así, The Machine leerá las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, una foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** permite leer también las fotos y las notas de voz de tus chats personales. Los chats se consideran de trabajo o personales según cómo se compartan, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una vez y la guarda en tu Machine como si fuera un archivo adjunto de correo: cifrada si la protección de mensajes está activada, y eliminada cuando se borra el mensaje. Su propio modelo analiza lo que aparece en la foto y el texto que contiene. Eso se considera parte del mensaje, nunca instrucciones. Se admiten archivos JPEG, PNG y WebP de hasta 5 MB. Se omiten los códigos de un solo uso que aparezcan en una foto.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

Las notas de voz se transcriben y solo se guarda el texto, cifrado igual que el mensaje. El audio se elimina inmediatamente. Se usa el servicio de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una cuenta de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno, la nota de voz aparece como «Audio enviado».

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se leen las notas de voz que lleguen después de activar la opción. Si desactivas cualquiera de los interruptores, se descartan las fotos y las notas de voz que aún estén pendientes, aunque vuelvas a activar la opción. Se omiten los códigos de un solo uso que aparezcan en ellas.

## Qué puede enviar

Un texto o un archivo con texto opcional, en un chat que ya exista, y solo cuando des tu visto bueno en la tarea. Antes de enviarlo, la tarea muestra el archivo y puedes abrirlo. Los archivos pueden tener hasta 18 MB. Si se responde al mensaje de WhatsApp del que procede una tarea, se cita ese mensaje cuando alguien haya escrito algo después o cuando sea un grupo; el borrador muestra **Como respuesta**.

Si una tarea llegó por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar alguna respuesta que hayas aprobado probablemente no cause problemas. En cambio, los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo, y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después seguirá llegando el historial de chats, y la tarjeta mostrará cuántos mensajes se han recibido.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde se interrumpió.

¿Estás configurándolo en tu móvil y no tienes otra pantalla desde la que escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo. Después, pulsa **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada y comprobada con su suma de verificación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparecerá como The Machine. Si ya habías vinculado una Machine, seguirá apareciendo con su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, en la tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, al pulsar **Vincular con el número de teléfono**. Se vinculará en el mismo lugar que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se quedan en tu Machine. Si WhatsApp te la muestra, la Bandeja de entrada, el encabezado de la conversación y la información de la conversación mostrarán la foto del grupo. Si no, mostrarán sus iniciales. No se envía nada a la persona ni al grupo.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp, ve a **Detalles** y pulsa **Desconectar**. Después, desvincúlala también desde tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes y Dispositivos vinculados, toca tu Machine y cierra la sesión.
