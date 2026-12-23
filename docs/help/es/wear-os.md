---
title: App de Wear OS para el reloj
area: getting-started
summary: Añade tareas con la voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (un experimento) desde un reloj con Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 5c96d37e0123a5e6
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu teléfono Android vinculado. No hace falta vincular el reloj ni iniciar sesión por separado.

El reloj nunca almacena la dirección, las cookies ni las credenciales de tu Machine. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas**, la complicación **Tareas** para la esfera del reloj y el mosaico **The Machine** (la Machine pequeña, más abajo).

## Añade una tarea con la voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di lo que hay que hacer: el reloj te escucha enseguida y, cuando dejas de hablar, tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribirla, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj la guarda y la envía a tu Machine cuando vuelves a tener el teléfono contigo.

## Respuestas al instante

Configura The Machine como asistente digital del reloj para mantener pulsado el botón, manténlo pulsado y haz una pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin recurrir a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión en las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea en la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta abre **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas desde **Añadir una tarea**, recibirás una respuesta en vez de crear una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón, para iniciar la conversación completa de Talk en la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite órdenes como «hazlo» e «informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Cuando otra app abre The Machine, Talk espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para conversar solo sobre esa tarea (hasta 10 minutos; Talk en la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio se graba con el micrófono y el altavoz del reloj o, si tienes auriculares Bluetooth conectados, con ellos. Se transmite a través del teléfono Android vinculado. Habla para interrumpir. El micrófono del reloj solo está activado cuando Talk está **En marcha** y no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Talk activo con la pantalla apagada. Si te despides, la conversación termina.

Si se interrumpe por un momento la conexión con el teléfono, el reloj muestra **Reconectando…** y retoma la misma conversación de Talk. Si Talk ya está abierto en el ordenador, el reloj te ofrece **Terminarlo y empezar aquí**.

Al enviar algo con la voz, se aplican las mismas reglas que en tu Machine: el borrador completo se lee en voz alta (destinatarios, CC, CCO, asunto, archivos y texto), solo se envía tras una confirmación clara, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y con la voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**. Es el mismo número que aparece en **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos, y la app del reloj incluye todos los elementos de **Para ti**, en el mismo orden que en la app. Las solicitudes de tu Fleet y las tareas que pasan de las primeras 100 se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Pulsa una tarea para ver el título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar a través de la lectura y confirmación de Talk, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj no busca actualizaciones con un temporizador. El teléfono envía las tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, el reloj pide al teléfono que envíe las más recientes.

## La Machine pequeña

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo van las cosas: está tranquila y muestra cuántas cosas requieren tu atención, a veces se la ve pensando mientras trabaja en un **Hazlo**, se alegra cuando todo está hecho y se duerme si has cerrado la sesión en el teléfono o todavía no ha respondido. Púlsala para abrir la app del reloj.

Si se duerme porque el teléfono no ha respondido, vuelve a intentarlo automáticamente y se despierta cuando el teléfono responde. No hace falta que abras la app.

En las demás esferas, nuestra complicación es **Tareas**: muestra cuántas cosas requieren tu atención y funciona en cualquier esfera.

### La esfera de The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas cuando se instala la app, pero la esfera que usas no cambia a menos que la elijas. Para usarla, pulsa **Usar la esfera de The Machine** en la parte inferior de la app del reloj, o mantén pulsada la esfera y elige **The Machine**. Wear OS te preguntará una vez si la app puede cambiar la esfera. Si respondiste que no, selecciónala en la lista.

El botón solo aparece si todavía no la has elegido.

La esfera muestra la hora y la fecha, la Machine pequeña en el centro con una insignia que indica qué requiere tu atención y la batería en la parte inferior. The Machine forma parte de la esfera, no es una complicación que puedas cambiar. Púlsala para abrir la app del reloj. Se alegra cuando todo está hecho y luego descansa para ahorrar batería.

Mientras haya algo que requiera tu atención, adopta una pose cada vez y se mueve un poco cuando miras el reloj: saluda, lee o toma un café. Unos minutos después la verás en otra pose. Por la mañana se estira, al final del día bosteza y los fines de semana escucha música o riega una planta.

Cuando tu Machine trabaja en un **Hazlo**, de vez en cuando se la ve trabajando: escribe, piensa o lee el periódico. El contador no cambia. Deja de trabajar cuando termina o después de 10 minutos si la tarea dura más.

Puedes elegir qué mostrar en los dos anillos laterales: al principio muestran el tiempo (o los pasos si no hay datos del tiempo) y la frecuencia cardíaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Pulsa un anillo para abrir su app. El anillo de frecuencia cardíaca abre la app de frecuencia cardíaca del reloj.

En la pantalla siempre activa, la esfera se vuelve gris y tenue: sin brillo, color ni movimiento. La Machine pequeña conserva la pose y el estado de ánimo que tenía: tranquila y con su contador, alegre o dormida. La hora, la batería, los anillos y el contador de tareas siguen actualizándose.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que debes avisar a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Iniciar grabación**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se quedó sin batería el reloj, se reinició o se actualizó en mitad de la grabación? Las notas se basan en lo grabado hasta ese momento, hasta el último medio minuto. Estarán disponibles cuando el reloj vuelva a encenderse y esté cerca del teléfono. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al teléfono en fragmentos de 30 segundos. Tu Machine lo transcribe igual que [la entrada de voz](voice-input.md), lo vincula con la reunión del calendario que coincida con la grabación y redacta notas y tareas de seguimiento. Si coinciden varias reuniones, primero elige una con otras personas y, después, una que tenga un enlace de Zoom, Meet o Teams. Si no hay una reunión clara, las notas se guardan como tuyas.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) incluye el resumen completo. Pulsa **Leer notas** para abrirlas. Los siguientes pasos que no haya asumido otra persona te corresponden a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada fragmento. Nada se envía a terceros, salvo al proveedor de IA que hayas configurado para tu Machine.

## Escucha durante todo el día

Es un experimento que viene desactivado. Para activarlo, introduce `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Después, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera del reloj muestra el icono de actividad. Pulsa una vez para pausarlo y apagar el micrófono. Pulsa **Dejar de escuchar** para detenerlo.

El reloj solo guarda voces: sonidos con el tono de alguien hablando, que suben y bajan como lo hace la voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se unen en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, tu Graph y la memoria, igual que el resto de tus fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea para un seguimiento real, como algo que prometiste o que alguien te pidió, y se indica la conversación como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o un frigorífico y los sonidos breves nunca salen del reloj. Tampoco se envía un fragmento en el que apenas haya voces, ni música que casi no pare, como muchos temas de pop. Las conversaciones que salen de un televisor o que tienen música suave de fondo se guardan. Si la música suena casi tan alta como la conversación, puede que no se guarde. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para liberar memoria, Android no permite que una app reactive el micrófono por su cuenta. En ese caso, el reloj muestra **Escucha detenida tras una actualización** (o tras un reinicio) en la esfera y en las notificaciones. Pulsa una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no se mostrará nada.

Tener el micrófono abierto consume batería. Por eso, cuando todo está en silencio, el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos y mantiene el micrófono apagado y el reloj en reposo entre cada muestra. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación y, a veces, hasta unos 5. De todas formas, los comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente cuando no llevas el reloj puesto, está en modo descanso o en modo cine. La pantalla principal muestra **No llevas puesto el reloj: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes indican a las apps cuándo te lo quitas.

Para reducir el consumo de datos, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño, si tienes la app del teléfono actualizada. Lo envía en tandas cada pocos minutos, en lugar de cada 30 segundos, y lo envía enseguida cuando el reloj está cargando. Por eso, las notas tardan unos minutos más en llegar.

Hay un segundo experimento adicional, `"listen_richer_notes": true`, que mejora las notas. Un fragmento solo se vincula con una reunión a la que vas a asistir, nunca con una que hayas rechazado, con la de un compañero en un calendario compartido al que no asistas ni con un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella cuando termina la reunión.

Si lo activas, las conversaciones que no se produzcan durante una reunión reciben un título breve que indica de qué trataban, en lugar de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, identifica quién ha dicho cada cosa. Tu Machine distingue las voces por sí misma: tus intervenciones aparecen como «Tú» y las demás como «Voz 2», «Voz 3», etc. En las notas, cada promesa se atribuye a la persona que la hizo. Si los invitados a la reunión o un nombre mencionado en voz alta permiten identificar a alguien, las notas usan su nombre.

Solo aprende cómo suenas a partir de tus propias entradas de voz. Primero, úsala durante aproximadamente un minuto en total. Lo aprendido se queda en tu Machine. En **Ajustes**, **General**, **Tu voz**, **Eliminar** puedes borrarlo. Las voces de otras personas solo se conservan mientras se procesa un fragmento. Nunca se guardan y no se envía ningún audio fuera de tu Machine para procesarlas. A veces, las etiquetas pueden ser incorrectas, sobre todo en intervenciones breves.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos. Después indica el nivel de batería al empezar a escuchar y el nivel actual. El tiempo que pasa en el cargador no cuenta: la medición se reinicia cuando lo quitas. Cuando dejas de escuchar, se conserva la última medición. Avisa a quienes te rodean cuando la función esté activada.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono sin conexión**. **Hablar** en directo necesita el teléfono y no se iniciará hasta que se restablezca la conexión. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los fragmentos grabados de reuniones se quedan en una cola privada del reloj y se envían automáticamente cuando se vuelve a conectar con el teléfono. Si no se puede acceder a tu Machine, se quedan en la cola y vuelven a intentarlo.

Las grabaciones pendientes de envío nunca se eliminan solas. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está en espera pertenece a la Machine en la que tenías iniciada la sesión del teléfono cuando lo creaste. Si ahora tienes iniciada la sesión en otra Machine, el reloj lo descarta y te lo indica en vez de enviarlo a esa Machine.
