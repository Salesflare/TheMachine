---
title: App de reloj para Wear OS
area: getting-started
summary: Habla con The Machine, gestiona tus tareas principales y graba notas de reuniones desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: b9344e7aafa97fc2
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android vinculado, sin necesidad de vincular ni iniciar sesión por separado en el reloj.

El reloj nunca almacena la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Abre The Machine en el reloj una vez. Las tareas llegan automáticamente desde el teléfono.
4. Opcional: añade los mosaicos **Hablar** y **Tareas**, además de la complicación **Tareas** para la esfera del reloj.

## Habla en directo desde la muñeca

Toca **Hablar** en la pantalla principal o en el mosaico **Hablar**, o configura The Machine como la app de asistente digital del reloj al mantener pulsado, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite las opciones «hazlo» e «informar de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Hablar espera a que toques **Hablar**.

Abre cualquier tarea en el reloj y toca **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se reproduce por el micrófono y el altavoz del reloj, o por los auriculares Bluetooth conectados, si los hay, y se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando **En marcha** está habilitado y el audio no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Hablar activo con la pantalla apagada. Al despedirte, la conversación termina.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía cuando confirmas claramente, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

## Tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas te esperan en **Para ti**. El mosaico **Tareas** muestra los títulos de las 3 tareas principales.

Toca cualquier tarea para leer el título, el resumen de una línea y la fecha de vencimiento («Vence mañana», «Vence el jue»). Después, toca **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón Enviar directo en el reloj. Para enviar, hay que usar la lectura y confirmación de Hablar, o hacerlo desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía las tareas actualizadas cuando llegan notificaciones, después de una acción y, como máximo, cada 15 minutos mientras haya un reloj vinculado.

## Graba notas de reuniones

Toca **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que informes a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Mientras se graba, el reloj muestra un temporizador en directo, un botón **Detener** y un indicador de actividad en curso en la esfera del reloj. La grabación puede durar hasta 2 horas.

El audio se transmite al teléfono en fragmentos de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo vincula a la reunión del calendario con la que coincide (solo si hay exactamente una) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

El audio se elimina tanto del reloj como del teléfono en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, salvo al proveedor de IA que hayas configurado para tu Machine.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono no conectado**. Hablar en directo requiere el teléfono y no se inicia hasta que vuelve a conectarse. Las acciones como **Marcar como hecho** y **Posponer**, además de los fragmentos de reuniones grabadas, se guardan en privado en el reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en cola y se vuelven a intentar.

Una grabación pendiente de envío nunca se elimina automáticamente. En **Grabar reunión** aparece con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que tenías iniciada la sesión en el teléfono cuando lo creaste. Si ahora tienes iniciada la sesión en otra Machine, el reloj lo descarta y te lo indica en lugar de enviarlo a esa otra Machine.
