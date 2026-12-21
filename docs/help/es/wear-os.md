---
title: App para Wear OS
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (es un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 0d3f6cbaac4b34d6
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android emparejado. No hace falta emparejar ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha de inmediato y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en vez de hablar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelva a estar conectado al teléfono.

## Respuestas al instante

Configura The Machine como app de asistente digital del reloj. Mantén pulsado el botón y haz una pregunta. Algunas preguntas frecuentes reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué es lo siguiente?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** de inmediato, así que vuelve a hacerla ahí. Si haces las mismas preguntas en **Añadir una tarea**, el reloj te responde en vez de crear una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente al mantener pulsado el botón, para iniciar la conversación completa de Talk en la barra lateral. Revisa **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite órdenes como «hazlo» y «notifica un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Talk en la barra lateral dura hasta 30 minutos e incluye una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si están conectados, unos auriculares Bluetooth. Se transmite a través del teléfono Android emparejado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando aparece **En marcha** y no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Talk activo con la pantalla apagada. Si te despides, la conversación termina.

Si se interrumpe brevemente la conexión con el teléfono, el reloj muestra **Reconectando…** y retoma la misma conversación de Talk. Si Talk ya está abierto en tu ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta el borrador completo (destinatarios, Cc, Cco, asunto, archivos y texto); solo se envía si das un sí claro; **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz; y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: es el mismo número que aparece en **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las tres primeras tareas, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas posteriores a las 100 primeras se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Pulsa una tarea para leer su título, el resumen de una línea y la fecha de vencimiento («Vence mañana», «Vence el jue»). Luego pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón para enviar directamente desde el reloj. El envío solo se hace después de leer y confirmar en Talk, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones según un temporizador. El teléfono envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj emparejado, aunque la app del teléfono esté cerrada. Si abres la app del reloj, el mosaico o la complicación cuando las tareas tienen más tiempo que eso, el reloj pide al teléfono que las actualice.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que vas a grabar. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Durante la grabación, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como se explica en [Entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que coincide con la grabación (solo si coincide exactamente con una) y crea notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión), que incluye el resumen completo. Pulsa **Leer notas** para abrirlas. Si nadie más se encarga de un siguiente paso, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que recibió cada clip. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado en tu Machine.

## Escucha durante todo el día

Es un experimento, desactivado a menos que lo actives tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No está disponible en ningún otro sitio. Al activarlo, aparece **Escuchar todo el día** en la pantalla principal del reloj.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, junto a un punto rojo, y la esfera muestra el icono de actividad. Pulsa una vez para pausarlo y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva la voz: sonidos con el tono de alguien hablando y que varía como lo hace una voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

Los demás fragmentos se guardan discretamente como conversaciones. Los que están separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se usan en las búsquedas, tu Graph y la memoria, como tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, por ejemplo, algo que prometiste hacer o que alguien te pidió, y se usa la conversación como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o una nevera, y los sonidos breves nunca salen del reloj. Tampoco se envía un fragmento que solo contenga un poco de voz, ni música con pocas pausas, como mucha música pop. Se conserva la conversación que sale de un televisor o que tiene música suave de fondo; si la música suena casi tan alta como la conversación, es posible que no se conserve. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera y las notificaciones muestran **La escucha se detuvo tras una actualización** (o tras un reinicio). Pulsa una vez para volver a escuchar. Si la pausaste o detuviste, seguirá así y no aparecerá ningún aviso.

Un micrófono abierto consume batería, así que, cuando no hay ruido, el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos, y mantiene el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación y, a veces, hasta unos 5. De todos modos, los comentarios breves nunca se conservaban.

El micrófono también se apaga automáticamente cuando te quitas el reloj, activas el modo hora de dormir o el modo cine. La pantalla principal muestra entonces **Sin el reloj puesto: micrófono apagado** o **Modo hora de dormir: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te lo quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en lotes cada pocos minutos, en lugar de cada 30 segundos. Si está cargándose, lo envía de inmediato. Por eso, las notas pueden tardar unos minutos más.

Un segundo experimento, `"listen_richer_notes": true`, mejora las notas. Un fragmento solo se añade a una reunión a la que vayas a asistir: nunca a una que hayas rechazado, a la de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se crean a partir de ella cuando termina la reunión.

En **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos y, después, el nivel de batería al empezar a escuchar y el nivel actual. El tiempo en el cargador no cuenta: la medición vuelve a empezar cuando quitas el reloj del cargador. Cuando dejas de escuchar, se conserva la última medición. Avisa a las personas que tienes cerca cuando esté activado.

## Cuando no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono no conectado**. **Hablar** en directo necesita el teléfono y no empieza hasta que se reconecta. Las acciones como **Añadir una tarea**, **Marcar como hecho** y **Posponer**, así como los clips de reuniones grabados, se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelve a intentar enviarlos.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que tenías iniciada la sesión del teléfono cuando lo creaste. Si ahora tienes iniciada la sesión en otra Machine desde el teléfono, el reloj lo elimina y te lo indica en vez de enviarlo a esa Machine.
