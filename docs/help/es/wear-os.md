---
title: App de Wear OS para el reloj
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, gestiona tus tareas y graba notas de reuniones desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 7228394e3f878ea0
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android vinculado, sin necesidad de vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha al instante y, cuando terminas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, la tarea se queda en el reloj y se envía a tu Machine cuando vuelves a tener el teléfono.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, manténlo pulsado y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, usando las tareas y reuniones que ya están en el reloj, sin recurrir a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué viene ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o ya han vencido.
- «¿Cuándo es mi próxima reunión?»: la siguiente reunión de las próximas 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea de la respuesta para abrirla o **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si dices alguna de estas preguntas en **Añadir una tarea**, recibirás la respuesta en vez de que se cree una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregunta otra cosa al asistente de pulsación larga, para iniciar la conversación completa de Talk en la barra lateral. Recorre **Para ti** una tarea a la vez, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» y «notificar un error». Consulta [Habla en vivo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de Talk en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se transmite desde el micrófono y el altavoz del reloj o, si hay auriculares Bluetooth conectados, desde estos, a través del teléfono Android vinculado. Interrumpe hablando. El micrófono del reloj solo está activo cuando **En marcha** está activado y el sonido no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Talk activo con la pantalla apagada; di «adiós» para terminar.

Si se interrumpe un momento la conexión con el teléfono, el reloj muestra **Reconectando…** y reanuda la misma conversación de Talk. Si Talk ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas de tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: muestra el mismo número que **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las tres primeras tareas, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono; al final de la lista se indica cuántas hay.

Pulsa una tarea para leer el título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj: solo puedes enviar mediante la lectura y confirmación de Talk, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía las tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más antigüedad, se solicitarán tareas actualizadas al teléfono.

## Grabar notas de una reunión

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Durante la grabación, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa con la misma grabación.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe igual que [la entrada por voz](voice-input.md), lo relaciona con la reunión del calendario que coincide con la grabación (solo si coincide exactamente con una) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**, y se abre la tarea **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión). Si nadie más se encarga de un siguiente paso, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros ajenos al proveedor de IA configurado en tu Machine.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono no conectado**. Para usar **Hablar** en directo necesitas el teléfono, así que no se iniciará hasta que se vuelva a conectar. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips de reuniones grabadas se guardan en una cola privada del reloj y se envían automáticamente cuando se reconecta el teléfono. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar.

Una grabación pendiente de envío nunca se elimina automáticamente. En **Grabar reunión** aparece con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine con la que tenía sesión iniciada tu teléfono cuando lo creaste. Si ahora el teléfono tiene iniciada sesión con otra Machine, el reloj lo descarta y te lo indica, en vez de enviarlo allí.
