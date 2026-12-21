---
title: App de The Machine para Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj con Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 80e4443b71158df6
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Usa la sesión iniciada en tu móvil Android vinculado. No hace falta vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, las cookies ni las credenciales. Cada solicitud va del reloj a la app del móvil a través de la capa de datos para dispositivos Wearable de Google, y el móvil se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj con Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan desde el móvil automáticamente, sin abrir la app del teléfono. Hasta que lleguen las primeras, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación **Tareas** de la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Pulsa el botón y di lo que hay que hacer: el reloj te escucha al instante y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelva a estar conectado.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, mantén pulsado ese botón y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, con las tareas y reuniones que ya están en el reloj, sin llamar a una IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué viene ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión dentro de las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla, o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** al instante, así que vuelve a hacerla allí. Si haces estas mismas preguntas con **Añadir una tarea**, recibirás una respuesta en lugar de que se conviertan en una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregunta otra cosa al asistente al mantener pulsado el botón, para iniciar la conversación completa de la barra lateral. Revisa **Para ti** tarea por tarea, lee y cambia borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite órdenes como «hazlo» y «notifica un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás en el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados si los hay, y se transmite a través del móvil Android vinculado. Habla para interrumpir. El micrófono del reloj solo está activo mientras aparece **En marcha** y no está silenciado, y el audio nunca se guarda. Una actividad en curso mantiene la conversación mientras la pantalla está apagada. Si te despides, la conversación termina.

Si se pierde la conexión con el móvil por un momento, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si la conversación ya está abierta en el ordenador, el reloj ofrece **Terminarla y empezar aquí**.

El envío por voz sigue las mismas reglas de tu Machine: se lee en voz alta el borrador completo (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o el ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o el ordenador.

## Tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: la app muestra el mismo número en **Para ti**. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las 3 primeras tareas, y la app del reloj muestra todo lo que hay en **Para ti**, en el mismo orden que la app. Las preguntas a tu Fleet y las tareas que superen las 100 primeras se quedan en el móvil. Al final de la lista se indica cuántas hay.

Toca cualquier tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón directo para enviar en el reloj. Solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía las tareas nuevas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del móvil está cerrada. Si las tareas tienen más tiempo, al abrir la app del reloj, el mosaico o la complicación, se piden otras nuevas al móvil.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en curso en la esfera, hasta un máximo de 2 horas de grabación. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al móvil en clips de 30 segundos. Tu Machine lo transcribe como se explica en [entrada de voz](voice-input.md), lo asocia a la reunión del calendario con la que coincide (solo si coincide con una), y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo, y **Leer notas** las abre. Si hay un próximo paso que nadie más ha asumido, se te asigna a ti.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, fuera del proveedor de IA que hayas configurado para tu Machine.

## Escuchar todo el día

Es un experimento que está desactivado, a menos que lo actives tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Después, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, junto a un punto rojo. La esfera del reloj también muestra el icono de actividad en curso. Un toque lo pausa y apaga el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva voces: sonidos con el tono de una persona hablando, cuyo tono cambia como el de una voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se unen en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, tu Graph y la memoria, como tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, como algo que prometiste o que alguien te pidió, con la conversación como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, un zumbido constante como el de un ventilador o una nevera, y los sonidos breves nunca salen del reloj. Tampoco se envía un fragmento con apenas voz ni música con pocas pausas, como mucha música pop. Se conserva una conversación que suene en la tele o que tenga música suave de fondo; si la música suena casi tan alta como la conversación, puede que no se conserve. El audio de cada fragmento se elimina del reloj y del móvil en cuanto tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o de que el reloj la detenga para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera del reloj y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Toca una vez para volver a empezar a escuchar. Si lo pausaste o lo detuviste, seguirá así y no se mostrará ningún aviso.

El micrófono consume batería, así que, cuando todo está en silencio, el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos, con el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación, y a veces hasta unos 5. De todas formas, los comentarios breves nunca se guardan.

El micrófono también se apaga automáticamente cuando el reloj no está en la muñeca, está en modo descanso o en modo cine. La pantalla principal muestra **Fuera de la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes indican a las apps cuándo te lo quitas.

Para reducir el consumo de datos, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del móvil está actualizada) y lo envía en lotes cada pocos minutos, en lugar de cada 30 segundos, o de inmediato si está cargando. Por eso, las notas tardan unos minutos más en llegar.

Un segundo experimento, `"listen_richer_notes": true`, mejora las notas. Un fragmento solo se asocia a una reunión a la que vayas a asistir: nunca a una que hayas rechazado, a la de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene su propia transcripción de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de esa transcripción, una vez terminada la reunión.

Si lo activas, una conversación fuera de una reunión recibe un título breve que explica de qué trataba, en lugar de «Conversación».

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos, y después el nivel de batería al empezar a escuchar y el nivel actual. El tiempo conectado al cargador no cuenta: el cálculo se reinicia al quitar el reloj del cargador. Cuando dejas de escuchar, conserva la última lectura. Avisa a las personas de tu entorno cuando esté activado.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. Hablar en directo necesita el móvil y no se inicia hasta que vuelva a conectarse. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips grabados de reuniones se quedan en una cola privada del reloj y se envían automáticamente cuando el móvil se vuelve a conectar. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está pendiente pertenece a la Machine en la que habías iniciado sesión en el móvil cuando lo creaste. Si ahora has iniciado sesión en otra Machine, el reloj lo descarta y te lo indica, en lugar de enviarlo allí.
