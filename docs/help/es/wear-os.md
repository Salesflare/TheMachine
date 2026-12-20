---
title: App de The Machine para Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día desde un reloj Wear OS (función experimental).
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: bba8e55fd4e6ab49
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu teléfono Android vinculado, sin necesidad de vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en el reloj Wear OS e instala The Machine desde Aplicaciones en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Si quieres, añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Pulsa el botón y di lo que tienes que hacer: el reloj empieza a escuchar enseguida y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que hace **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en vez de hablar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, la tarea se queda en el reloj y se envía a tu Machine cuando vuelva a estar conectado.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj que se abre al mantener pulsado el botón. Manténlo pulsado y haz una pregunta. Algunas preguntas habituales reciben respuesta en alrededor de un segundo, usando las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué viene ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la siguiente reunión en las próximas 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas desde **Añadir una tarea**, recibirás una respuesta en vez de que se conviertan en tareas.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente que se abre al mantener pulsado el botón, para iniciar Talk en la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite instrucciones como «hazlo» e «informa de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Talk en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj, o con los auriculares Bluetooth conectados, si los hay, y se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo mientras se muestra **En marcha** y no está silenciado; el audio nunca se guarda. Una actividad en curso mantiene Talk activo aunque la pantalla esté apagada. Si dices adiós, la conversación termina.

Si se pierde por un momento la conexión con el teléfono, el reloj muestra **Reconectando…** y reanuda la misma conversación de Talk. Si Talk ya está abierto en tu ordenador, el reloj ofrece **Terminar y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía tras un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan hasta que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**. El número es el mismo que muestra **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las consultas de tu Fleet y las tareas que estén después de las primeras 100 se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Toca una tarea para leer el título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar desde Talk, después de que lea el contenido y lo confirmes, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones según un temporizador. El teléfono envía tareas nuevas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del teléfono esté cerrada. Si abres la app del reloj, el mosaico o la complicación cuando las tareas tienen más tiempo, se pedirán tareas nuevas al teléfono.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. Aparecerá un recordatorio para avisar a las personas de la reunión de que se está grabando. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Durante la grabación, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al teléfono en fragmentos de 30 segundos. Tu Machine lo transcribe como lo hace con la [entrada de voz](voice-input.md), lo vincula a la reunión del calendario que coincida con ese horario (solo si coincide exactamente una) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como personales.

Cuando las notas estén listas, el teléfono y el reloj mostrarán **Notas listas**. Se creará una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo. Pulsa **Leer notas** para abrirlas. Si hay un próximo paso del que nadie más se haya encargado, se te asignará a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado en tu Machine.

## Escuchar todo el día

Es una función experimental, desactivada de forma predeterminada. Actívala tú mismo con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro lugar. Al activarla, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera del reloj muestra el icono de actividad. Toca una vez para pausarlo y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva voces: sonidos con el tono de una persona hablando y que varían como lo hace la voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al llegar a 10 minutos, se envía a tu Machine. Si coincide con una reunión del calendario, se añade a las notas de esa reunión.

Los demás fragmentos se guardan en segundo plano como conversaciones: los que estén separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se usan en las búsquedas, en tu Graph y en la memoria, igual que tus otras fuentes, pero no crean una tarea «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, por ejemplo, algo que prometiste o que alguien te pidió, y la conversación queda como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o un frigorífico y los sonidos breves nunca salen del reloj. Tampoco se envía un fragmento que apenas contenga voz ni música con pocas pausas, como mucha música pop. Se conserva una conversación que suene en la tele o que tenga música suave de fondo; si la música suena casi tan alta como las voces, puede que no se conserve. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o de que el reloj la detenga para liberar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera del reloj y las notificaciones muestran **La escucha se detuvo tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no se mostrará ningún aviso.

Tener el micrófono abierto consume batería, así que cuando no hay ruido el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos, con el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto detecta algo que podría ser una voz, mantiene el micrófono encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación y, a veces, hasta unos 5. Los comentarios breves no se guardaban de todos modos.

El micrófono también se apaga automáticamente cuando el reloj no está en la muñeca o está en modo de dormir o de cine. La pantalla principal muestra **Fuera de la muñeca: micrófono apagado** o **Modo de dormir: micrófono apagado**, y la escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes indican a las apps cuándo te lo quitas.

Para reducir el consumo de datos, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en bloques cada pocos minutos, en vez de cada 30 segundos. Si está cargándose, lo envía de inmediato. Por eso, las notas pueden tardar unos minutos en llegar.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo de batería por hora cuando han pasado 15 minutos, y después el nivel de batería que había al empezar a escuchar y el actual. El tiempo en el cargador no cuenta: la medición se reinicia cuando quitas el reloj del cargador. Cuando paras, se conserva la última medición. Avisa a las personas que te rodean cuando la función esté activada.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono desconectado**. **Hablar** en directo requiere el teléfono y no se inicia hasta que se restablezca la conexión. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los fragmentos de reuniones grabadas se quedan guardados en el reloj y se envían automáticamente cuando se vuelve a conectar el teléfono. Si no se puede acceder a tu Machine, se quedan en espera y se vuelve a intentar enviarlas.

Una grabación pendiente de envío nunca se elimina automáticamente. En **Grabar reunión** aparece con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión desde el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine desde el teléfono, el reloj lo elimina y te lo indica, en vez de enviarlo a esa otra Machine.
