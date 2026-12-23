---
title: App para relojes Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8d6665e21140dd3c
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada en tu teléfono Android vinculado, sin necesidad de vincular el reloj ni iniciar sesión por separado.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Cada solicitud va del reloj a la app del teléfono a través de la capa de datos de Wearable de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir tarea**, el mosaico **Hablar**, el mosaico **Tareas**, la complicación **Tareas** para la esfera del reloj y el mosaico **The Machine** (la pequeña Machine, más abajo).

## Añadir una tarea por voz

**Añadir tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué hay que hacer: el reloj te escucha enseguida y, cuando terminas de hablar, tu Machine lo añade como tarea, igual que hace **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj la guarda y la envía a tu Machine cuando vuelvas a tener el teléfono contigo.

## Respuestas al instante

Configura The Machine como la app asistente digital del reloj al mantener pulsado el botón, mantenlo pulsado y pregunta. Algunas preguntas frecuentes reciben respuesta en aproximadamente un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuál es mi próxima reunión?»: la próxima reunión en las siguientes 24 horas y a qué hora es.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir tarea**.

El reloj reconoce estas preguntas en su propio idioma. Pulsa una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente, así que vuelve a hacerla ahí. Si dices lo mismo en **Añadir tarea**, recibirás la respuesta en vez de crear una tarea.

## Habla en directo desde la muñeca

Pulsa **Hablar** en la pantalla principal o en el mosaico **Hablar**, o pregunta otra cosa al asistente manteniendo pulsado el botón para iniciar la conversación completa de la barra lateral. Revisa **Para ti** elemento por elemento, lee y modifica borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite «hazlo» e «informa de un error». Consulta [Hablar en vivo](talk-live.md#on-your-watch).

Si otra app abre The Machine, Hablar espera a que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación de la barra lateral dura hasta 30 minutos e incluye una cuenta atrás en el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si hay unos conectados, auriculares Bluetooth. Se transmite a través del teléfono Android vinculado. Puedes interrumpir hablando. El micrófono del reloj solo está encendido mientras **En marcha** está activo y el sonido no está silenciado. El audio nunca se guarda. Una actividad en curso mantiene Hablar activo con la pantalla apagada, y despedirte lo termina.

Si la conexión con el teléfono se interrumpe un momento, el reloj muestra **Reconectando…** y retoma la misma conversación. Si Hablar ya está abierto en el ordenador, el reloj ofrece **Terminarlo y empezar aquí**.

El envío por voz sigue las mismas reglas que tu Machine: se lee en voz alta todo el borrador (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si das un sí claro, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas desde la muñeca

Añade la complicación **Tareas** a la esfera del reloj para ver cuántas tareas hay en **Para ti**: es el mismo número que muestra **Para ti** en la app. Púlsala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos, y la app del reloj muestra todo **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que superen las primeras 100 se quedan en el teléfono. Al final de la lista se indica cuántas hay.

Pulsa una tarea para leer el título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue.»). Después, pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón para enviar directamente desde el reloj. Solo puedes enviar mediante la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca busca actualizaciones con un temporizador. El teléfono envía tareas actualizadas cuando tu Machine las actualiza, después de una acción y cada 15 minutos mientras haya un reloj vinculado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, el reloj pide al teléfono que las actualice.

## La pequeña Machine

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo van las cosas: tranquila, con el recuento de lo que necesita tu atención; de vez en cuando, pensando mientras trabaja en un **Hazlo**; contenta cuando todo está hecho; o dormida si has cerrado la sesión en el teléfono o todavía no ha respondido. Púlsala para abrir la app del reloj.

Si se duerme porque el teléfono no ha respondido, vuelve a intentarlo automáticamente y se despierta cuando el teléfono responde. No hace falta que abras la app.

En otras esferas, nuestra complicación es **Tareas**: muestra cuántas cosas necesitan tu atención y funciona en cualquier esfera.

### La esfera de The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas cuando instalas la app, pero la esfera que tienes no cambia a menos que la elijas. Para usarla, pulsa **Usar la esfera de The Machine** al final de la app del reloj, o mantén pulsada la esfera y elige **The Machine**. Wear OS te preguntará una vez si la app puede cambiar la esfera. Si dices que no, elígela desde la lista.

El botón solo aparece mientras no sea tu esfera.

La esfera muestra la hora y la fecha, la pequeña Machine en el centro con una insignia de lo que necesita tu atención y el nivel de batería en la parte inferior. The Machine forma parte de la esfera, no es una complicación que puedas cambiar. Púlsala para abrir la app del reloj. Se alegra cuando todo está hecho y después descansa para ahorrar batería.

Mientras algo necesite tu atención, se mueve cuando miras el reloj: saluda, lee, se estira o hace malabares. La próxima vez que la mires, seguirá donde se quedó. Por la mañana toma café, por la noche bosteza y los fines de semana escucha música o riega una planta.

Mientras tu Machine trabaja en un **Hazlo**, de vez en cuando la verás trabajando: escribe, razona o lee el periódico. El recuento no cambia. Deja de trabajar cuando termina o, si tarda más, después de 10 minutos.

Puedes elegir qué mostrar en los dos anillos laterales: al principio muestran el tiempo (o los pasos si no hay datos del tiempo) y la frecuencia cardíaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Pulsa un anillo para abrir su app. El anillo de la frecuencia cardíaca abre la app de frecuencia cardíaca del reloj.

En una pantalla siempre activa, la esfera aparece gris y tenue: sin brillo, color ni movimiento. La pequeña Machine mantiene su estado de ánimo: tranquila con su recuento, celebrando o dormida. La hora, la batería, los anillos y el recuento de tareas siguen actualizándose.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras graba, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se quedó el reloj sin batería, se reinició o se actualizó durante la grabación? Las notas se basan en lo que se grabó hasta entonces, con un margen de hasta el último medio minuto, cuando el reloj vuelva a estar encendido y cerca del teléfono. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como lo hace [la entrada de voz](voice-input.md), lo vincula a la reunión del calendario que coincide con la grabación y redacta notas de la reunión y tareas de seguimiento. Si coinciden varias reuniones, tiene prioridad la que incluye a otras personas y, después, la que tiene un enlace de Zoom, Meet o Teams. Si no hay una reunión clara, las notas se guardan como propias.

Cuando las notas están listas, el teléfono y el reloj muestran **Notas listas**. Se crea una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguida del nombre de la reunión) con el resumen completo, y **Leer notas** las abre. Si hay un paso siguiente que nadie más ha asumido, te corresponde a ti.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA configurado en tu Machine.

## Escuchar todo el día

Es un experimento que está desactivado de forma predeterminada. Solo puedes activarlo tú con `"wear_listen_all_day": true` en `config.json` de tu Machine. No está disponible en ningún otro sitio. Entonces, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece en primer lugar en la pantalla principal, con un punto rojo. La esfera del reloj muestra el icono de actividad. Pulsa una vez para ponerlo en pausa y apagar el micrófono. **Dejar de escuchar** lo detiene.

El reloj solo conserva las voces: sonidos con el tono de alguien hablando, un tono que cambia como lo hace una voz. Cada fragmento de voz, que termina tras un minuto de silencio o al llegar a los 10 minutos, se envía a tu Machine. Si se graba durante una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se incluyen en las búsquedas, Graph y la memoria, como tus otras fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea para un seguimiento real, por ejemplo, algo que prometiste o que alguien te pidió, con la conversación como fuente.

Los sonidos silenciosos, los ruidos como el de algo que se arrastra, pasos o tráfico, un zumbido constante como el de un ventilador o una nevera, y los sonidos breves nunca salen del reloj. Tampoco se envía un fragmento que solo contenga una voz muy tenue ni música con pocas pausas, como mucha música pop. Se conserva una conversación que sale de la tele o que tiene música suave de fondo. En cambio, puede que no se conserve si la música suena casi tan fuerte como la conversación. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Tras actualizar la app, reiniciar el reloj o si el reloj la detiene para liberar memoria, Android no permite que la app vuelva a activar el micrófono por sí sola. El reloj muestra entonces **La escucha se ha detenido tras una actualización** (o tras un reinicio) en la esfera y en las notificaciones. Pulsa una vez para reanudar la escucha. Si la pusiste en pausa o la detuviste, seguirá así y no se mostrará ningún aviso.

El micrófono consume batería, así que mientras no hay sonido el reloj solo toma muestras: escucha medio segundo cada 5 segundos y mantiene el micrófono apagado y el reloj en reposo entre una muestra y otra. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación, y a veces hasta unos 5. De todos modos, los comentarios breves nunca se guardaban.

El micrófono también se apaga automáticamente cuando te quitas el reloj, activas el modo de dormir o el modo cine. La pantalla principal muestra **Reloj fuera de la muñeca: micrófono apagado** o **Modo de dormir: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te lo quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en lotes cada pocos minutos, en vez de cada 30 segundos. Si se está cargando, lo envía enseguida. Por eso, las notas tardan unos minutos en llegar.

Un segundo experimento, `"listen_richer_notes": true`, añade más detalles a las notas. Un fragmento solo se vincula a una reunión a la que vayas a asistir, nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella cuando termina la reunión.

Si está activado, las conversaciones que no forman parte de una reunión reciben un título breve que indica de qué trataban, en vez de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, identifica quién ha dicho cada cosa. Tu Machine distingue a los interlocutores por sí sola: tus intervenciones aparecen como «Tú» y las demás como «Interlocutor 2», «Interlocutor 3», etc. En las notas, cada promesa se atribuye a quien la hizo. Si los invitados a la reunión o un nombre dicho en voz alta permiten identificar a alguien, las notas muestran su nombre.

Solo aprende cómo suenas a partir de tu propia entrada de voz: úsala durante un minuto en total antes. Lo que aprende se queda en tu Machine. **Ajustes**, **General**, **Tu voz**, **Eliminar** sirve para borrarlo. Las voces de otras personas solo se conservan mientras se procesa un fragmento y nunca se guardan. Para esto no sale ningún audio de tu Machine. A veces, las etiquetas pueden ser incorrectas, sobre todo en comentarios breves.

En **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos. Después muestra el nivel de batería al empezar a escuchar y el nivel actual. El tiempo en el cargador no cuenta: el registro se reinicia cuando quitas el reloj del cargador. Cuando dejas de escuchar, se conserva la última lectura. Avisa a las personas que tengas alrededor cuando esté activado.

## Si no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Teléfono desconectado**. **Hablar** en directo necesita el teléfono y no se inicia hasta que vuelva a conectarse. Las acciones como **Añadir tarea**, **Marcar como hecha**, **Posponer** y los clips de reuniones grabadas se quedan en una cola privada del reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede conectar con tu Machine, se quedan en la cola y vuelven a intentarlo.

Una grabación pendiente de envío nunca se elimina automáticamente. **Grabar reunión** la muestra junto con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté en espera pertenece a la Machine en la que tenías iniciada la sesión del teléfono cuando lo creaste. Si ahora tienes iniciada la sesión en otra Machine, el reloj lo descarta y te lo indica, en vez de enviarlo a la otra Machine.
