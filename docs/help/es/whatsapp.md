---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c764b00eed020d94
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Al conectar WhatsApp, también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin texto muestran qué son, como «Foto», junto con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia su reacción, la nueva sustituye a la anterior. Si la quita, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

En la bandeja de entrada y en la ventana de respuesta, fíjate en lo que aparece junto a la hora de tus mensajes. Una marca gris significa que se ha enviado. Dos marcas grises significan que se ha entregado, y dos marcas resaltadas, que se ha leído. Si no se conoce el estado, solo aparece la hora.

Cuando mencionan a alguien en un grupo, el mensaje muestra «@» y su nombre, igual que en WhatsApp, y enlaza a su página si The Machine sabe quién es. Si no tiene un nombre guardado, aparece su número.

En un grupo, las marcas se resaltan cuando todos los participantes de los que se conoce el estado de lectura han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde se hicieron, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» para una llamada que hayas hecho. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp, toca **Detalles** y activa **Leer fotos y notas de voz**. Así, The Machine lee las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** permite leer también las fotos y notas de voz de tus chats personales. Un chat se considera de trabajo o personal según cómo esté configurado el uso compartido. Por eso, un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una sola vez y la guarda en tu Machine, como un archivo adjunto de correo: cifrada si la protección de mensajes está activada y eliminada cuando se elimina el mensaje. El modelo propio de The Machine lee lo que aparece en la foto y el texto que contiene. Se considera parte del mensaje, nunca instrucciones. Se admiten archivos JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla en grande.

Las notas de voz se transcriben: el mensaje muestra su duración, **Transcripción** y lo que se ha dicho. Solo se guarda el texto, cifrado como el mensaje. El audio se elimina inmediatamente después. Se usa el servicio de voz a texto que ya tengas en tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Sin ninguno de estos servicios, la nota de voz se queda como «Audio enviado».

Si The Machine deja de usar OpenClaw, la transcribe el modelo de voz a texto que hayas configurado. Si no tienes uno, tu Machine la transcribe por su cuenta y la grabación nunca sale de ella.

Con Included AI, tus notas de voz se envían a Microsoft Azure OpenAI para transcribirlas, igual que el texto de tus mensajes. Cuentan para el uso mensual, hasta una cuarta parte del total. Las solicitudes también pueden procesarse fuera de la UE.

Se admiten notas de voz de hasta 10 minutos y 3 MB, con un máximo de 200 al día. Solo se procesan las notas que lleguen después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, aunque vuelvas a activar la opción. Si una contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un mensaje de texto o un archivo de hasta 18 MB, con un texto opcional, a un chat existente. Antes de enviar un archivo desde una tarea, puedes abrirlo desde el borrador.

Si escribes en la conversación, el mensaje se envía sin citar otro mensaje. El borrador de una tarea cita el mensaje original solo si alguien más ha escrito en ese chat desde entonces. En ese caso, el borrador muestra **Como respuesta**.

En la bandeja de entrada, pulsa **Enviar** para iniciar la respuesta. WhatsApp puede enviar el mensaje mientras tu Machine lee los mensajes nuevos. La hora de envío aparece cuando WhatsApp lo confirma.

Para mencionar a alguien en un grupo, escribe **@** y selecciónalo en la lista de miembros del grupo, o sigue escribiendo para acotar la lista. Usa las flechas y pulsa Intro o Tabulador, o toca un nombre. El nombre se resalta en el mensaje y la tecla de retroceso lo elimina entero. Al enviar el mensaje, esa persona recibe una mención real, como si la hubieras hecho desde tu teléfono. Si The Machine redacta un mensaje, menciona a los miembros de la misma manera.

La lista muestra los miembros del grupo que WhatsApp muestra en tu Machine. Si dos miembros tienen el mismo nombre, no aparece ninguno de los dos. Las menciones en el texto de un archivo se envían como texto normal.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Leer los mensajes y enviar de vez en cuando una respuesta que hayas aprobado difícilmente te dará problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

Pasa el cursor por un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Vuelve a elegir el mismo emoji para quitarlo o elige otro para cambiarlo.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando tu historial de chats y la tarjeta mostrará cuántos mensajes se han recibido.
   Si la conexión tarda demasiado, aparecerá un aviso después de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Estás configurándolo en tu teléfono y no tienes otra pantalla desde la que escanear? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, elige WhatsApp, introduce tu número de teléfono con el código del país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular un dispositivo y pulsa **Vincular con el número de teléfono**, luego introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se ofrecerá instalar el conector de WhatsApp, una versión fijada y verificada mediante su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, conserva allí el nombre antiguo hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, en su tarjeta aparecerá **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto de un grupo si WhatsApp te la proporciona. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a las personas que no tiene guardadas, verás sus iniciales hasta que guarde tu número. Mientras sigas chateando con esa persona, se volverá a buscar su foto cada pocos días.

## Quitarla

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, WhatsApp y **Detalles**, y luego pulsa **Desconectar**. Después, desvincúlala también en tu teléfono.

## Desvincularla en WhatsApp

En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, toca tu Machine y cierra la sesión.
