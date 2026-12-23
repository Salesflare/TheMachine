---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: f0720e7bb5b379dc
---
La app complementaria de Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu móvil Android vinculado, sin necesidad de vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes se envían del reloj a la app del móvil a través de Wearable Data Layer de Google, y el móvil se comunica con tu Machine.

## Configúrala

1. Instala The Machine en tu móvil Android desde Google Play e inicia sesión.
2. Abre Google Play en el reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el móvil, sin que tengas que abrir la app del móvil. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, la complicación **Tareas** en la esfera y el mosaico **The Machine** (la pequeña Machine, más abajo).

## Añade una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha al instante y, cuando dejas de hablar, tu Machine la añade como tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el móvil cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelvas a tener el móvil contigo.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, mantenlo pulsado y haz una pregunta. Algunas preguntas habituales reciben respuesta en un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en el idioma que tengas configurado. Toca una tarea de la respuesta para abrirla, o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla allí. Si dices las mismas preguntas en **Añadir una tarea**, recibirás una respuesta en lugar de que se conviertan en tareas.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite peticiones como «hazlo» e «informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Si otra app abre The Machine, la conversación espera hasta que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos y muestra una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si hay, unos auriculares Bluetooth conectados. Se transmite a través del móvil Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está encendido mientras la conversación está **En marcha** y no está silenciado, y el audio nunca se guarda. Una actividad en curso mantiene la conversación activa con la pantalla apagada. Si te despides, la conversación termina.

Si se pierde momentáneamente la conexión con el móvil, el reloj muestra **Reconectando…** y retoma la misma conversación. Si la conversación ya está abierta en tu ordenador, el reloj ofrece **Terminarlo y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das una confirmación clara, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del móvil o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el móvil o en el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera para ver cuántas tareas hay en **Para ti**: es el mismo número que muestra **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los títulos de las 3 primeras y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas sobre tu Fleet y las tareas que superen las primeras 100 se quedan en el móvil. Al final de la lista se indica cuántas hay.

Toca cualquier tarea para leer el título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón de envío directo en el reloj. Solo puedes enviar desde la conversación de Talk, tras leer el contenido y confirmarlo, o desde el móvil o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con una frecuencia fija. El móvil envía tareas actualizadas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj vinculado, aunque la app del móvil esté cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se solicita al móvil que envíe las más recientes.

## La pequeña Machine

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo van las cosas: está tranquila y muestra cuántas cosas requieren tu atención, de vez en cuando se la ve pensando mientras trabaja en un **Hazlo**, se alegra cuando todo está hecho y duerme cuando no has iniciado sesión en el móvil o este aún no ha respondido. Tócala para abrir la app del reloj.

Si se duerme porque el móvil no ha respondido, vuelve a intentarlo automáticamente y se despierta cuando el móvil responde. No hace falta que abras la app.

En las demás esferas, nuestra complicación es **Tareas**: muestra cuántas cosas requieren tu atención y funciona en cualquier esfera.

### La esfera de The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas al instalar la app, pero la esfera que usas no cambia hasta que la eliges. Para usarla, pulsa **Usar la esfera de The Machine** en la parte inferior de la app del reloj, o mantén pulsada la esfera y elige **The Machine**. Wear OS te preguntará una vez si la app puede cambiar la esfera. Si dices que no, selecciónala en la lista.

El botón solo aparece si aún no has elegido esa esfera.

La esfera muestra la hora y la fecha, la pequeña Machine en el centro con un indicador de lo que requiere tu atención y la batería en la parte inferior. The Machine forma parte de la esfera, no es una complicación que puedas cambiar. Tócala para abrir la app del reloj. Se alegra cuando todo está hecho y luego descansa para ahorrar batería.

Cuando algo requiere tu atención, adopta una pose cada vez y se mueve un poco cuando miras el reloj: saluda, lee, se estira, toma un café o escucha música. Cambia de pose cada tres minutos. Al final de la tarde bosteza y se limita a las poses tranquilas. Los fines de semana aparece una mariposa.

Cuando tu Machine trabaja en un **Hazlo**, de vez en cuando la verás trabajando: escribiendo, pensando o leyendo el periódico. El recuento no cambia. Deja de trabajar cuando termina o, si tarda más, al cabo de 10 minutos.

Puedes elegir qué muestran los dos anillos laterales: al principio muestran el tiempo (o los pasos si no hay información meteorológica) y la frecuencia cardíaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Toca un anillo para abrir su app. El anillo de frecuencia cardíaca abre la app de frecuencia cardíaca del reloj.

En la pantalla siempre activa, la esfera se ve gris y tenue: no brilla, no tiene color ni se mueve. La pequeña Machine mantiene la pose y el estado de ánimo que tenga: tranquila y con su recuento, alegre o dormida. La hora, la batería, los anillos y el recuento de tareas se siguen actualizando.

## Graba notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que debes avisar a las personas de la reunión de que estás grabando. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se quedó el reloj sin batería, se reinició o se actualizó durante la grabación? Las notas se basan en lo grabado hasta ese momento (hasta el último medio minuto) y estarán disponibles cuando el reloj vuelva a estar encendido y cerca del móvil. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al móvil en fragmentos de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo relaciona con la reunión del calendario que coincide con la grabación y redacta las notas y las tareas de seguimiento. Si coinciden varias reuniones, primero elige una con otras personas y, después, una con un enlace de Zoom, Meet o Teams. Si no hay una reunión clara, las notas se guardan como personales.

Cuando las notas están listas, el móvil y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo, y **Leer notas** las abre. Si hay un siguiente paso del que nadie más se haya encargado, es tuyo.

El audio se elimina del reloj y del móvil en cuanto tu Machine confirma que ha recibido cada fragmento. No se envía nada a terceros, salvo al proveedor de IA que tengas configurado para tu Machine.

## Escucha durante todo el día

Es un experimento que está desactivado, a menos que lo actives con `"wear_listen_all_day": true` en los `config.json` de tu Machine. No está disponible en ningún otro sitio. Al activarlo, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo, y la esfera muestra el icono de actividad. Tócala una vez para pausarla y apagar el micrófono. **Dejar de escuchar** la detiene.

El reloj solo conserva las voces: sonidos con el tono de alguien hablando, un tono que cambia como lo hace una voz. Cada fragmento de habla, que termina después de un minuto de silencio o al llegar a los 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una sola conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, en tu Graph y en la memoria, como tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, por ejemplo, algo que prometiste o que alguien te pidió, con la conversación como fuente.

El silencio, los ruidos como el roce, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco salen los fragmentos con apenas algo de voz ni la música que casi no para, como mucha música pop. Se conserva una conversación que se oye en la televisión o con música suave de fondo. En cambio, puede que no se conserve si la música suena casi tan fuerte como la conversación. El audio de cada fragmento se elimina del reloj y del móvil cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para ahorrar memoria, Android no permite que una app vuelva a encender el micrófono automáticamente. En ese caso, la esfera y las notificaciones muestran **La escucha se detuvo tras una actualización** (o tras un reinicio). Tócala una vez para volver a empezar a escuchar. Si la pausaste o la detuviste, seguirá así y no aparecerá ningún mensaje.

El micrófono consume batería, así que cuando hay silencio el reloj solo toma muestras: escucha durante medio segundo cada 5 segundos y mantiene el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de habla. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación y, a veces, hasta unos 5. De todas formas, los comentarios breves nunca se guardan.

El micrófono también se apaga automáticamente cuando no llevas el reloj puesto, está en modo descanso o en modo cine. En esos casos, la pantalla principal muestra **No está en la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el consumo de datos, el reloj comprime el audio hasta dejarlo en una décima parte de su tamaño, siempre que la app del móvil esté actualizada, y lo envía por lotes cada pocos minutos en lugar de cada 30 segundos. Si está cargándose, lo envía enseguida. Por eso las notas tardan unos minutos en llegar.

Un segundo experimento, `"listen_richer_notes": true`, mejora las notas. Los fragmentos solo se añaden a una reunión a la que vayas a asistir, nunca a una que hayas rechazado, a una reunión de un compañero en un calendario compartido a la que no asistas ni a un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella cuando termina la reunión.

Si activas esta opción, las conversaciones fuera de una reunión tendrán un título breve que indica de qué trataban, en lugar de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, identifica quién ha dicho cada cosa. Tu Machine distingue a los hablantes por sí misma: tus intervenciones aparecen como «Tú» y las demás como «Persona 2», «Persona 3», etc. Las notas atribuyen cada promesa a quien la hizo. Si los invitados a la reunión o un nombre dicho en voz alta permiten identificar a alguien, las notas usan ese nombre.

Aprende cómo suena tu voz únicamente a partir de tus propias entradas de voz. Primero, úsala durante aproximadamente un minuto en total. Lo que aprende se queda en tu Machine. **Ajustes**, **General**, **Tu voz**, **Eliminar** borra lo aprendido. Las voces de otras personas solo se conservan mientras se procesa el fragmento, nunca se guardan y no se envía audio fuera de tu Machine para hacerlo. A veces, sobre todo con comentarios breves, las etiquetas pueden ser incorrectas.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora una vez transcurridos 15 minutos, y después el nivel de batería al empezar a escuchar y el nivel actual. El tiempo en el cargador no cuenta: el cálculo vuelve a empezar cuando quitas el reloj del cargador. Al detener la escucha, se conserva el último cálculo. Avisa a las personas que estén cerca cuando esté activada.

## Si no tienes el móvil cerca

Si no tienes el móvil cerca, el reloj muestra **Móvil desconectado**. **Hablar** en directo necesita el móvil y no empezará hasta que se reconecte. Las acciones como **Añadir una tarea**, **Marcar como hecha** y **Posponer**, así como los fragmentos grabados de las reuniones, se guardan de forma privada en el reloj y se envían automáticamente cuando se restablece la conexión con el móvil. Si no se puede acceder a tu Machine, se quedan en cola y se vuelven a enviar más tarde.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra con las opciones **Enviar ahora** y **Descartar**.

Todo lo que está pendiente pertenece a la Machine en la que habías iniciado sesión desde el móvil cuando lo creaste. Si ahora has iniciado sesión en otra Machine desde el móvil, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
