---
title: App de Wear OS para el reloj
area: getting-started
summary: Añade tareas por voz, habla con The Machine, gestiona tus tareas y graba notas de reuniones desde un reloj con Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: c64e342e47a0ec33
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu móvil Android vinculado, sin necesidad de vincular el reloj ni iniciar sesión por separado.

El reloj nunca almacena la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes se envían del reloj a la app del móvil a través de Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj con Wear OS e instala The Machine desde la sección Apps del teléfono.
3. Las tareas llegan automáticamente desde tu móvil, sin abrir la app del móvil. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj empieza a escuchar de inmediato y, cuando terminas de hablar, tu Machine lo añade como tarea, igual que al pulsar **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en su lugar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelva a estar conectado.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o el mosaico **Hablar**, o configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, para iniciar Hablar en la barra lateral. Recorre **Para ti** elemento por elemento, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» e «informa de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si tienes unos conectados, los auriculares Bluetooth. Se transmite a través del móvil Android vinculado. Habla para interrumpir. El micrófono del reloj solo está activo cuando **En marcha** está activado y el sonido no está silenciado. El audio nunca se almacena. Una actividad en curso mantiene Hablar activo con la pantalla apagada, y al despedirte se termina.

Si se pierde momentáneamente la conexión con el móvil, el reloj muestra **Reconectando…** y retoma la misma conversación de Hablar. Si Hablar ya está abierto en tu ordenador, el reloj te ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas de tu Machine: se lee en voz alta el borrador completo (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía cuando confirmas claramente que sí, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en tu móvil o en tu ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas tienes en **Para ti**: es el mismo número que muestra **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los 3 primeros títulos, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las solicitudes de tu Fleet y las tareas que superen las 100 primeras se quedan en tu móvil; al final de la lista se indica cuántas hay.

Pulsa cualquier tarea para ver su título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón **Enviar** en el reloj; solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del móvil esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, el reloj pide al móvil que las actualice.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Durante la grabación, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al móvil en clips de 30 segundos. Tu Machine lo transcribe como hace con la [entrada de voz](voice-input.md), lo vincula a la reunión del calendario que coincide en horario (solo si coincide con exactamente una) y crea notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas**, y la tarea **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión) las abre. Los siguientes pasos que nadie más haya asumido te corresponden.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros ajenos al proveedor de IA que tengas configurado en tu Machine.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil sin conexión**. Hablar en directo requiere el móvil y no se inicia hasta que se restablece la conexión. Acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips de reuniones grabadas se guardan de forma privada en el reloj y se envían automáticamente cuando el móvil vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en cola y se vuelven a intentar enviar.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que tenías iniciada la sesión en el móvil cuando lo creaste. Si ahora tienes iniciada la sesión en otra Machine, el reloj lo descarta y te lo indica, en lugar de enviarlo allí.
