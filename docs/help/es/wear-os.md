---
title: App de reloj para Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7df6d003d5662a48
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en el móvil Android vinculado, sin necesidad de vincularlo ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, las cookies ni las credenciales. Todas las solicitudes van del reloj a la app del móvil a través de la capa de datos Wearable de Google, y el móvil se comunica con tu Machine.

## Configurarla

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde Apps en tu teléfono.
3. Las tareas llegan solas desde el móvil, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas** y la complicación de esfera **Tareas**.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha al instante y, cuando dejas de hablar, tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca se hubiera añadido. Para escribir en su lugar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj la guarda y la envía a tu Machine cuando vuelvas a tener el móvil.

## Respuestas al instante

Configura The Machine como app de asistente digital del reloj para mantenerla pulsada y hacerle una pregunta. Algunas preguntas habituales reciben respuesta en un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas tienes en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta que hagas inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces las mismas preguntas en **Añadir una tarea**, recibirás la respuesta en lugar de que se conviertan en una tarea.

## Hablar en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente al mantener pulsado el botón, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y entiende «hazlo» y «notifica un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar esperará a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay, y se transmite a través del móvil Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando se muestra **En marcha** y no está silenciado. El audio nunca se guarda. La actividad en curso mantiene Hablar activo con la pantalla apagada; di adiós para terminar.

Si se interrumpe momentáneamente la conexión con el móvil, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminar y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o en el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas tienes en **Para ti**: es el mismo número que aparece en **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que superen las 100 primeras se quedan en el móvil; al final de la lista se indica cuántas hay.

Toca una tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay ningún botón para enviar directamente desde el reloj. Solo puedes enviar desde Hablar, después de que se lea el contenido y lo confirmes, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del móvil esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se piden otras nuevas al móvil.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al móvil en clips de 30 segundos. Tu Machine lo transcribe como se explica en [Entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que coincida en horario (solo si coincide con una), y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como tuyas.

Cuando las notas estén listas, el móvil y el reloj mostrarán **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo. Pulsa **Leer notas** para abrirlas. Si hay un siguiente paso que nadie más se ha encargado de hacer, te corresponde a ti.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA que hayas configurado para tu Machine.

## Escuchar todo el día

Es un experimento, desactivado a menos que lo actives tú con `"wear_listen_all_day": true` en tu `config.json` de Machine. No está disponible en ningún otro sitio. Al activarlo, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera del reloj muestra el icono de actividad. Toca una vez para pausar y apagar el micrófono. **Dejar de escuchar** termina la escucha.

El reloj solo conserva voz: sonido con el tono de alguien hablando. Cada fragmento de voz, que termina tras un minuto de silencio o al llegar a 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, en tu Graph y en la memoria, como las demás fuentes, pero no crean una tarea de «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, como algo que prometiste o que alguien te pidió, con la conversación como fuente.

El silencio, los ruidos como el roce de algo, los pasos o el tráfico, y los sonidos breves nunca salen del reloj. El audio de cada fragmento se elimina del reloj y del móvil cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera del reloj y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no se mostrará ningún aviso.

El micrófono permanece activo todo el día, lo que consume batería. Debajo de **Dejar de escuchar**, el reloj muestra el nivel de batería al empezar a escuchar, el nivel actual y el consumo por hora cuando hayan pasado 15 minutos. Cuando pares, conservará la última lectura. Avisa a las personas que estén cerca cuando esté activado.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. Hablar en directo necesita el móvil y no se iniciará hasta que se vuelva a conectar. Acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los clips de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el móvil se reconecta. Si no se puede conectar con tu Machine, se quedan en la cola y vuelven a intentarlo.

Las grabaciones pendientes de envío nunca se eliminan solas. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté en espera pertenece a la Machine en la que habías iniciado sesión desde el móvil al crearlo. Si ahora has iniciado sesión en otra Machine desde el móvil, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
