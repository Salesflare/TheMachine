---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (en fase experimental) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 915091cccd249be4
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu teléfono Android vinculado, sin necesidad de vincular el reloj por separado ni iniciar sesión en él.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación **Tareas** a la esfera del reloj.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Pulsa el botón y di qué hay que hacer: el reloj empieza a escuchar enseguida y, cuando dejas de hablar, tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra su título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en su lugar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj la guarda y la envía a tu Machine cuando vuelvas a tener el teléfono contigo.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, mantén pulsado el botón y haz una pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué hay en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión dentro de las 24 horas siguientes y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en el idioma que tengas configurado. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si dices estas mismas preguntas en **Añadir una tarea**, recibirás la respuesta en lugar de que se añadan como tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón, para iniciar Hablar en la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite las instrucciones «hazlo» e «informa de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera hasta que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si tienes unos, auriculares Bluetooth conectados. Se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo mientras se muestra **En marcha** y no está silenciado; el audio nunca se guarda. Una actividad en curso mantiene Hablar activo con la pantalla apagada. Si te despides, Hablar termina.

Si se interrumpe por un momento la conexión con el teléfono, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como leídos. Puedes leerlos desde el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: es el mismo número que muestra **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas sobre tu Fleet y las tareas que superen las 100 primeras se quedan en el teléfono; al final de la lista se indica cuántas hay.

Toca una tarea para leer su título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj: solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación cuando las tareas tienen más tiempo, el reloj pide otras actualizadas al teléfono.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Durante la grabación, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera, durante un máximo de 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa con la misma grabación.

El audio se transmite al teléfono en fragmentos de 30 segundos. Tu Machine lo transcribe como hace con la [entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que coincide con la grabación y escribe notas y tareas de seguimiento. Si coinciden varias reuniones, tiene prioridad una reunión con otras personas frente a una a solas, y una con un enlace de Zoom, Meet o Teams frente a una sin enlace. Si no hay una reunión claramente identificable, las notas se guardan como propias.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de la grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo, y **Leer notas** las abre. Si nadie más se encarga de un próximo paso, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros ajenos al proveedor de IA que hayas configurado en tu Machine.

## Escucha todo el día

Es una función experimental, desactivada de forma predeterminada. Solo puedes activarla tú con `"wear_listen_all_day": true` en los `config.json` de tu Machine. No se ofrece en ningún otro sitio. Al activarla, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera del reloj muestra el icono de actividad. Toca una vez para pausarlo y apagar el micrófono. **Dejar de escuchar** termina la escucha.

El reloj solo guarda voces: sonidos con el tono de alguien hablando, que cambia como cambia el tono de una voz. Cada fragmento de voz, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, tu Graph y la memoria, como las demás fuentes, pero no crean una tarea «Notas de la grabación». Solo se crea una tarea cuando hay un seguimiento real, por ejemplo, algo que prometiste o que alguien te pidió, y la conversación queda como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o una nevera, y los sonidos breves nunca salen del reloj. Tampoco sale un fragmento que contenga muy poca voz o música que apenas pare, como mucha música pop. Se guarda una conversación de la tele o con música suave de fondo; puede que no se guarde si la voz se oye casi al mismo volumen que la música. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera del reloj y las notificaciones muestran **La escucha se detuvo tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si la pausaste o la detuviste, se queda así y no se muestra ningún aviso.

Dejar el micrófono abierto consume batería, así que cuando no hay ruido el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos, con el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto oye algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación, y a veces hasta unos 5. De todos modos, esos comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente cuando no llevas el reloj puesto, está en modo descanso o en modo cine. La pantalla principal muestra **Reloj fuera de la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**, y la escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el coste de envío, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si tienes la app del teléfono actualizada) y lo envía en lotes cada pocos minutos en lugar de cada 30 segundos, o enseguida si el reloj se está cargando. Por eso, las notas tardan unos minutos en llegar.

Hay otra función experimental adicional, `"listen_richer_notes": true`, que genera notas más completas. Un fragmento solo se añade a una reunión a la que vas a asistir: nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en el que no participas ni a un bloque de concentración. Si esa reunión tiene una transcripción propia, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella cuando termina la reunión.

Si la activas, las conversaciones que no formen parte de una reunión reciben un título breve que describe el tema, en lugar de «Conversación».

Una tercera función experimental, `"listen_voice_labels": true`, identifica quién ha dicho cada cosa. Tu Machine distingue a los participantes: tus intervenciones aparecen como «Tú» y las de los demás como «Participante 2», «Participante 3», etc. Además, en las notas cada promesa se atribuye a quien la hizo. Si los invitados a la reunión o un nombre dicho en voz alta permiten identificar claramente a alguien, las notas muestran su nombre.

Tu Machine aprende cómo suena tu voz solo a partir de tu propia entrada de voz: úsala primero durante aproximadamente un minuto en total. Lo que aprende se queda en tu Machine, y **Ajustes**, **General**, **Tu voz**, **Eliminar** lo borra. Las voces de otras personas solo se conservan mientras se procesa el fragmento y nunca se guardan. Para esto, el audio no sale de tu Machine. A veces las etiquetas pueden ser incorrectas, sobre todo en comentarios breves.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos, seguido del nivel de batería al empezar a escuchar y el nivel actual. El tiempo que pasa en el cargador no cuenta: la medición se reinicia cuando quitas el reloj del cargador. Al detener la escucha, se conserva la última medición. Avisa a quienes estén cerca cuando la función esté activada.

## Cuando no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono sin conexión**. Hablar en directo requiere el teléfono y no se inicia hasta que vuelva a conectarse. Acciones como **Añadir una tarea**, **Marcar como hecha** y **Posponer**, además de los fragmentos de reuniones grabadas, se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, las acciones se quedan en la cola y se vuelven a intentar.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que tenía sesión iniciada el teléfono cuando lo creaste. Si ahora el teléfono tiene iniciada una sesión en otra Machine, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
