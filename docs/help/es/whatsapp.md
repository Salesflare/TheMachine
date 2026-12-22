---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 0bc7c678d1cfc802
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu teléfono, igual que WhatsApp en un ordenador. Cuando lo conectas, WhatsApp también envía tus chats antiguos, a menudo de hace años. Tu Machine lo guarda todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, los mensajes de voz y los archivos sin descripción aparecen como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que reaccionan, igual que en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, sustituye la anterior. Si la quita, desaparece. Las reacciones no necesitan respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en lo que aparece junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo aparece la hora.

Cuando se menciona a alguien en un grupo, el mensaje muestra «@» y su nombre, igual que en WhatsApp, y enlaza a su página si The Machine sabe quién es. Si no tiene un nombre guardado, muestra su número.

En un grupo, las marcas se resaltan cuando todas las personas de las que se conoce el estado de entrega han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde tuvieron lugar, igual que en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas no se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y las notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, una foto de una carta o un formulario, una pregunta hablada.

**También en chats personales** permite leer también las de tus chats personales. Los chats se consideran de trabajo o personales según cómo los clasifique la función de compartir, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una vez y la guarda en tu Machine como si fuera un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando se elimina su mensaje. Su propio modelo lee lo que muestra la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si una foto contiene un código de un solo uso, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído se eliminan junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

Las notas de voz se transcriben y solo se conserva el texto, cifrado igual que el mensaje. El audio se elimina enseguida. Se usa la función de voz a texto que ya tengas con tu conexión de IA: una clave de OpenAI o un inicio de sesión de ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

El límite es de 10 minutos y 3 MB, y 200 al día. Solo se procesan las notas de voz que lleguen después de activar la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activarlo. Si una contiene un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con una descripción opcional, a un chat existente. Antes de enviar desde una tarea, puedes abrir el archivo desde el borrador.

Si escribes en la conversación, el mensaje se envía sin citar otro mensaje. El borrador de una tarea cita el mensaje original solo si alguien ha escrito en el mismo chat desde entonces. En ese caso, el borrador muestra **Como respuesta**.

En la Bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee los mensajes nuevos. La respuesta muestra la hora en cuanto WhatsApp confirma que se ha enviado.

Para mencionar a alguien en un grupo, escribe **@** y selecciónalo en la lista de miembros del grupo, o sigue escribiendo para acotar la lista. Usa las flechas y las teclas Intro o Tab, o toca un nombre. El nombre aparece resaltado en el mensaje y, al pulsar Retroceso, se elimina entero. Cuando envías el mensaje, la persona recibe una mención real, como si la hubieras hecho desde el teléfono. Los borradores que escribe The Machine mencionan a los miembros de la misma forma.

La lista muestra los miembros del grupo que WhatsApp muestra en tu Machine. Si dos miembros tienen el mismo nombre, no aparece ninguno de los dos. Las menciones en la descripción de un archivo se envían como texto normal.

Si una tarea te ha llegado por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacerlo. Es muy poco probable que leer mensajes y enviar alguna respuesta que hayas aprobado cause problemas; los envíos masivos o automatizados pueden bloquear una cuenta.

Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu WhatsApp vinculado. Vuelve a elegir el mismo emoji para quitarlo o elige otro para sustituirlo.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y luego **Chat**. Elige WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular dispositivo y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. El historial de chats seguirá llegando después, y la tarjeta mostrará cuántos mensajes van llegando.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar desde donde se quedó.

¿Lo estás configurando en tu teléfono y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**, introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones** y luego **Chat**. Elige WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu teléfono, abre WhatsApp, ve a Ajustes, Dispositivos vinculados, Vincular dispositivo y luego **Vincular con número de teléfono**. Introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se te ofrecerá instalar el conector de WhatsApp, una versión fijada cuyo checksum se ha verificado ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, conservará allí su nombre antiguo hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta muestra **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y luego el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, aparecerá un aviso durante la configuración. Espera un minuto y pulsa **Reintentar** para recibir un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto del grupo si WhatsApp te la proporciona. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a las personas que no tiene guardadas, verás sus iniciales hasta que guarde tu número. Mientras sigas chateando, su foto se volverá a buscar cada pocos días.

## Eliminarlo

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y pulsa **Detalles** y luego **Desconectar**. Después, desvincúlalo también en el teléfono.

## Desvincularlo en WhatsApp

En tu teléfono, abre WhatsApp, ve a Ajustes y luego a Dispositivos vinculados. Toca tu Machine y cierra la sesión.
