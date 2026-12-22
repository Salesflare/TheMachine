---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 492895e17cb5d218
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Usa la sesión iniciada en tu móvil Android vinculado, sin necesidad de vincularlo ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del móvil a través de Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configurarla

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan desde el móvil automáticamente, sin tener que abrir la app del móvil. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación de esfera **Tareas**.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj empieza a escuchar enseguida y, cuando dejas de hablar, tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj la guarda y la envía a tu Machine cuando vuelvas a tener el móvil a mano.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj que se abre al mantener pulsado el botón. Mantenlo pulsado y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj y sin llamar a una IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas frases en su propio idioma. Pulsa una tarea de la respuesta para abrirla, o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla desde ahí. Si haces las mismas preguntas con **Añadir una tarea**, recibirás una respuesta en vez de que se añadan como tareas.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» y «notificar un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, la conversación espera hasta que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados si los hay, y se transmite a través del móvil Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo mientras **En marcha** y sin silenciar, y el audio nunca se guarda. Una actividad en curso mantiene la conversación activa con la pantalla apagada. Si te despides, la conversación termina.

Si se interrumpe un momento la conexión con el móvil, el reloj muestra **Reconectando…** y retoma la misma conversación. Si ya tienes abierta la conversación en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo lo envía si das una confirmación clara, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera para ver cuántas tareas hay en **Para ti**: la app muestra el mismo número en **Para ti**. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las tres primeras, y la app del reloj muestra toda la lista de **Para ti** en el mismo orden que la app. Las consultas de tu Fleet y las tareas que superen las primeras 100 se quedan en el móvil. Al final de la lista se indica cuántas hay.

Pulsa una tarea para leer el título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar a través de la lectura y confirmación de Hablar, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía las tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del móvil esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se le pide al móvil que envíe las más recientes.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activa. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se quedó el reloj sin batería, se reinició o se actualizó durante la grabación? Las notas incluirán lo grabado hasta ese momento (hasta el último medio minuto) cuando el reloj vuelva a estar encendido y cerca del móvil. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al móvil en clips de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo vincula a la reunión del calendario con la que coincide y redacta notas de la reunión y tareas de seguimiento. Si coinciden varias reuniones, se da prioridad a una con otras personas frente a una en solitario, y a una con un enlace de Zoom, Meet o Teams frente a una sin enlace. Si no hay una única reunión clara, las notas se guardan como propias.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) que incluye el resumen completo. Pulsa **Leer notas** para abrirlo. Si nadie más se ha encargado de un siguiente paso, te corresponde a ti.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros fuera del proveedor de IA configurado para tu Machine.

## Escuchar durante todo el día

Es un experimento que está desactivado de forma predeterminada. Solo se activa si lo habilitas con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Después, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera muestra el icono de actividad. Un toque lo pausa y apaga el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva voz: sonidos con el tono de una persona hablando, que cambia como lo hace una voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al llegar a los 10 minutos, se envía a tu Machine. Si un fragmento ocurre durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se usan en las búsquedas, tu Graph y la memoria, igual que el resto de tus fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, como algo que prometiste o que alguien te pidió, y la conversación queda como fuente.

El silencio, los ruidos como el de algo que se arruga, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco lo hace un fragmento con apenas algo de voz, ni la música que casi no tiene pausas, como mucha música pop. Las conversaciones de la televisión o con música suave de fondo se conservan. Si la conversación ocurre sobre música casi igual de alta, puede que no se conserve. El audio de cada fragmento se elimina del reloj y del móvil en cuanto tu Machine lo recibe.

Después de actualizar la app o reiniciar el reloj, o si el reloj detiene la escucha para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. El reloj muestra entonces **La escucha se ha detenido tras una actualización** (o tras un reinicio) en la esfera y en las notificaciones. Toca una vez para volver a empezar a escuchar. Si lo pausaste o detuviste, seguirá así y no se mostrará ningún aviso.

Tener el micrófono abierto consume batería, así que cuando no hay ruido el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos y mantiene el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto oye algo que podría ser una voz, mantiene el micrófono encendido hasta que termina ese fragmento de conversación. Por eso, suele perderse el primer o los dos primeros segundos de una conversación, y de vez en cuando hasta unos 5 segundos. De todas formas, los comentarios breves nunca se conservaban.

El micrófono también se apaga automáticamente cuando te quitas el reloj, activas el modo descanso o el modo cine. La pantalla principal muestra **Fuera de la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del móvil está actualizada) y lo envía en lotes cada pocos minutos en vez de cada 30 segundos. Si el reloj está cargando, lo envía enseguida. Por eso, las notas pueden tardar unos minutos en llegar.

Un segundo experimento adicional, `"listen_richer_notes": true`, hace que las notas sean más completas. Los fragmentos solo se vinculan a una reunión a la que vayas a asistir: nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si la reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de esa transcripción cuando termina la reunión.

Si está activado, una conversación que no ocurra durante una reunión tendrá un título breve que indica de qué iba, en lugar de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, indica quién ha dicho cada cosa. Tu Machine distingue las voces por sí sola: tus intervenciones aparecen como «Tú» y las de otras personas como «Interlocutor 2», «Interlocutor 3» y así sucesivamente. Las notas atribuyen cada promesa a quien la hizo. Si los invitados a la reunión o un nombre pronunciado en voz alta permiten identificar a alguien, las notas usarán su nombre.

Solo aprende cómo suenas a partir de tus propias grabaciones de voz. Primero, úsala durante un minuto en total aproximadamente. Lo que aprende se queda en tu Machine, y puedes borrarlo desde **Ajustes**, **General**, **Tu voz**, **Eliminar**. Las otras voces solo se conservan mientras se procesa un fragmento. Nunca se guardan, y para esto no sale ningún audio de tu Machine. A veces las etiquetas pueden ser incorrectas, sobre todo en comentarios breves.

En **Dejar de escuchar**, el reloj muestra el consumo por hora una vez transcurridos 15 minutos, y después el nivel de batería al empezar a escuchar y el nivel actual. El tiempo en el cargador no cuenta: la medición vuelve a empezar al quitar el reloj del cargador. Cuando detengas la escucha, se conservará la última medición. Avisa a las personas que te rodean cuando esté activada.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. **Hablar** en directo requiere el móvil y no se inicia hasta que se vuelva a conectar. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips de reuniones grabadas se guardan en el reloj de forma privada y se envían automáticamente cuando el móvil se vuelve a conectar. Si no se puede acceder a tu Machine, se quedan en cola y vuelven a intentarlo.

Una grabación pendiente de envío nunca se elimina automáticamente. En **Grabar reunión** aparece junto con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está en cola pertenece a la Machine en la que habías iniciado sesión en el móvil cuando lo creaste. Si ahora has iniciado sesión en otra Machine desde el móvil, el reloj lo descarta y te lo indica, en vez de enviarlo a esa otra Machine.
