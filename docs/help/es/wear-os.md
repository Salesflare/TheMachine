---
title: App de reloj de Wear OS
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 122c7cb2dd8ed9dc
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android vinculado, sin necesidad de vincular el reloj ni iniciar sesión en él por separado.

El reloj nunca almacena la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación **Tareas** a la esfera del reloj.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué tienes que hacer: el reloj te escucha enseguida y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelvas a tener el teléfono.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj que se abre al mantener pulsado, mantén pulsado y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a una IA:

- «¿Qué tengo en mi lista?»: cuántas tareas esperan en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas con **Añadir una tarea**, recibirás la respuesta en lugar de que se conviertan en tareas.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente que se abre al mantener pulsado, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y permite decir «hazlo» e «informa de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre una tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos e incluye una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si están conectados, unos auriculares Bluetooth. Se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando **En marcha** está sin silenciar, y el audio nunca se almacena. Una actividad en curso mantiene la conversación aunque la pantalla esté apagada. Si te despides, terminará.

Si se interrumpe por un momento la conexión con el teléfono, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas de tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas esperan en **Para ti**: es el mismo número que muestra **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que superen las 100 primeras se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Toca una tarea para leer el título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay ningún botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación cuando las tareas tienen más tiempo, el reloj pide al teléfono que las actualice.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Durante la grabación, el reloj muestra un cronómetro en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en curso en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el cronómetro. **Reanudar** continúa con la misma grabación.

El audio se transmite al teléfono en fragmentos de 30 segundos. Tu Machine lo transcribe como hace con la [entrada de voz](voice-input.md), lo vincula a la reunión del calendario con la que coincide (solo si coincide con una única reunión) y redacta las notas de la reunión y las tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) incluye el resumen completo. Pulsa **Leer notas** para abrirlas. Cualquier próximo paso que nadie más haya asumido te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros ajenos al proveedor de IA que hayas configurado para tu Machine.

## Escucha todo el día

Es un experimento, desactivado por defecto. Solo puedes activarlo tú con `"wear_listen_all_day": true` en tu `config.json` de Machine. No está disponible en ningún otro sitio. Al activarlo, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera del reloj muestra el icono de actividad en curso. Tócalo una vez para pausar y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva la voz: sonidos con el tono de alguien hablando, un tono que cambia como lo hace la voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si coincide con una reunión del calendario, se añade a las notas de esa reunión.

El resto se conserva discretamente como conversaciones: los fragmentos separados por unos minutos o menos se unen en una sola conversación, con una transcripción y un conjunto de notas. Se usan en las búsquedas, en tu Graph y en la memoria, igual que tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea cuando hay un seguimiento real, como algo que prometiste o que alguien te pidió, y la conversación se usa como fuente.

El silencio, los ruidos como crujidos, pasos o tráfico, los zumbidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco sale ningún fragmento que contenga muy poca voz. El audio de cada fragmento se elimina del reloj y del teléfono en cuanto tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para ahorrar memoria, Android no permite que una app reactive el micrófono por sí sola. En ese caso, la esfera del reloj y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si lo pausaste o lo detuviste, seguirá así y no se mostrará ningún aviso.

Mantener el micrófono abierto consume batería. Por eso, mientras hay silencio, el reloj solo escucha medio segundo cada 2,5 segundos y mantiene el micrófono apagado entre medias. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierde el primer segundo de una conversación y, de vez en cuando, unos segundos. De todas formas, los comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente cuando te quitas el reloj, activas el modo descanso o el modo cine. La pantalla principal muestra **Reloj fuera de la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el gasto de datos, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en lotes cada pocos minutos, en lugar de cada 30 segundos. Si está cargándose, lo envía de inmediato. Por eso, las notas tardan unos minutos en llegar.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos. Después, muestra el nivel de batería al empezar a escuchar y el actual. El tiempo que pasa en el cargador no cuenta: el cálculo vuelve a empezar cuando quitas el reloj del cargador. Al detener la escucha, se conserva el último cálculo. Avisa a las personas que estén contigo cuando esté activada.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono desconectado**. **Hablar** en directo necesita el teléfono y no se inicia hasta que vuelva a conectarse. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los fragmentos de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono se reconecta. Si no se puede acceder a tu Machine, se quedan en la cola y vuelven a intentarlo.

Las grabaciones pendientes de envío nunca se eliminan automáticamente. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está pendiente pertenece a la Machine en la que habías iniciado sesión desde el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine desde el teléfono, el reloj lo elimina y te lo indica, en lugar de enviarlo a esa otra Machine.
