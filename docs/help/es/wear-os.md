---
title: App de reloj Wear OS
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7fb0544723333982
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android vinculado. No hace falta vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Cada solicitud va del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app del teléfono. Hasta que lleguen las primeras, el reloj muestra **Actualizando…**.
4. Si quieres, añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, además de la complicación **Tareas** en la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha enseguida y, cuando dejas de hablar, tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra su título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribirla, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj la guarda y la envía a tu Machine cuando vuelvas a tener el teléfono.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj para mantenerla pulsada y hacerle una pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a una IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué es lo siguiente?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea de la respuesta para abrirla, o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas desde **Añadir una tarea**, recibirás una respuesta en lugar de que se conviertan en una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregúntale otra cosa al asistente al mantenerlo pulsado, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite peticiones como «hazlo» y «comunica un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para conversar solo sobre esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj o, si hay auriculares Bluetooth conectados, con estos. Se transmite a través de tu teléfono Android vinculado. Habla para interrumpir. El micrófono del reloj solo está activo cuando **En marcha** está silenciado. El audio nunca se guarda. Una actividad en curso mantiene la conversación activa con la pantalla apagada. Si te despides, la conversación termina.

Si se pierde momentáneamente la conexión con el teléfono, el reloj muestra **Reconectando…** y retoma la misma conversación. Si ya tienes una conversación abierta en el ordenador, el reloj ofrece **Terminarla y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía cuando dices claramente que sí, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**. Muestra la misma cantidad que **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las tres primeras tareas y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Pulsa una tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de Talk, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del teléfono esté cerrada. Si abres la app, el mosaico o la complicación del reloj y las tareas tienen más tiempo, el reloj pide al teléfono que las actualice.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Mientras grabas, el reloj muestra un cronómetro en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en curso en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el cronómetro. **Reanudar** continúa la misma grabación.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como en la [entrada de voz](voice-input.md), lo asocia a la reunión del calendario que coincida en horario (solo si hay una única reunión) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión) contiene el resumen completo. Pulsa **Leer notas** para abrirlas. Si hay un próximo paso del que nadie más se ha encargado, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado en tu Machine.

## Escuchar todo el día

Es un experimento que está desactivado, a menos que lo actives tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Después, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo. La esfera del reloj también muestra el icono de actividad en curso. Un toque lo pausa y apaga el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva voces: sonidos con el tono de alguien hablando, que cambia como cambia el tono de una voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al llegar a los 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, Graph y la memoria, como tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, por ejemplo, algo que prometiste o que alguien te pidió, y la conversación queda como fuente.

El silencio, los ruidos como crujidos, pasos o tráfico, los zumbidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco se envía ningún fragmento que contenga muy poca voz. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Tras una actualización de la app, reiniciar el reloj o si el reloj la detiene para liberar memoria, Android no permite que una app vuelva a activar el micrófono por su cuenta. En ese caso, el reloj muestra **La escucha se ha detenido después de una actualización** (o de un reinicio) en la esfera y en las notificaciones. Un toque vuelve a iniciar la escucha. Si la pausaste o la detuviste, seguirá así y no se mostrará ningún aviso.

El micrófono permanece activo todo el día y consume batería. Para reducir el consumo, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en lotes cada pocos minutos, en lugar de cada 30 segundos. Cuando el reloj se está cargando, lo envía de inmediato. Por eso, las notas tardan unos minutos más en llegar.

Debajo de **Dejar de escuchar**, el reloj muestra el nivel de batería al empezar a escuchar, el nivel actual y el consumo por hora una vez transcurridos 15 minutos. Cuando dejas de escuchar, conserva esa última lectura. Avisa a las personas que tienes alrededor cuando la función esté activada.

## Cuando no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono desconectado**. **Hablar** en directo necesita el teléfono y no se inicia hasta que se reconecte. Las acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los clips de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono se reconecta. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar.

Las grabaciones pendientes de envío nunca se eliminan automáticamente. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión en el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
