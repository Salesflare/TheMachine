---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 31b7e030be9a38ba
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo los de varios años. Tu Machine lo conserva todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Empieza como **Personal**. Elige **Trabajo** y añade tu empresa si usas un teléfono para trabajar. Consulta [Trabajo o personal](connections.md#work-or-personal).

Las fotos, los mensajes de voz y los archivos sin descripción aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o el de alguien que se une a un grupo, no tienen texto y se omiten.

Una foto o un vídeo enviado en HD cuenta como un solo mensaje, igual que en WhatsApp, y la foto se muestra en su versión nítida. Es posible que una foto antigua en HD aparezca dos veces. Cuando ambas hayan aparecido en pantalla, la próxima vez que abras el chat se mostrarán como una sola.

Los chats aparecen con su nombre. Si WhatsApp averigua más tarde el nombre de un grupo, también se lo asigna a los mensajes antiguos. Los grupos sin nombre aparecen como «Grupo de WhatsApp», con algunos de sus miembros, y las personas que no tengas guardadas aparecen con su número.

Los votos de una encuesta aparecen como «Votó:», con la opción elegida y la pregunta. Si tu Machine no puede leer la opción, el voto no aparece en tus listas. Los votos nunca requieren una respuesta ni se convierten en tareas.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién reaccionó y con qué. Si alguien cambia su reacción, la nueva sustituye a la anterior; si la retira, desaparece. Las reacciones nunca requieren una respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en las marcas junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora.

Cuando mencionan a alguien en un grupo, el mensaje muestra «@» y su nombre, igual que en WhatsApp, y enlaza a su página si The Machine sabe quién es. Si no tienes guardado su nombre, aparece su número.

En un grupo, las marcas se resaltan cuando todas las personas cuyo estado de lectura se conoce han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde tuvieron lugar, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, una pregunta hablada.

**También en chats personales** permite leer también las fotos y notas de voz de tus chats personales. Los chats se clasifican como de trabajo o personales según la forma en que se comparten, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la conserva en tu Machine como un archivo adjunto de correo: cifrada cuando está activada la protección de mensajes y eliminada cuando desaparece su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. Se admiten JPEG, PNG y WebP de hasta 5 MB. Se omiten los códigos de un solo uso que aparecen en las fotos.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído desaparecen junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

Las notas de voz se transcriben: el mensaje muestra su duración, **Transcripción** y lo que se ha dicho. Solo se conserva el texto, cifrado como el mensaje. El audio se elimina inmediatamente. Se usa la función de transcripción de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

Si The Machine deja de usar OpenClaw, se encarga de transcribirla el modelo de voz a texto que hayas configurado. Si no tienes ninguno, tu Machine la transcribe por sí misma y la grabación no sale de ella.

Con la IA incluida, tus notas de voz se envían a Microsoft Azure OpenAI para transcribirlas, igual que el texto de tus mensajes. Cuentan para el uso mensual, hasta un cuarto del total. Las solicitudes también pueden procesarse fuera de la UE.

El límite es de 10 minutos y 3 MB, y 200 notas al día. Solo se procesan las notas de voz que lleguen después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que sigan pendientes, aunque vuelvas a activarla. Se omiten los códigos de un solo uso que aparezcan en ellas.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con una descripción opcional, a un chat existente. Antes de enviar desde una tarea, puedes abrir el archivo desde el borrador.

Si escribes en la conversación, tu mensaje se envía sin citar otro. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. En ese caso, el borrador indica **Como respuesta**.

En la Bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee los mensajes nuevos. La respuesta muestra la hora cuando WhatsApp confirma que se ha enviado.

Para mencionar a alguien en un grupo, escribe **@** y selecciónalo en la lista de miembros del grupo, o sigue escribiendo para filtrar la lista. Usa las teclas de flecha y Enter o Tab, o toca un nombre. El nombre se resalta en el mensaje y la tecla de retroceso lo elimina por completo. Al enviar el mensaje, esa persona recibe una mención real, como si la hubieras hecho desde tu teléfono. Cuando The Machine redacta un borrador, menciona a los miembros de la misma forma.

La lista muestra los miembros del grupo que WhatsApp incluye en tu Machine. Si dos miembros tienen el mismo nombre, no aparece ninguno. Las menciones en las descripciones de los archivos se envían como texto normal.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, indícalo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado tiene muy pocas probabilidades de causar problemas; el envío masivo o automático puede hacer que bloqueen una cuenta.

Pasa el cursor sobre un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Elige otra vez el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectar WhatsApp

En una Machine alojada:

1. En el panel, abre **Conexiones** y luego **Chat**. Selecciona WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre WhatsApp, entra en Ajustes y luego en Dispositivos vinculados. Pulsa Vincular un dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, el historial de chats seguirá llegando y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde lo dejaste.

¿Estás configurándolo desde tu teléfono y no tienes otra pantalla donde escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones** y luego **Chat**. Selecciona WhatsApp, introduce tu número de teléfono con el código de país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre WhatsApp, entra en Ajustes y luego en Dispositivos vinculados. Pulsa Vincular un dispositivo y luego **Vincular con el número de teléfono**. Introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fija cuya suma de comprobación se ha verificado ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta indica **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, al pulsar **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se quedan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto de un grupo si WhatsApp te la proporciona. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a las personas que no tiene guardadas, verás sus iniciales hasta que guarde tu número. Mientras sigáis chateando, su foto se vuelve a buscar cada pocos días.

## Quitar WhatsApp

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: ve a **Conexiones**, abre WhatsApp y selecciona **Detalles**. Luego, pulsa **Desconectar**. Los chats que tu Machine haya conservado seguirán ahí hasta que elijas **Desconectar y eliminar sus datos** o [Eliminar datos](connections.md#remove-one). Después, desvincula WhatsApp también en tu teléfono.

## Desvincular WhatsApp

En tu teléfono, abre WhatsApp, entra en Ajustes y luego en Dispositivos vinculados. Toca tu Machine y cierra la sesión.
