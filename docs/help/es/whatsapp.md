---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f2f0ede5e9f022d6
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Cuando lo conectas, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz o los archivos sin descripción aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye la anterior. Si la retira, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

En la bandeja de entrada y en la ventana de respuesta, mira junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo aparece la hora.

Cuando se menciona a alguien en un grupo, el mensaje muestra «@» y su nombre, igual que en WhatsApp, y enlaza a su página si The Machine sabe quién es. Si no tiene un nombre guardado, aparece su número.

En un grupo, las marcas se resaltan cuando todos los miembros de los que se conoce el estado de lectura han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde tuvieron lugar, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la has hecho tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las de tus chats personales. Un chat se considera de trabajo o personal según cómo se comparta, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine como un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se borra su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso se considera parte del mensaje, nunca instrucciones. Se admiten JPEG, PNG y WebP de hasta 5 MB. Si la foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se han leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben: el mensaje muestra su duración, **Transcripción** y lo que se ha dicho. Solo se guarda el texto, cifrado como el mensaje. El audio se elimina enseguida. Se usa el servicio de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una cuenta de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguno de estos servicios, la nota de voz aparece como «Audio enviado».

Con la IA incluida, tus notas de voz se envían a Microsoft Azure OpenAI para transcribirlas, igual que el texto de tus mensajes. Se incluyen en el uso mensual, hasta un cuarto del total. Las solicitudes también pueden procesarse fuera de la UE.

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un límite de 200 al día. Solo se procesan las que lleguen después de que actives la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activarla. Si alguna contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con una descripción opcional, a un chat que ya exista. Antes de enviar desde una tarea, puedes abrir el archivo desde el borrador.

Si escribes en la conversación, el mensaje se envía sin citar otro. El borrador de una tarea solo cita el mensaje original si otra persona ha escrito en el mismo chat desde entonces. En ese caso, el borrador muestra **Como respuesta**.

En la bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee los mensajes nuevos. La respuesta muestra la hora cuando WhatsApp confirma el envío.

Para mencionar a alguien en un grupo, escribe **@** y selecciónalo en la lista de miembros, o sigue escribiendo para filtrar la lista. Usa las flechas y las teclas Intro o Tabulador, o toca un nombre. El nombre aparece resaltado en el mensaje; pulsa Retroceso para eliminarlo entero. Al enviar el mensaje, esa persona recibe una mención de verdad, como si la hubieras hecho desde tu móvil. Si The Machine redacta una tarea, menciona a los miembros del mismo modo.

La lista muestra los miembros del grupo que WhatsApp muestra en tu Machine. Si dos miembros tienen el mismo nombre, no aparece ninguno de los dos. Las menciones en la descripción de un archivo se envían como texto normal.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine encuentra el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacer esto. Leer mensajes y enviar de vez en cuando una respuesta que hayas aprobado tiene muy pocas probabilidades de causar problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Elige el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectar

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, entra en Ajustes, Dispositivos vinculados y Vincular un dispositivo. Escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después seguirá llegando el historial de chats, y la tarjeta mostrará cuántos mensajes faltan mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu móvil y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, escribe tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, escribe tu número de móvil con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, entra en Ajustes, Dispositivos vinculados y Vincular un dispositivo. Después, pulsa **Vincular con el número de teléfono** e introduce el código.

O ejecuta `assistant connect whatsapp` y escanea el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados aparecerá como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre anterior hasta que la vuelvas a vincular.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta mostrará **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: escribe tu número y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para recibir un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un máximo total de 50 al día. Las fotos se guardan en tu Machine. La bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto de un grupo si WhatsApp te la facilita. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a las personas que no tiene guardadas, verás sus iniciales hasta que guarde tu número. Mientras sigáis chateando, se volverá a buscar su foto cada pocos días.

## Quitar la conexión

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y pulsa **Detalles**. Después, pulsa **Desconectar**. También tendrás que desvincularla desde tu móvil.

## Desvincular WhatsApp

En tu móvil, abre WhatsApp, entra en Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
