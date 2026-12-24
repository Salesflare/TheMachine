---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2f3cdf02f348a5c3
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Cuando lo conectas, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin pie de foto aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos propios de WhatsApp, como el aviso de cifrado o que alguien se una a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en la esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia su reacción, sustituye a la anterior; si la quita, desaparece. Las reacciones no necesitan respuesta ni se convierten en tareas.

En la bandeja de entrada y en la ventana de respuesta, fíjate junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si no se conoce el estado, solo aparece la hora.

Cuando se menciona a alguien en un grupo, el mensaje muestra «@» y su nombre, igual que en WhatsApp, y enlaza a su página si The Machine sabe quién es. Si no tiene un nombre guardado, aparece su número.

En un grupo, las marcas se resaltan cuando todos los miembros de los que se conoce el estado de entrega han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde se hicieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas no se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

La función está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las fotos y notas de voz de tus chats personales. El tipo de chat depende de cómo se comparte, así que un chat con tu familia seguirá siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine como si fuera un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se borra el mensaje. Su propio modelo lee lo que aparece en la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. Admite JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben: el mensaje muestra su duración, **Transcripción** y lo que se dijo. Solo se guarda el texto, cifrado como el mensaje. El audio se elimina enseguida. Se usa la conversión de voz a texto que ya tengas con tu conexión de IA: una clave de OpenAI o un inicio de sesión de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

Con IA incluida, tus notas de voz se envían a Microsoft Azure OpenAI para transcribirlas, igual que el texto de tus mensajes. Cuentan para el uso mensual, hasta un cuarto del total. Las solicitudes también se pueden procesar fuera de la UE.

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un máximo de 200 al día. Solo se procesan las que recibas después de activar la función. Si desactivas cualquiera de los dos controles, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activarlo. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con un pie de foto opcional, a un chat existente. Antes de enviar desde una tarea, puedes abrir el archivo del borrador.

Cuando escribes en la conversación, tu mensaje se envía sin citar otro. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. En ese caso, el borrador muestra **Como respuesta**.

En la bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar la respuesta mientras tu Machine lee mensajes nuevos. La hora aparece cuando WhatsApp confirma que se ha enviado.

Para mencionar a alguien en un grupo, escribe **@** y selecciónalo en la lista de miembros, o sigue escribiendo para filtrar la lista. Usa las teclas de flecha y Enter o Tab, o toca un nombre. El nombre queda resaltado en el mensaje y la tecla de retroceso lo elimina por completo. Al enviar el mensaje, la persona recibe una mención real, como si la hubieras hecho desde el teléfono. Cuando The Machine redacta una tarea, menciona a los miembros de la misma forma.

La lista muestra los miembros del grupo que WhatsApp incluye en tu Machine. Si dos miembros tienen el mismo nombre, no aparece ninguno. Las menciones en el pie de foto de un archivo se envían como texto normal.

Si una tarea llegó por correo, pero hablas con esa persona por WhatsApp, dilo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Es muy poco probable que leer mensajes y enviar alguna respuesta que hayas aprobado cause problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Pasa el cursor por un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Elige otra vez el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo. Escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. El historial de chats seguirá cargándose después, y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde se quedó.

¿Estás configurándolo en tu teléfono y no tienes otra pantalla desde la que escanear? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador, abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo, luego **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparecerá como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, la tarjeta mostrará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo lugar que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos

La sincronización de WhatsApp busca fotos de las personas de tu Graph y de los grupos activos, hasta un máximo total de 50 al día. Las fotos se quedan en tu Machine. La bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto del grupo si WhatsApp te la facilita. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a quienes no tiene guardados, verás sus iniciales hasta que guarde tu número. Mientras sigáis chateando, la foto se volverá a buscar cada pocos días.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que había guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, WhatsApp y **Detalles**. Luego pulsa **Desconectar**. Después, desvincúlala también desde tu teléfono.

## Desvincularla en WhatsApp

En tu teléfono, abre WhatsApp, ve a Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
