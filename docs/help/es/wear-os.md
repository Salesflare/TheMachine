---
title: App de Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7f95bd471b2115b1
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android vinculado, sin tener que vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección, las cookies ni las credenciales de tu Machine. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configurarla

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en el reloj Wear OS e instala The Machine desde Apps en tu teléfono.
3. Las tareas llegan directamente desde el teléfono, sin tener que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj empieza a escuchar al instante y, cuando dejas de hablar, tu Machine añade la tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, la tarea se queda en el reloj y se envía a tu Machine cuando vuelvas a tener el teléfono contigo.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj para mantener pulsado el botón, mantenlo pulsado y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, usando las tareas y reuniones que ya están en el reloj, sin llamar a una IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o ya han vencido.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea en la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que tendrás que volver a hacerla allí. Si haces estas mismas preguntas en **Añadir una tarea**, recibirás una respuesta en vez de crear una tarea.

## Hablar en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregunta otra cosa al asistente al mantener pulsado el botón para iniciar la experiencia completa de Hablar en la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» y «notifica un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo sobre esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se capta con el micrófono y el altavoz del reloj o, si están conectados, con unos auriculares Bluetooth, y se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando aparece **En marcha** y no está silenciado, y el audio nunca se guarda. La actividad en curso mantiene Hablar activo con la pantalla apagada. Di adiós para terminar.

Si se interrumpe momentáneamente la conexión con el teléfono, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

Al enviar por voz se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía cuando confirmas claramente, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: aparece el mismo número que en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las tres primeras tareas, y la app del reloj muestra toda la lista de **Para ti** en el mismo orden que la app. Las solicitudes de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Pulsa una tarea para leer el título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas nuevas cuando tu Machine envía una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo que eso, el reloj pide al teléfono que las actualice.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un cronómetro en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el cronómetro. **Reanudar** continúa la misma grabación.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como en la [entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que se solape (solo si hay exactamente una) y redacta notas de la reunión y tareas de seguimiento. Si no hay ninguna reunión que se solape, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**, y se abre una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión). Si hay un siguiente paso del que nadie más se ha encargado, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado en tu Machine.

## Escuchar todo el día

Es un experimento que está desactivado por defecto. Solo se activa si lo habilitas tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No está disponible en ningún otro sitio. Al activarlo, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, junto a un punto rojo, y la esfera del reloj muestra el icono de actividad. Púlsalo una vez para pausarlo y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva la voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine como una grabación de reunión. Si coincide con una reunión del calendario, se añade a las notas de esa reunión. El resto se guarda en notas y tareas propias. Los sonidos breves y el silencio nunca salen del reloj, y el audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

El micrófono permanece encendido todo el día, lo que consume batería. Debajo de **Dejar de escuchar**, el reloj muestra el nivel de batería al empezar a escuchar, el nivel actual y el consumo por hora cuando han pasado 15 minutos. Al detenerlo, conserva la última lectura. Avisa a las personas que te rodean cuando esté activado.

## Si no tienes el teléfono contigo

Si no tienes el teléfono cerca, el reloj muestra **Teléfono desconectado**. Para usar **Hablar** en directo, necesitas el teléfono, y no se iniciará hasta que vuelva a conectarse. Las acciones, como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips de reuniones grabadas, se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono se reconecta. Si no se puede acceder a tu Machine, se quedan en la cola y vuelven a intentarlo.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión en el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine, el reloj lo descarta y te lo indica, en vez de enviarlo a esa otra Machine.
