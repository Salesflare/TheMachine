---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, obtén respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 56b8edaedfccd616
---
La app complementaria para Wear OS viene con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu teléfono Android vinculado, sin necesidad de vincular ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de la capa de datos Wearable de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade los mosaicos **Añadir una tarea**, **Hablar** y **Tareas**, la complicación de la esfera **Tareas** y el mosaico **The Machine** (la pequeña Machine, más abajo).

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj escucha de inmediato y, cuando dejas de hablar, tu Machine lo añade como tarea, igual que al usar **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj la guarda y la envía a tu Machine cuando vuelvas a tener el teléfono contigo.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado, mantén pulsado y pregunta. Algunas preguntas frecuentes reciben una respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin hacer una consulta a la IA:

- «¿Qué hay en mi lista?»: cuántas tareas tienes en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta que hagas inicia **Hablar** directamente, así que vuelve a hacerla allí. Si haces estas mismas preguntas desde **Añadir una tarea**, recibirás una respuesta en lugar de que se conviertan en una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregunta otra cosa al asistente que aparece al mantener pulsado, para iniciar la conversación completa de la barra lateral. Recorre **Para ti** tarea por tarea, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» e «informar de un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; Hablar en la barra lateral dura hasta 30 minutos, con una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj, o los auriculares Bluetooth conectados, si los hay, y se transmite a través del teléfono Android vinculado. Habla para interrumpir. El micrófono del reloj solo está encendido cuando la opción **En marcha** está activa y no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Hablar activo aunque la pantalla esté apagada. Si te despides, la conversación termina.

Si se interrumpe un momento la conexión con el teléfono, el reloj muestra **Reconectando…** y reanuda la misma conversación. Si Hablar ya está abierto en tu ordenador, el reloj te ofrece **Terminar y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das una confirmación clara, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera para ver cuántas tareas tienes en **Para ti**: la app muestra el mismo número en **Para ti**. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono. Al final de la lista se muestra cuántas hay.

Toca cualquier tarea para leer su título, el resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Después, pulsa **Hablar**, **Marcar como hecho** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Para enviar, tienes que confirmar después de escuchar la lectura en voz alta de Hablar, o hacerlo desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas actualizadas cuando tu Machine envía una actualización, después de realizar una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, se solicitarán otras actualizadas al teléfono.

## La pequeña Machine

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo va todo: tranquila cuando indica cuántas cosas requieren tu atención, ocupada mientras prepara las tareas para las que pulsaste **Hazlo**, contenta cuando ya está todo hecho y dormida hasta que inicies sesión desde el teléfono. Tócala para abrir la app del reloj.

En las demás esferas, nuestra complicación es **Tareas**: muestra cuántas cosas requieren tu atención y funciona en cualquier esfera.

### Esfera The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas al instalar la app, pero la esfera que usas no cambia a menos que la elijas. Para usarla, pulsa **Usar la esfera The Machine** en la parte inferior de la app del reloj, o mantén pulsada la esfera y elige **The Machine**. Wear OS te preguntará una vez si la app puede cambiar la esfera. Si dices que no, selecciónala en la lista.

El botón solo aparece mientras no hayas elegido esta esfera.

La esfera muestra la hora y la fecha, la pequeña Machine en el centro con una insignia que indica qué requiere tu atención y la batería en la parte inferior. The Machine forma parte de la esfera y no es una complicación que puedas cambiar. Tócala para abrir la app del reloj. The Machine saluda cuando levantas la muñeca, se pone a trabajar mientras prepara tareas y se alegra cuando está todo hecho. Después de unos 15 segundos, vuelve a descansar para ahorrar batería.

Puedes elegir qué mostrar en los dos anillos laterales: al principio muestran el tiempo (o los pasos si no hay datos del tiempo) y la frecuencia cardiaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Toca un anillo para abrir su app. El anillo de frecuencia cardiaca abre la app de frecuencia cardiaca del reloj.

En una pantalla siempre activa, la esfera se vuelve gris y tenue: sin brillo, color ni movimiento. La hora, la batería, los anillos y el número de tareas siguen actualizándose.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que informes a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras grabas, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en curso en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se ha quedado sin batería el reloj, se ha reiniciado o se ha actualizado a mitad de la grabación? Las notas se basan en lo que se haya grabado hasta entonces (hasta el último medio minuto), cuando el reloj vuelva a estar encendido y cerca del teléfono. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo asocia a la reunión del calendario que coincide con la grabación y redacta notas y tareas de seguimiento. Si coinciden varias reuniones, primero va una reunión con otras personas y después una a la que asistes a solas. Si una reunión tiene un enlace de Zoom, Meet o Teams, va antes que una sin enlace. Si no hay una reunión clara, las notas se guardan como propias.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) incluye el resumen completo. Pulsa **Leer notas** para abrirlas. Si hay un siguiente paso del que nadie más se haya ocupado, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros ajenos al proveedor de IA que tengas configurado en tu Machine.

## Escucha todo el día

Es un experimento, desactivado de forma predeterminada. Solo se activa si lo haces tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No se ofrece en ningún otro sitio. Al activarlo, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece al principio de la pantalla principal, con un punto rojo, y la esfera muestra el icono de actividad en curso. Toca una vez para pausarlo y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva las voces: sonidos con el tono de alguien hablando, con variaciones de tono propias de una voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si coincide con una reunión del calendario, se añade a las notas de esa reunión.

Los demás fragmentos se guardan discretamente como conversaciones. Los que se producen con pocos minutos de diferencia se agrupan en una sola conversación, con una transcripción y un conjunto de notas. Se usan en las búsquedas, tu Graph y la memoria, como tus otras fuentes, pero no crean una tarea de «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, por ejemplo, algo que prometiste o que alguien te pidió hacer. La conversación aparece como fuente.

El silencio, los ruidos como el de algo que se arruga, los pasos o el tráfico, los zumbidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco salen los fragmentos en los que apenas se oye una voz ni la música que casi no tiene pausas, como mucha música pop. Se conserva una conversación que suena en la tele o con música suave de fondo. En cambio, puede que no se conserve si la música suena casi tan alta como la conversación. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o de que el reloj la detenga para ahorrar memoria, Android no permite que la app vuelva a activar el micrófono por sí sola. Entonces, la esfera y las notificaciones muestran **La escucha se ha detenido tras una actualización** (o tras un reinicio). Toca una vez para volver a escuchar. Si la pausaste o la detuviste, seguirá así y no aparecerá ningún aviso.

Tener el micrófono encendido consume batería. Por eso, mientras hay silencio, el reloj solo toma muestras: escucha medio segundo cada 5 segundos, con el micrófono apagado y el reloj en reposo entre medias. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento de conversación. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación, y a veces hasta unos 5 segundos. De todos modos, los comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente cuando te quitas el reloj, activas el modo de descanso o el modo teatro. En ese caso, la pantalla principal muestra **Reloj fuera de la muñeca: micrófono apagado** o **Modo descanso: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en aproximadamente una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en lotes cada pocos minutos, en lugar de cada 30 segundos. Si está cargando, lo envía de inmediato. Por eso, las notas pueden tardar unos minutos en llegar.

Un segundo experimento adicional, `"listen_richer_notes": true`, permite crear notas más completas. Un fragmento solo se asocia a una reunión a la que vayas a asistir, nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene una transcripción propia, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella una vez finalizada la reunión.

Si está activado, las conversaciones que no coinciden con una reunión tienen un título breve que indica de qué trataban, en lugar de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, identifica quién ha dicho cada cosa. Tu Machine distingue a los hablantes por sí sola: tus intervenciones aparecen como «Tú» y las demás como «Hablante 2», «Hablante 3», etc. Las notas asignan cada promesa a la persona que la hizo. Si los invitados a la reunión o un nombre dicho en voz alta permiten identificar a alguien, las notas muestran ese nombre.

Tu Machine aprende cómo suena tu voz solo a partir de tus propias entradas de voz. Primero, úsala durante un minuto en total aproximadamente. Lo que aprende se queda en tu Machine y puedes borrarlo en **Ajustes**, **General**, **Tu voz**, **Eliminar**. Las voces de otras personas solo se conservan mientras se procesa un fragmento y nunca se guardan. Para esto, no se envía ningún audio fuera de tu Machine. A veces las etiquetas pueden ser incorrectas, sobre todo en comentarios breves.

Debajo de **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos y, después, el nivel de batería al empezar a escuchar y el nivel actual. El tiempo conectado al cargador no cuenta: el cálculo vuelve a empezar cuando lo desconectas. Al detener la escucha, se conserva la última lectura. Avisa a las personas que tengas cerca cuando esté activado.

## Cuando no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono sin conexión**. **Hablar** en directo necesita el teléfono y no se iniciará hasta que vuelva a conectarse. Las acciones, como **Añadir una tarea**, **Marcar como hecho** y **Posponer**, además de los clips de reuniones grabadas, se guardan en el reloj de forma privada y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en cola y vuelven a intentarlo.

Una grabación pendiente de envío nunca se elimina automáticamente. En **Grabar reunión** aparece junto con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que habías iniciado sesión en el teléfono cuando lo creaste. Si ahora tienes otra sesión iniciada en el teléfono, el reloj lo elimina y te lo indica, en lugar de enviarlo a esa Machine.
