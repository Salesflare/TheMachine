---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c08fc559f5da2b4a
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo los de varios años. Tu Machine lo conserva todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz o los archivos sin descripción aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye a la anterior. Si la retira, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en lo que aparece junto a la hora de tus mensajes. Una marca de verificación gris significa que se ha enviado, dos marcas grises que se ha entregado y dos marcas resaltadas que se ha leído. Si se desconoce el estado, solo aparece la hora.

Cuando mencionan a alguien en un grupo, el mensaje muestra «@» y su nombre, igual que en WhatsApp, y enlaza a su página si The Machine sabe quién es. Si no tienes su nombre guardado, aparece su número.

En un grupo, las marcas se resaltan cuando todas las personas cuyo acuse de lectura se conoce han leído el mensaje. Abrir la conversación aquí no envía un acuse de lectura.

Las llamadas aparecen en el chat donde se hicieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y, después, **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las fotos y notas de voz de tus chats personales. Un chat se considera de trabajo o personal según cómo se comparta, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la conserva en tu Machine como si fuera un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se borra su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. Se admiten JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se han leído desaparecen junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

Las notas de voz se transcriben y solo se conserva el texto, cifrado igual que el mensaje. El audio se elimina inmediatamente. Se usa la función de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una sesión de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

Se admiten notas de hasta 10 minutos y 3 MB, con un límite de 200 al día, y solo las que lleguen después de que actives la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, aunque vuelvas a activar la opción. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con una descripción opcional, a un chat existente. Antes de enviar un archivo desde una tarea, puedes abrirlo desde el borrador.

Cuando escribes en la conversación, tu mensaje se envía sin cita. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. En ese caso, el borrador indica **Como respuesta**.

En la Bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee mensajes nuevos. La respuesta muestra la hora en cuanto WhatsApp confirma el envío.

Si te llega una tarea por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Es muy poco probable que leer y enviar de vez en cuando una respuesta que hayas aprobado cause problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Vuelve a elegir el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y después **Chat**. Selecciona WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando tu historial de chats y la tarjeta contará los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones** y después **Chat**. Selecciona WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular dispositivo, pulsa **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se ofrecerá instalar el conector de WhatsApp, una versión fijada y comprobada con su suma de verificación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, conservará el nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, en su tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Pulsa **Reintentar** un minuto más tarde para obtener un código nuevo.

## Imágenes

La sincronización de WhatsApp busca imágenes de las personas de tu Graph y de los grupos activos, hasta un máximo de 50 al día en total. Las imágenes se guardan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la imagen de un grupo si WhatsApp te la proporciona. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su imagen a las personas que no tiene guardadas, verás sus iniciales hasta que guarde tu número. Mientras sigas hablando con esa persona, su imagen se volverá a buscar cada pocos días.

## Eliminarlo

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvincula y elimina los datos que había guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y ve a **Detalles**. Después, pulsa **Desconectar**. A continuación, desvincúlalo también en tu móvil.

## Desvincularlo en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
