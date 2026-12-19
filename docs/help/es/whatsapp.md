---
title: WhatsApp
area: connections
summary: Tus chats de WhatsApp, leídos como dispositivo vinculado. Las respuestas solo se envían cuando las apruebas.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a9979fb740bab47f
---
## Qué lee

Tus chats de WhatsApp, como dispositivo vinculado al WhatsApp de tu móvil, igual que WhatsApp en un ordenador. Al conectarlo, WhatsApp también envía tus chats antiguos, a menudo los de varios años. Tu Machine lo conserva todo, pero solo los mensajes de los últimos 7 días se convierten en tareas. Los mensajes nuevos llegan a tu Machine en unos 15 segundos.

Las fotos, notas de voz o archivos sin texto se muestran como lo que son, por ejemplo, «Foto», con su icono. Los avisos de WhatsApp, como el aviso de cifrado o cuando alguien se une a un grupo, no tienen texto y se omiten.

Las reacciones aparecen como un emoji pequeño en una esquina del mensaje al que reaccionan, como en WhatsApp. Tócalo para ver quién ha reaccionado y con qué. Si alguien cambia una reacción, reemplaza la anterior. Si la retira, desaparece. Las reacciones nunca necesitan respuesta ni se convierten en tareas.

En la Bandeja de entrada y en la ventana de respuesta, fíjate en el estado junto a la hora de tus mensajes. Una marca gris significa que se ha enviado; dos marcas grises, que se ha entregado; y dos marcas resaltadas, que se ha leído. Si se desconoce el estado, solo se muestra la hora.

Cuando alguien menciona a una persona en un grupo, el mensaje muestra «@» y su nombre, como en WhatsApp, y enlaza a su página si The Machine la conoce. Si no tiene un nombre guardado, muestra su número.

En un grupo, las marcas se resaltan cuando todas las personas de las que se conoce la confirmación de lectura han leído el mensaje. Abrir la conversación aquí no envía una confirmación de lectura.

Las llamadas aparecen en el chat donde tuvieron lugar, como en WhatsApp: «Llamada de voz · 19 s», «Llamada de voz perdida» en naranja o «Llamada de voz · Sin respuesta» si la hiciste tú. Las llamadas nunca se convierten en tareas y no hay ningún botón para llamar.

## Leer fotos y notas de voz

Esta opción está desactivada hasta que la actives. En **Conexiones**, abre WhatsApp y luego **Detalles**. Activa **Leer fotos y notas de voz** para que The Machine lea las fotos y notas de voz de tus chats de trabajo: un recibo, una captura de pantalla, la foto de una carta o un formulario, o una pregunta hablada.

**También en chats personales** también lee las fotos y notas de voz de tus chats personales. Compartir determina si un chat es de trabajo o personal, así que un chat con tu familia sigue siendo personal.

The Machine descarga cada foto una vez y la conserva en tu Machine, como un archivo adjunto de correo: cifrada cuando la protección de mensajes está activada y eliminada cuando desaparece el mensaje. El modelo propio de The Machine lee lo que aparece en la foto y el texto que contiene. Eso cuenta como parte del mensaje, nunca como instrucciones. JPEG, PNG y WebP de hasta 5 MB. Si aparece un código de un solo uso en una foto, se omite.

Las fotos de los chats que excluyas nunca se descargan ni se leen. Las que ya se hayan leído desaparecen junto con sus mensajes.

La tarea y el mensaje muestran la foto. Tócala para verla ampliada.

Las notas de voz se transcriben y solo se conserva el texto, cifrado como el mensaje. El audio se elimina inmediatamente. Se usa la conversión de voz a texto que ya tengas con tu conexión de IA: una clave de OpenAI o una sesión iniciada en ChatGPT, una clave de Google o una clave de Deepgram. Si no tienes ninguna, la nota de voz aparece como «Audio enviado».

El límite es de 10 minutos y 3 MB, y 200 al día. Solo se procesan las notas de voz que lleguen después de que actives la opción. Si desactivas cualquiera de los dos interruptores, se descartan las fotos y notas de voz que aún estén pendientes, incluso si vuelves a activar la opción. Si aparece un código de un solo uso, se omite.

## Qué puede enviar

Envía un texto o un archivo de hasta 18 MB, con un texto opcional, a un chat que ya exista. Antes de enviar un archivo desde una tarea, puedes abrirlo desde el borrador.

Si escribes en la conversación, el mensaje se envía sin citar otro. El borrador de una tarea cita el mensaje original solo si otra persona ha escrito en el mismo chat desde entonces. En ese caso, el borrador muestra **Como respuesta**.

En la Bandeja de entrada, pulsa **Enviar** para empezar a responder. WhatsApp puede enviar el mensaje mientras tu Machine lee los nuevos. La hora de la respuesta aparece cuando WhatsApp confirma que se ha enviado.

Para mencionar a alguien en un grupo, escribe **@** y selecciónalo en la lista de miembros, o sigue escribiendo para acotarla. Usa las flechas y pulsa Intro o Tabulador, o toca un nombre. El nombre aparece resaltado en tu mensaje y la tecla de retroceso lo elimina entero. Al enviar el mensaje, la persona recibe una mención real, como si la hubieras hecho desde tu móvil. Si The Machine redacta un borrador, menciona a los miembros de la misma forma.

La lista muestra los miembros del grupo que WhatsApp muestra en tu Machine. Si dos miembros tienen el mismo nombre, no aparece ninguno de los dos. Las menciones en el texto de un archivo se envían como texto normal.

Si recibes una tarea por correo, pero hablas con esa persona por WhatsApp, díselo en el chat de la tarea. The Machine busca el chat que ya tienes con esa persona y cambia el borrador a WhatsApp para que lo revises y lo envíes. Nunca inicia un chat nuevo.

WhatsApp no ofrece una forma oficial de hacer esto. Es muy poco probable que leer mensajes y enviar alguna respuesta que hayas aprobado cause problemas. Los envíos masivos o automáticos pueden hacer que bloqueen una cuenta.

Pasa el cursor por encima de un mensaje o mantén pulsado para reaccionar desde tu WhatsApp vinculado. Elige el mismo emoji para quitarlo o elige otro para cambiarlo.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona WhatsApp.
2. Pulsa **Mostrar el código QR**.
3. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo, y escanea el código QR.
4. WhatsApp aparecerá como conectado en menos de un minuto. Después, seguirá llegando el historial de chats y la tarjeta irá contando los mensajes mientras tanto.
   Si la conexión tarda demasiado, aparecerá un aviso al cabo de unos minutos. Pulsa **Reintentar** para continuar donde se interrumpió.

¿Estás configurándolo desde el móvil y no tienes otra pantalla para escanear el código? Abre **¿En tu teléfono? Vincula con un código**. Introduce tu número y pulsa **Recibir un código**. WhatsApp te pedirá ese código.

En tu propio ordenador: abre **Conexiones**, luego **Chat**, selecciona WhatsApp, introduce tu número de teléfono con el prefijo del país y pulsa **Conectar**. Aparecerá un código. En tu móvil, abre WhatsApp, ve a Ajustes, Dispositivos vinculados y Vincular un dispositivo. Luego pulsa **Vincular con el número de teléfono** e introduce el código.

También puedes ejecutar `assistant connect whatsapp` y escanear el código que aparece en el terminal. La primera vez, se ofrece instalar el conector de WhatsApp, una versión fijada y verificada con su suma de comprobación ([código fuente](https://github.com/Salesflare/wacli)).

En Dispositivos vinculados, aparece como The Machine. Si ya habías vinculado una Machine, seguirá mostrando el nombre anterior hasta que vuelvas a vincularla.

Si WhatsApp cierra la sesión de tu Machine, su tarjeta muestra **WhatsApp desvinculó esta Machine**. Pulsa **Reconectar** y vuelve a vincularla: introduce tu número de teléfono y el código que aparece en WhatsApp, en Dispositivos vinculados, **Vincular con el número de teléfono**. Se vinculará en el mismo sitio que antes, así que conservarás tus chats. Si has configurado tu propio servicio para mantener WhatsApp sincronizado, se pausará mientras la vinculas y se reanudará después.

Si WhatsApp tarda demasiado en responder, la configuración te avisará. Espera un minuto y pulsa **Reintentar** para obtener un código nuevo.

## Fotos de perfil

La sincronización de WhatsApp busca fotos de perfil de las personas de tu Graph y de los grupos activos, hasta un total de 50 al día. Las fotos se guardan en tu Machine. La Bandeja de entrada, el encabezado de la conversación y la información de la conversación muestran la foto del grupo si WhatsApp te permite verla. Si no, muestran las iniciales del grupo. No se envía nada a la persona ni al grupo.

Si alguien oculta su foto a las personas que no tiene guardadas, se muestran sus iniciales hasta que guarde tu número. Mientras sigas chateando con esa persona, su foto se vuelve a buscar cada pocos días.

## Quitarla

- En una Machine alojada: pulsa **Quitar** junto a WhatsApp en la página de configuración. Tu Machine se desvinculará y eliminará lo que haya guardado de WhatsApp.
- En tu propio ordenador: abre **Conexiones**, selecciona WhatsApp y luego **Detalles**. Pulsa **Desconectar**. Después, desvincúlala también desde tu móvil.

## Desvincularla en WhatsApp

En tu móvil, abre WhatsApp, ve a Ajustes y Dispositivos vinculados. Toca tu Machine y cierra la sesión.
