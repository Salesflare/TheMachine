---
title: App de Wear OS para relojes
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: b275977e07c3c42d
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Usa la sesión iniciada de tu móvil Android vinculado, sin necesidad de vincularlo ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes se envían desde el reloj a la app del móvil mediante Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde Aplicaciones en tu teléfono.
3. Las tareas se reciben automáticamente desde el móvil, sin abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, la complicación de esfera **Tareas** y el mosaico **The Machine** (la pequeña Machine, más abajo).

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha enseguida y, cuando dejas de hablar, tu Machine añade una tarea, igual que hace **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelves a tener el móvil.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj que se activa al mantener pulsado, mantén pulsado y haz una pregunta. Algunas preguntas habituales reciben respuesta en un segundo, a partir de las tareas y reuniones que ya tienes en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué viene ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y cuándo es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en el idioma que tengas configurado. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas en **Añadir una tarea**, recibirás una respuesta en vez de que se cree una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado, para iniciar la conversación completa en el panel lateral. Revisa **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite órdenes como «hazlo» e «informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Si otra app abre The Machine, la conversación espera hasta que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación del panel lateral dura hasta 30 minutos y muestra una cuenta atrás en el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados si los hay, y se transmite a través del móvil Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está activo cuando aparece **En marcha** y no está silenciado. El audio nunca se guarda. La actividad en curso mantiene la conversación aunque se apague la pantalla, y despedirte la termina.

Si se interrumpe brevemente la conexión con el móvil, el reloj muestra **Reconectando…** y retoma la misma conversación. Si la conversación ya está abierta en el ordenador, el reloj ofrece **Terminarlo y empezar aquí**.

Al enviar por voz se aplican las mismas reglas que en tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si confirmas claramente, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses el móvil o el ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera para ver cuántas tareas hay en **Para ti**: es el mismo número que aparece en **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos y la app del reloj muestra todo lo que hay en **Para ti**, en el mismo orden que en la app. Las preguntas de tu Fleet y las tareas que superen las primeras 100 se quedan en el móvil. Al final de la lista se indica cuántas hay.

Toca una tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de **Hablar**, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del móvil está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se solicitan tareas actualizadas al móvil.

## La pequeña Machine

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo van las cosas: tranquila, con el número de tareas pendientes; de vez en cuando, pensando mientras trabaja en un **Hazlo**; contenta cuando todo está hecho; y dormida si no has iniciado sesión en el móvil o todavía no ha respondido. Tócala para abrir la app del reloj.

Si se duerme porque el móvil no ha respondido, vuelve a intentarlo automáticamente y se despierta cuando el móvil responde. No hace falta que abras la app.

En las demás esferas, nuestra complicación es **Tareas**: muestra el número de tareas pendientes y funciona con cualquier esfera.

### Esfera de The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas cuando se instala la app, pero la esfera que usas no cambia a menos que la elijas. Para usarla, pulsa **Usar la esfera de The Machine** en la parte inferior de la app del reloj, o mantén pulsada la esfera y selecciona **The Machine**. Wear OS te preguntará una vez si la app puede cambiar la esfera. Si dices que no, selecciónala desde la lista.

El botón solo aparece mientras no uses esta esfera.

La esfera muestra la hora y la fecha, la pequeña Machine en el centro con una insignia que indica las tareas pendientes y la batería en la parte inferior. La Machine forma parte de la esfera, no es una complicación que puedas cambiar. Tócala para abrir la app del reloj. Se alegra cuando todo está hecho y después descansa para ahorrar batería.

Mientras haya algo pendiente, cada vez que mires el reloj la verás haciendo algo distinto durante unos tres segundos: saludando, mirando alrededor, estirándose o leyendo. Por la mañana toma café, al final de la tarde bosteza y los fines de semana escucha música o riega una planta. Cuando quedan una o dos tareas, se balancea. De vez en cuando hay una sorpresa.

Mientras tu Machine trabaja en un **Hazlo**, más o menos una de cada tres o cuatro veces que mires el reloj la verás trabajando: escribiendo, pensando o leyendo el periódico. El número de tareas no cambia. Deja de hacerlo cuando termina el trabajo o, si tarda más, al cabo de 10 minutos.

Puedes elegir qué muestran los dos anillos laterales: al principio muestran el tiempo (o los pasos si no hay datos del tiempo) y la frecuencia cardíaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Toca un anillo para abrir su app. El anillo de frecuencia cardíaca abre la app de frecuencia cardíaca del reloj.

En la pantalla siempre activa, la esfera se vuelve gris y tenue: sin brillo, color ni movimiento. La pequeña Machine mantiene su estado de ánimo: se queda quieta en una de sus poses con su contador, se alegra o duerme. La hora, la batería, los anillos y el número de tareas se siguen actualizando.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener** y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se ha quedado el reloj sin batería, se ha reiniciado o se ha actualizado a mitad de la grabación? Las notas se crean a partir de lo grabado hasta ese momento (hasta el último medio minuto), cuando el reloj vuelva a encenderse y esté cerca del móvil. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al móvil en fragmentos de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo vincula a la reunión del calendario con la que coincide y crea notas de la reunión y tareas de seguimiento. Si coinciden varias reuniones, se prioriza una reunión con otras personas sobre una reunión a solas, y una con un enlace de Zoom, Meet o Teams sobre una que no lo tenga. Si no hay una reunión claramente identificable, las notas se guardan como personales.

Cuando las notas estén listas, el móvil y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo. Pulsa **Leer notas** para abrirlas. Si nadie más se ha encargado de un paso siguiente, te corresponde a ti.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, aparte del proveedor de IA que hayas configurado en tu Machine.

## Escuchar todo el día

Es un experimento que está desactivado de forma predeterminada. Solo puedes activarlo tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Después, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo. La esfera muestra el icono de actividad. Toca una vez para pausar y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva la voz: sonidos con el tono de una persona hablando y variaciones de tono propias de la voz. Cada fragmento de habla, que termina después de un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si el fragmento se produce durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos que se producen con pocos minutos de diferencia se agrupan en una misma conversación, con una transcripción y un conjunto de notas. Se usan en las búsquedas, Graph y la memoria, como tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, como algo que prometiste o que alguien te pidió, con la conversación como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco se envían los fragmentos con muy poca voz ni la música con pocas pausas, como mucha música pop. Se conserva el habla de un televisor o con música de fondo suave. En cambio, puede que no se conserve si se habla casi al mismo volumen que la música. El audio de cada fragmento se elimina del reloj y del móvil cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o de que el reloj la detenga para ahorrar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no se mostrará ningún aviso.

Tener el micrófono abierto consume batería, así que, mientras hay silencio, el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos, con el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de habla. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación y, de vez en cuando, hasta unos 5 segundos. De todas formas, los comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente cuando no llevas el reloj puesto, está en modo descanso o en modo cine. La pantalla principal muestra **No está en la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en una décima parte de su tamaño (si la app del móvil está actualizada) y lo envía en lotes cada pocos minutos en vez de cada 30 segundos. Si se está cargando, lo envía enseguida. Por eso, las notas pueden tardar unos minutos más.

Hay un segundo experimento adicional, `"listen_richer_notes": true`, que mejora las notas. Un fragmento solo se vincula a una reunión a la que vayas a asistir: nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se crean a partir de ella cuando termina la reunión.

Si activas esta opción, las conversaciones que no sean de una reunión reciben un título breve que indica de qué trataban, en vez de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, identifica quién ha dicho cada cosa. Tu Machine distingue las voces por sí sola: tus intervenciones aparecen como «Tú» y las demás como «Speaker 2», «Speaker 3», etc. En las notas, cada promesa se atribuye a quien la hizo. Si los invitados a la reunión o un nombre dicho en voz alta permiten identificar a alguien, las notas muestran su nombre.

Tu Machine aprende cómo suena tu voz únicamente a partir de tus propias entradas de voz. Primero, úsala durante aproximadamente un minuto en total. Lo que aprende se queda en tu Machine, y puedes borrarlo en **Ajustes**, **General**, **Tu voz**, **Eliminar**. Las voces de otras personas solo se conservan mientras se procesa el fragmento, nunca se guardan, y el audio no sale de tu Machine para este proceso. A veces las etiquetas pueden ser incorrectas, sobre todo en comentarios breves.

En **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos. Después muestra el nivel de batería al empezar a escuchar y el actual. El tiempo en el cargador no cuenta: el cálculo vuelve a empezar al quitar el reloj del cargador. Cuando dejas de escuchar, se conserva la última lectura. Avisa a quienes estén cerca cuando la función esté activada.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. **Hablar** en directo necesita el móvil y no empezará hasta que se vuelva a conectar. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los fragmentos grabados de reuniones se quedan en una cola privada del reloj y se envían automáticamente cuando el móvil vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelven a intentar enviar.

Las grabaciones pendientes nunca se eliminan automáticamente. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está pendiente pertenece a la Machine en la que habías iniciado sesión con el móvil cuando lo creaste. Si ahora has iniciado sesión en otra Machine desde el móvil, el reloj lo descarta y te lo indica, en vez de enviarlo a la otra.
