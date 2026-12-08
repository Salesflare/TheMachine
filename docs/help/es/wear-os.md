---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, habla con The Machine, gestiona tus tareas y graba notas de reuniones desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 0ded254bdf414e00
---
La app complementaria de Wear OS viene con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Usa la sesión iniciada en tu teléfono Android vinculado. No hace falta vincular el reloj ni iniciar sesión por separado.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan al reloj automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj empieza a escuchar enseguida y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título y, durante unos minutos, la opción **Deshacer**. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelvas a tener el teléfono contigo.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o configura The Machine como la app de asistente digital que se abre al mantener pulsado el botón del reloj para iniciar Hablar desde la barra lateral. Recorre **Para ti** elemento por elemento, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» e «informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar desde la barra lateral dura hasta 30 minutos e incluye una cuenta atrás en el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si hay unos conectados, auriculares Bluetooth. Se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando aparece **En marcha** y el sonido no está silenciado. El audio nunca se guarda. La actividad en curso mantiene Hablar activo con la pantalla apagada. Si dices adiós, la sesión termina.

Si la conexión con el teléfono se interrumpe un momento, el reloj muestra **Reconectando…** y reanuda la misma conversación de Hablar. Si Hablar ya está abierto en tu ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si confirmas claramente, la cuenta atrás de **Deshacer** aparece en la pantalla del reloj y se anuncia por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: la app muestra el mismo número en **Para ti**. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las 3 tareas principales, y la app del reloj muestra todos los elementos de **Para ti** en el mismo orden que la app. Las solicitudes de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono; al final de la lista se indica cuántas hay.

Pulsa cualquier tarea para ver su título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. El envío solo se hace mediante la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo que eso, el reloj pide al teléfono que las actualice.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que se está grabando. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Durante la grabación, el reloj muestra un temporizador en directo, el botón **Detener** y un indicador de actividad en la esfera, durante un máximo de 2 horas.

El audio se transmite al teléfono en fragmentos de 30 segundos. Tu Machine lo transcribe como en la [entrada de voz](voice-input.md), lo vincula a la reunión del calendario con la que coincide (solo si coincide con una única reunión) y crea notas de reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas estén listas, el teléfono y el reloj mostrarán **Notas listas** y abrirán las notas en una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión). El siguiente paso que nadie más haya asumido te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, salvo al proveedor de IA que hayas configurado para tu Machine.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono desconectado**. Hablar en directo requiere el teléfono y no se inicia hasta que vuelva a conectarse. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los fragmentos de las reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar.

Las grabaciones pendientes de envío nunca se eliminan por sí solas. En **Grabar reunión** aparecen con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión desde el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine desde el teléfono, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
