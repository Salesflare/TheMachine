---
title: App de Wear OS para el reloj
area: getting-started
summary: Añade tareas por voz, habla con The Machine, gestiona tus tareas prioritarias y graba notas de reuniones desde un reloj con Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 9698cdab09d470e3
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu móvil Android emparejado, sin necesidad de emparejar ni iniciar sesión por separado en el reloj.

El reloj nunca almacena la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del móvil a través de Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configurarla

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj con Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde tu móvil, sin abrir la app del móvil. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo, di qué hay que hacer y tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra su título, y durante unos minutos aparece la opción **Deshacer**.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelves a tener el móvil.

## Hablar en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, para iniciar la función Hablar completa de la barra lateral. Recorre **Para ti** elemento por elemento, lee y cambia borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y responde a «hazlo» e «informar de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la función Hablar de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj o, si tienes conectados unos auriculares Bluetooth, con ellos. Se transmite a través del móvil Android emparejado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando **En marcha** está activado y no está silenciado. El audio nunca se guarda. La actividad en curso permite que Hablar siga funcionando con la pantalla apagada, y despedirte pone fin a la conversación.

Si se interrumpe momentáneamente la conexión con el móvil, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta el borrador completo (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía tras una confirmación clara, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

## Tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas tienes en **Para ti**: es el mismo número que aparece en **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las 3 tareas prioritarias.

Pulsa cualquier tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Luego pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón Enviar directamente en el reloj. Para enviar, usa la lectura y confirmación de Hablar, o hazlo desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj emparejado, aunque la app del móvil esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo que eso, el reloj pide tareas actualizadas al móvil.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que debes avisar a las personas de la reunión de que la grabación está activa. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Mientras grabas, el reloj muestra un temporizador en directo, el botón **Detener** y un indicador de actividad en curso en la esfera, durante un máximo de 2 horas.

El audio se transmite al móvil en fragmentos de 30 segundos. Tu Machine lo transcribe igual que en la [entrada de voz](voice-input.md), lo vincula con la reunión del calendario que coincide con la grabación (solo si coincide con una única reunión) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como personales.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas**, y se abre una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** más el nombre de la reunión). Los siguientes pasos que nadie más haya asumido son para ti.

El audio se borra del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, excepto al proveedor de IA que tengas configurado para tu Machine.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. La función **Hablar** en directo necesita el móvil y no se inicia hasta que se restablezca la conexión. Acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los fragmentos de audio de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el móvil vuelve a conectarse. Si no se puede conectar con tu Machine, se quedan en la cola y se vuelve a intentar.

Las grabaciones pendientes de envío nunca se borran automáticamente. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión desde el móvil al crearlo. Si ahora has iniciado sesión en otra Machine desde el móvil, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
