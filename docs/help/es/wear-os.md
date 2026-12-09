---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, habla con The Machine, gestiona tus tareas y graba notas de reuniones desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 229bf4a85c0a9134
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu móvil Android emparejado, sin necesidad de emparejar ni iniciar sesión aparte en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del móvil a través de la capa de datos Wearable de Google, y el móvil se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan solas desde el móvil, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj empieza a escuchar enseguida y, cuando terminas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en su lugar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelvas a tener el móvil.

## Habla en directo desde la muñeca

Toca **Hablar** en la pantalla principal o en el mosaico **Hablar**, o configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, para iniciar Talk desde la barra lateral con todas sus funciones. Revisa **Para ti** elemento por elemento, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y permite decir «hazlo» y «notifica un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y toca **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Talk desde la barra lateral dura hasta 30 minutos e incluye una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados si los hay, y se transmite a través del móvil Android emparejado. Puedes hablar para interrumpir. El micrófono del reloj solo está encendido cuando Talk está **En marcha** y no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Talk activo con la pantalla apagada. Si dices «adiós», Talk termina.

Si se interrumpe por un momento la conexión con el móvil, el reloj muestra **Reconectando…** y reanuda la misma conversación de Talk. Si Talk ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta el borrador completo (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si confirmas claramente que sí, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

## Gestiona tus tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas tienes en **Para ti**: aparece el mismo número que en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los 3 títulos principales y la app del reloj muestra todos los elementos de **Para ti** en el mismo orden que en la app. Las solicitudes de tu Fleet y las tareas que superen las primeras 100 se quedan en el móvil; al final de la lista se indica cuántas hay.

Toca una tarea para leer el título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, toca **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de Talk, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones periódicamente. El móvil envía tareas actualizadas cuando tu Machine envía una actualización, después de una acción y cada 15 minutos mientras haya un reloj emparejado, incluso con la app del móvil cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más de ese tiempo, el reloj pide al móvil que las actualice.

## Graba notas de reuniones

Toca **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al móvil en clips de 30 segundos. Tu Machine lo transcribe como lo hace con la [entrada de voz](voice-input.md), lo asocia a la reunión del calendario con la que coincide (solo si coincide exactamente con una) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas** y se abre la tarea **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión). Cualquier próximo paso que nadie más haya asumido te corresponde a ti.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros ajenos al proveedor de IA que hayas configurado para tu Machine.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. Talk en directo requiere el móvil y no se inicia hasta que vuelva a conectarse. Acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips de reuniones grabadas se guardan en privado en el reloj y se envían automáticamente cuando el móvil se vuelve a conectar. Si no se puede conectar con tu Machine, se quedan en cola y se vuelve a intentar.

Las grabaciones pendientes de envío nunca se eliminan solas. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine con la que tenía sesión iniciada tu móvil cuando lo creaste. Si ahora tienes sesión iniciada en otra Machine, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
