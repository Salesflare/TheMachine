---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (es un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: c5b2e0215267dc3c
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android enlazado, sin necesidad de enlazar el reloj ni iniciar sesión por separado.

El reloj nunca guarda la dirección de tu Machine, las cookies ni las credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de la capa de datos Wearable de Google, y el teléfono se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Aplicaciones en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación de esfera **Tareas**.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué tienes que hacer. El reloj empieza a escuchar enseguida y, cuando dejas de hablar, tu Machine añade lo que has dicho como tarea, igual que al usar **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, la tarea se queda en el reloj y se envía a tu Machine cuando vuelves a tener el teléfono.

## Respuestas al instante

Configura The Machine como asistente digital del reloj, mantén pulsado el botón del asistente y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a una IA:

- «¿Qué tengo en mi lista?»: cuántas tareas tienes en **Para ti** y las tres primeras.
- «¿Qué viene ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión en las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si dices esas mismas frases al usar **Añadir una tarea**, recibirás una respuesta en lugar de crear una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregunta otra cosa al asistente manteniendo pulsado el botón, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y responde a «hazlo» e «informar de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj, o con los auriculares Bluetooth conectados, si los hay, y se transmite a través del teléfono Android enlazado. Habla para interrumpir. El micrófono del reloj solo está activo mientras la conversación está **En marcha** y sin silenciar, y el audio nunca se guarda. Una actividad en curso permite que la conversación continúe con la pantalla apagada. Si dices adiós, termina.

Si se pierde la conexión con el teléfono por un momento, el reloj muestra **Reconectando…** y retoma la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas de tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía cuando das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas tienes en **Para ti**. Es el mismo número que aparece en **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las 3 primeras tareas, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que estén más allá de las primeras 100 se quedan en el teléfono. Al final de la lista se muestra cuántas hay.

Pulsa una tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía las tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj enlazado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación cuando las tareas tienen más tiempo, el teléfono buscará tareas actualizadas.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que informes a las personas de la reunión de que estás grabando. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en curso en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como se explica en [Entrada por voz](voice-input.md), lo asocia a la reunión del calendario que coincida con ese intervalo (solo si coincide con una única reunión) y redacta las notas de la reunión y las tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**, y se abre la tarea **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión). Si nadie más se encarga de un siguiente paso, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado para tu Machine.

## Escucha durante todo el día

Es un experimento que está desactivado, a menos que lo actives tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Después, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera muestra el icono de actividad en curso. Púlsalo una vez para pausar y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva la voz: sonidos con el tono de alguien hablando. Cada fragmento de voz, que termina tras un minuto de silencio o al llegar a los 10 minutos, se envía a tu Machine. Si el fragmento ocurre durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, tu Graph y la memoria, como el resto de tus fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, por ejemplo, algo que prometiste hacer o que alguien te pidió, y la conversación se guarda como fuente.

El silencio, los ruidos como el roce de algo, los pasos o el tráfico, y los sonidos breves nunca salen del reloj. El audio de cada fragmento se elimina del reloj y del teléfono en cuanto tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Púlsalo una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no se mostrará ningún aviso.

El micrófono permanece encendido todo el día y consume batería. Debajo de **Dejar de escuchar**, el reloj muestra el nivel de batería al empezar a escuchar, el nivel actual y el consumo por hora una vez transcurridos 15 minutos. Después de detener la escucha, conserva la última lectura. Avísales a las personas que te rodean cuando esté activada.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono sin conexión**. Hablar **En marcha** necesita el teléfono y no empezará hasta que se vuelva a conectar. Las acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los clips de reuniones grabadas se quedan en el reloj, de forma privada, y se envían automáticamente cuando el teléfono se vuelve a conectar. Si no se puede acceder a tu Machine, se quedan en cola y se vuelven a enviar más tarde.

Las grabaciones pendientes de envío nunca se eliminan automáticamente. **Grabar reunión** las muestra junto con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté en cola pertenece a la Machine con la que habías iniciado sesión en el teléfono al crearlo. Si ahora tienes iniciada sesión en otra Machine en el teléfono, el reloj lo elimina y te lo indica, en lugar de enviarlo a esa Machine.
