---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, habla con The Machine, gestiona tus tareas y graba notas de reuniones desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 1d880e7630d95f5a
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Se conecta mediante la sesión iniciada en tu teléfono Android vinculado, sin necesidad de vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección, las cookies ni las credenciales de tu Machine. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde «Apps en tu teléfono».
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di lo que hay que hacer: el reloj te escucha enseguida y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra su título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en su lugar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, la tarea se queda en el reloj y llega a tu Machine cuando vuelves a tener el teléfono a mano.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o configura The Machine como asistente digital del reloj para abrir Talk con una pulsación larga. Se abre la vista completa de Talk de la barra lateral. Revisa **Para ti** elemento por elemento, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite los comandos «Hazlo» e «Informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Talk de la barra lateral dura hasta 30 minutos e incluye una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj, o con los auriculares Bluetooth conectados, si los hay, y se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando **En marcha** está activado y el sonido no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Talk activo con la pantalla apagada; si dices adiós, se cierra.

Si se pierde la conexión con el teléfono por un momento, el reloj muestra **Reconectando…** y reanuda la misma conversación de Talk. Si Talk ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto); solo se envía si confirmas claramente; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: la app muestra el mismo número en **Para ti**. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los 3 primeros títulos, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las solicitudes de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono; al final de la lista se indica cuántas hay.

Pulsa una tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón de envío directo en el reloj: solo puedes enviar mediante la lectura en voz alta y la confirmación de Talk, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas nuevas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del teléfono esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se solicita al teléfono que las actualice.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que debes avisar a las personas de la reunión de que se está grabando. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, el botón **Detener** y un indicador de actividad en la esfera, durante un máximo de 2 horas.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que coincide en horario (solo si hay exactamente una) y crea notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**, y una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión) las abre. Cualquier siguiente paso que nadie más haya asumido te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, aparte del proveedor de IA que tengas configurado en tu Machine.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono no conectado**. Talk en directo requiere el teléfono y no se inicia hasta que vuelva a conectarse. Acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los clips de reuniones grabados se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar.

Una grabación pendiente de envío nunca se elimina automáticamente. En **Grabar reunión** aparece con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que tenías iniciada sesión en el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine en el teléfono, el reloj descarta esos elementos y te lo indica, en vez de enviarlos a esa Machine.
