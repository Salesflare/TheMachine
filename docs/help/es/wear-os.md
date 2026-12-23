---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas con la voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 6d163c2abb6684f1
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu móvil Android emparejado. No hace falta emparejar ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Cada solicitud pasa del reloj a la app del móvil a través de Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección «Apps en tu teléfono».
3. Las tareas llegan automáticamente desde el móvil, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas**, la complicación **Tareas** para la esfera del reloj y el mosaico **The Machine** (la pequeña Machine, más abajo).

## Añade una tarea con la voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha enseguida y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en vez de hablar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelva a estar conectado.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, manténlo pulsado y pregunta. Algunas preguntas habituales reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj y sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué viene ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión de las 24 horas siguientes y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta que hagas inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas desde **Añadir una tarea**, recibirás una respuesta en vez de que se conviertan en una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón, para iniciar la conversación completa de la barra lateral. Revisa **Para ti** una tarea tras otra, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite órdenes como «hazlo» e «informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para conversar solo sobre esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay. Se transmite a través del móvil Android emparejado. Puedes interrumpir hablando. El micrófono del reloj solo está activo mientras la conversación está **En marcha** y no está silenciada. El audio nunca se guarda. Una actividad en curso mantiene Hablar activo aunque la pantalla esté apagada. Si te despides, la conversación termina.

Si se interrumpe por un momento la conexión con el móvil, el reloj muestra **Reconectando…** y retoma la misma conversación. Si Hablar ya está abierto en tu ordenador, el reloj ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: el borrador entero se lee en voz alta (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía cuando confirmas claramente, **Deshacer** muestra una cuenta atrás en la pantalla y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**. Es el mismo número que muestra **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las 3 primeras, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que queden más allá de las 100 primeras se mantienen en el móvil. Al final de la lista se indica cuántas hay.

Toca cualquier tarea para leer el título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar desde Hablar, después de escuchar la lectura y confirmar, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj emparejado, incluso si la app del móvil está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se le pide al móvil que las actualice.

## La pequeña Machine

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo van las cosas: tranquila y con un contador de lo que necesita tu atención, ocupada mientras prepara las tareas en las que has pulsado **Hazlo**, contenta cuando todo está hecho y dormida si has cerrado sesión en el móvil o aún no ha respondido. Tócala para abrir la app del reloj.

Si se duerme porque el móvil no ha respondido, vuelve a intentarlo automáticamente y se despierta cuando el móvil responde. No hace falta que abras la app.

En otras esferas, nuestra complicación es **Tareas**: muestra cuántas cosas necesitan tu atención y funciona con cualquier esfera.

### La esfera de The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas cuando se instala la app, pero la esfera que usas no cambia a menos que la elijas. Para usarla, pulsa **Usar la esfera de The Machine** en la parte inferior de la app del reloj o mantén pulsada la esfera y elige **The Machine**. Wear OS te pregunta una vez si permites que la app cambie la esfera. Si dices que no, selecciónala en la lista.

El botón solo aparece mientras no sea la esfera que estás usando.

La esfera muestra la hora y la fecha, la pequeña Machine en el centro con una insignia que indica qué necesita tu atención y el nivel de batería en la parte inferior. The Machine forma parte de la esfera, no es una complicación que puedas cambiar. Tócala para abrir la app del reloj. The Machine saluda con la mano cuando levantas la muñeca, se pone a trabajar mientras prepara tareas y celebra cuando todo está hecho. Después de unos 15 segundos, descansa para ahorrar batería.

Puedes elegir qué aparece en los dos anillos laterales: al principio muestran el tiempo (o los pasos si no hay datos del tiempo) y la frecuencia cardiaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Toca un anillo para abrir su app. El anillo de frecuencia cardiaca abre la app de frecuencia cardiaca del reloj.

En la pantalla siempre activa, la esfera se ve gris y atenuada, sin brillo, color ni movimiento. La pequeña Machine conserva su estado: tranquila y con su contador, pensando, celebrando o dormida. La hora, la batería, los anillos y el contador de tareas se siguen actualizando.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj o en el mosaico **Hablar**. La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se ha quedado el reloj sin batería, se ha reiniciado o se ha actualizado a mitad de la grabación? Las notas se basan en lo grabado hasta ese momento (hasta el último medio minuto), una vez que el reloj vuelve a encenderse y está cerca del móvil. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al móvil en fragmentos de 30 segundos. Tu Machine lo transcribe como se explica en [Entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que coincide con la grabación y redacta notas de la reunión y tareas de seguimiento. Si coinciden varias reuniones, prioriza las que tienen otras personas frente a las que tienes a solas, y las que incluyen un enlace de Zoom, Meet o Teams frente a las que no lo tienen. Si no hay una reunión clara, las notas se guardan como tuyas.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas**, y se crea una tarea llamada **Notas de la grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) que incluye el resumen completo. **Leer notas** las abre. Los próximos pasos que nadie más haya asumido te corresponden a ti.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, aparte del proveedor de IA que hayas configurado en tu Machine.

## Escucha durante todo el día

Es un experimento, desactivado a menos que lo actives tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No está disponible en ningún otro sitio. Al activarlo, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece al principio de la pantalla principal, junto a un punto rojo, y la esfera muestra el icono de actividad. Tócala una vez para pausar y apagar el micrófono. **Dejar de escuchar** detiene la escucha.

El reloj solo conserva la voz: sonidos con el tono de alguien hablando, un tono que cambia como lo hace una voz. Cada fragmento de voz, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una sola transcripción y un solo conjunto de notas. Se incluyen en las búsquedas, tu Graph y la memoria, como el resto de tus fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea para un seguimiento real, como algo que hayas prometido o que alguien te haya pedido, con la conversación como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o un frigorífico y los sonidos breves nunca salen del reloj. Tampoco sale un fragmento con muy poca voz ni la música que apenas se interrumpe, como mucha música pop. Se conserva la voz de la televisión o la conversación con música suave de fondo, pero puede que no se conserve si la música suena casi tan alta como la conversación. El audio de cada fragmento se elimina del reloj y del móvil en cuanto tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj detiene la app para liberar memoria, Android no permite que vuelva a activar el micrófono automáticamente. En ese caso, la esfera y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Tócala una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no aparecerá ningún aviso.

Un micrófono abierto consume batería, así que, cuando hay silencio, el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos, con el micrófono apagado y el reloj en reposo entre medias. En cuanto oye algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación, y a veces hasta unos 5. De todos modos, los comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente si no llevas el reloj puesto, está en modo descanso o en modo cine. En ese caso, la pantalla principal muestra **Sin llevar el reloj: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si tienes la app del móvil actualizada) y lo envía en lotes cada pocos minutos, en vez de cada 30 segundos, o enseguida si está cargándose. Por eso las notas tardan unos minutos más.

Un segundo experimento adicional, `"listen_richer_notes": true`, mejora las notas. Un fragmento solo se añade a una reunión a la que vayas a asistir: nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella cuando termina la reunión.

Si lo activas, las conversaciones fuera de una reunión reciben un título breve que indica de qué trataban, en lugar de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, indica quién ha dicho cada cosa. Tu Machine distingue las voces por sí sola: tus intervenciones aparecen como «Tú» y las de los demás como «Persona 2», «Persona 3», etc. Las notas atribuyen cada promesa a quien la hizo. Si los invitados a la reunión o un nombre dicho en voz alta permiten identificar a alguien, las notas usan su nombre.

Tu Machine solo aprende cómo suenas a partir de tu propia entrada de voz: primero úsala durante aproximadamente un minuto en total. Lo que aprende se queda en tu Machine, y **Ajustes**, **General**, **Tu voz**, **Eliminar** lo borra. Las voces de otras personas solo se conservan mientras se procesa un fragmento y nunca se guardan. Para esto, no sale audio de tu Machine. A veces las etiquetas pueden ser incorrectas, sobre todo en comentarios breves.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos, y después el nivel de batería al empezar a escuchar y el actual. El tiempo conectado al cargador no cuenta: la medición vuelve a empezar cuando lo desconectas. La última medición se conserva después de detener la escucha. Avisa a quienes tengas cerca cuando esté activada.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Teléfono desconectado**. **Hablar** en directo requiere el móvil y no se inicia hasta que vuelva a conectarse. Las acciones como **Añadir una tarea**, **Marcar como hecho**, **Posponer** y los fragmentos grabados de una reunión se quedan en una cola privada del reloj y se envían automáticamente cuando el móvil se conecta de nuevo. Si no se puede acceder a tu Machine, se quedan en la cola y se vuelven a intentar enviar.

Las grabaciones pendientes de envío nunca se eliminan automáticamente. **Grabar reunión** las muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está pendiente pertenece a la Machine en la que tenías iniciada la sesión del móvil cuando lo creaste. Si ahora tienes iniciada la sesión en otra Machine, el reloj lo descarta y te lo indica, en vez de enviarlo allí.
