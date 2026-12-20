---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (es experimental) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 67f61e319fbdac6f
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu móvil Android vinculado, sin tener que vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del móvil a través de Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el móvil, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, y la complicación **Tareas** a la esfera del reloj.

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj empieza a escuchar de inmediato y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, puedes pulsar **Deshacer** para eliminarla como si nunca la hubieras añadido. Para escribirla, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelva a estar conectado.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón lateral. Después, manténlo pulsado y pregunta. Algunas preguntas frecuentes reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj y sin recurrir a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas frases en el idioma que tenga configurado. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si dices esas mismas frases en **Añadir una tarea**, recibirás una respuesta en vez de que se cree una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón lateral para iniciar Talk en la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y entiende «hazlo» e «informa de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Talk esperará a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Talk en la barra lateral dura hasta 30 minutos e incluye una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados si los hay, y se transmite a través del móvil Android vinculado. Habla para interrumpir. El micrófono del reloj solo está activo mientras **En marcha** esté activado y el sonido no esté silenciado. El audio nunca se guarda. Una actividad en curso mantiene Talk activo aunque la pantalla esté apagada; si dices «adiós», se termina.

Si se interrumpe momentáneamente la conexión con el móvil, el reloj muestra **Reconectando…** y retoma la misma conversación de Talk. Si Talk ya está abierto en tu ordenador, el reloj te ofrece **Finalizar y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si respondes claramente que sí, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**. Es el mismo número que aparece en **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos y la app del reloj enumera todas las tareas de **Para ti** en el mismo orden que la app. Las tareas de tu Fleet y las que queden después de las primeras 100 solo aparecen en el móvil. Al final de la lista se indica cuántas hay.

Toca cualquier tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón para enviar directamente desde el reloj: solo puedes enviar a través de la lectura y confirmación de Talk, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de realizar una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del móvil esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se pedirán tareas actualizadas al móvil.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. En la pantalla aparecerá un recordatorio para avisar a las personas de la reunión de que se está grabando. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Durante la grabación, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en curso en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

El audio se transmite al móvil en clips de 30 segundos. Tu Machine lo transcribe como se explica en [Entrada de voz](voice-input.md), lo vincula a la reunión del calendario que coincida con la grabación (solo si coincide con una única reunión) y redacta notas de la reunión y tareas de seguimiento. Si no coincide con ninguna reunión, las notas se guardan como notas propias.

Cuando las notas estén listas, el móvil y el reloj mostrarán **Notas listas**. Una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión) las abrirá. Los siguientes pasos que nadie más haya asumido serán tuyos.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado para tu Machine.

## Escucha todo el día

Es una función experimental, desactivada de forma predeterminada. Solo se activa si la habilitas tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No está disponible en ningún otro sitio. Después, la pantalla principal del reloj mostrará **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece al principio de la pantalla principal, con un punto rojo, y la esfera del reloj muestra el icono de actividad en curso. Toca una vez para pausarlo y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva la voz: sonidos con el tono de alguien hablando. Cada fragmento hablado, que termina tras un minuto de silencio o al llegar a los 10 minutos, se envía a tu Machine como una grabación de reunión. Si el fragmento coincide con una reunión del calendario, se añade a las notas de esa reunión. Los demás fragmentos generan sus propias notas y tareas.

El silencio, los ruidos como el roce, los pasos o el tráfico, y los sonidos breves nunca salen del reloj. El audio de cada fragmento se elimina del reloj y del móvil cuando tu Machine lo recibe.

Después de actualizar la app o reiniciar el reloj, o si el reloj detiene la escucha para ahorrar memoria, Android no permite que la app vuelva a activar el micrófono por sí sola. En ese caso, la esfera del reloj y las notificaciones mostrarán **La escucha se detuvo tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si pausaste o detuviste la escucha, seguirá así y no se mostrará ningún aviso.

El micrófono permanece encendido todo el día, lo que consume batería. Debajo de **Dejar de escuchar**, el reloj muestra el nivel de batería al empezar a escuchar, el nivel actual y el consumo por hora cuando hayan pasado 15 minutos. Cuando dejes de escuchar, conservará esa última lectura. Avisa a quienes estén cerca cuando la función esté activada.

## Cuando no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Teléfono no conectado**. Para usar Talk en directo hace falta el móvil, así que no se iniciará hasta que vuelva a conectarse. Las acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los clips de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el móvil se reconecta. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelven a intentar enviar.

Las grabaciones pendientes nunca se eliminan automáticamente. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión en el móvil cuando lo creaste. Si ahora tienes sesión iniciada en otra Machine, el reloj lo descarta y te lo indica, en vez de enviarlo a esa otra Machine.
