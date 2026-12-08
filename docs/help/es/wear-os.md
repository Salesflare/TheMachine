---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, habla con The Machine, gestiona tus tareas principales y graba notas de reuniones desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: ce88186b5d682e7d
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu móvil Android vinculado, sin tener que vincular el reloj por separado ni iniciar sesión en él.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del móvil a través de la capa de datos Wearable de Google, y el móvil se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el móvil, sin que tengas que abrir la app del móvil. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade la tarjeta **Añadir una tarea**, la tarjeta **Hablar**, la tarjeta **Tareas** y la complicación **Tareas** a la esfera del reloj.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propia tarjeta. Púlsalo, di lo que tienes que hacer y tu Machine lo añadirá como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título y, durante unos minutos, también aparece **Deshacer**.

Si no tienes el móvil cerca, el reloj la guarda y la envía a tu Machine cuando vuelva a estar conectado.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en la tarjeta **Hablar**, o configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, para iniciar la función completa Hablar de la barra lateral. Revisa **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «Hazlo» e «informar de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos e incluye una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj, o con los auriculares Bluetooth conectados, si los hay, y se transmite a través del móvil Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando aparece **En marcha** y no está silenciado, y el audio nunca se guarda. La actividad en curso mantiene Hablar activo con la pantalla apagada; si te despides, la conversación termina.

Si se pierde la conexión con el móvil durante un momento, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Finalizar y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas de tu Machine: se lee en voz alta todo el borrador (destinatarios, CC, CCO, asunto, archivos y texto), solo se envía si das una confirmación clara, la cuenta atrás de **Deshacer** aparece en la pantalla del reloj y también se anuncia por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas tienes en **Para ti**: aparece el mismo número que en la app. Púlsala para abrir la app del reloj. La tarjeta **Tareas** muestra los títulos de las 3 tareas principales.

Pulsa cualquier tarea para leer el título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay ningún botón Enviar directamente en el reloj: solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones según un temporizador. El móvil envía tareas actualizadas cuando tu Machine envía una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del móvil está cerrada. Si abres la app del reloj, la tarjeta o la complicación y las tareas tienen más tiempo que ese intervalo, el reloj pide otras actualizadas al móvil.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en la tarjeta **Hablar**. La pantalla te recuerda que debes informar a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Mientras grabas, el reloj muestra un temporizador en directo, el botón **Detener** y un indicador de actividad en la esfera, durante un máximo de 2 horas.

El audio se transmite al móvil en fragmentos de 30 segundos. Tu Machine lo transcribe igual que con la [entrada de voz](voice-input.md), lo asocia a la reunión del calendario con la que coincide (solo si coincide exactamente con una) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

El audio se elimina tanto del reloj como del móvil en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros ajenos al proveedor de IA que hayas configurado en tu Machine.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil no conectado**. Hablar en directo requiere el móvil y no se inicia hasta que vuelva a conectarse. Acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los fragmentos de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando se restablece la conexión con el móvil. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar enviarlos.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine con la que tenía sesión iniciada tu móvil cuando lo creaste. Si ahora has iniciado sesión en otra Machine en el móvil, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
