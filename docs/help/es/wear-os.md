---
title: App de reloj para Wear OS
area: getting-started
summary: Añade tareas por voz, recibe respuestas al instante, habla con The Machine, graba notas de reuniones y escucha durante todo el día (un experimento) desde un reloj Wear OS.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8ba59dca74f71ed5
---
La app complementaria para Wear OS viene incluida con [The Machine para Android](mobile-app.md) en Google Play (Wear OS 4 y versiones posteriores). Funciona con la sesión iniciada que ya tienes en tu teléfono Android emparejado. No hace falta emparejar ni iniciar sesión por separado en el reloj.

El reloj nunca guarda la dirección de tu Machine, cookies ni credenciales. Todas las solicitudes van del reloj a la app del teléfono a través de Wearable Data Layer de Google, y el teléfono se comunica con tu Machine.

## Configuración

1. Instala The Machine en tu teléfono Android desde Google Play e inicia sesión.
2. Abre Google Play en tu reloj Wear OS e instala The Machine desde la sección Apps en tu teléfono.
3. Las tareas llegan automáticamente desde el teléfono, sin que tengas que abrir la app. Hasta que llegue la primera, el reloj muestra **Actualizando…**.
4. Opcional: añade el mosaico **Añadir una tarea**, el mosaico **Hablar**, el mosaico **Tareas**, la complicación de esfera **Tareas** y el mosaico **The Machine** (la pequeña Machine, más abajo).

## Añadir una tarea por voz

**Añadir una tarea** es el primer botón de la pantalla principal del reloj y también tiene su propio mosaico. Púlsalo y di qué tienes que hacer. El reloj te escucha enseguida y, cuando dejas de hablar, tu Machine añade una tarea, igual que **Nueva tarea** en la app. **Añadida** muestra el título. Durante unos minutos, **Deshacer** la elimina como si nunca la hubieras añadido. Para escribir en su lugar, pulsa **Teclado**. La primera vez, el reloj te pedirá permiso para usar el micrófono.

Si no tienes el teléfono cerca, el reloj guarda la tarea y la envía a tu Machine cuando vuelva a estar conectado.

## Respuestas al instante

Configura The Machine como la app de asistente digital del reloj al mantener pulsado el botón, mantenlo pulsado y pregunta. Algunas preguntas habituales reciben respuesta en más o menos un segundo, a partir de las tareas y reuniones que ya están en el reloj, sin llamar a la IA:

- «¿Qué tengo en mi lista?»: cuántas tareas hay en **Para ti** y las tres primeras.
- «¿Qué toca ahora?»: la primera tarea de **Para ti**.
- «¿Hay algo urgente?»: las tareas que vencen hoy o están atrasadas.
- «¿Cuándo es mi próxima reunión?»: la próxima reunión de las siguientes 24 horas y a qué hora.
- «Añade … a mi lista» o «Recuérdame que …»: añade una tarea, igual que **Añadir una tarea**.

El reloj reconoce estas preguntas en su propio idioma. Toca una tarea de la respuesta para abrirla o pulsa **Hablar** para continuar. Cualquier otra pregunta inicia **Hablar** directamente. Vuelve a hacerla allí. Si dices lo mismo en **Añadir una tarea**, recibirás una respuesta en vez de crear una tarea.

## Habla en directo desde la muñeca

Toca **Hablar** en la pantalla principal o en el mosaico **Hablar**, o haz otra pregunta al asistente manteniendo pulsado el botón, para iniciar la misma conversación por voz que en [Chat](main-chat.md#talk-with-it).

Las últimas líneas del chat aparecen con un estilo más discreto, también lo que escribiste en la app, Slack o Telegram: gira la corona para leerlas. Se leen al iniciar **Hablar**, así que lo que llegue por otro sitio durante una conversación por voz aparecerá la próxima vez. Cuando termina **Hablar**, las palabras siguen ahí hasta que cierres la conversación. Una conversación por voz sobre una tarea empieza sin ellas.

Va recorriendo **Para ti** tarea por tarea, lee y edita borradores, pospone tareas, las marca como hechas, añade tareas, busca personas, proyectos, reuniones y promesas, recuerda conversaciones anteriores y admite las órdenes «hazlo» y «notifica un error». Consulta [Hablar en directo](talk-live.md#on-your-watch).

Si otra app abre The Machine, la conversación queda a la espera de que pulses **Hablar**.

Abre cualquier tarea en el reloj y pulsa **Hablar** para hablar solo de esa tarea (hasta 10 minutos; la conversación por voz general dura hasta 30 minutos, con una cuenta atrás durante el último minuto).

El audio usa el micrófono y el altavoz del reloj o, si hay auriculares Bluetooth conectados, esos auriculares. Se transmite a través del teléfono Android emparejado. Habla para interrumpir. El micrófono del reloj solo está activo cuando la conversación está **En marcha** y no está silenciado, y el audio nunca se guarda. La actividad en curso mantiene la conversación activa aunque la pantalla esté apagada. Di adiós para terminarla.

El robot indica de quién es el turno: escucha mientras hablas, habla cuando responde The Machine y lee mientras busca algo.

Si se interrumpe por un momento la conexión con el móvil o el servicio de voz termina la llamada, el reloj muestra **Reconectando…** y reanuda la misma conversación por voz. Si al terminar la llamada había un borrador pendiente de tu visto bueno, se abre en el reloj con el botón **Enviar**. Si ya tienes abierta la conversación por voz en el ordenador, el reloj te ofrece **Terminarlo y empezar aquí**.

Al enviar por voz, se aplican las mismas reglas que en tu Machine: se lee en voz alta el borrador completo (destinatarios, Cc, Cco, asunto, archivos y texto), solo se envía si respondes claramente que sí, **Deshacer** muestra una cuenta atrás en la pantalla del reloj y por voz, y los borradores demasiado largos esperan a que uses la pantalla del teléfono o del ordenador.

El reloj no muestra los borradores ni los marca como vistos. Puedes leerlos en el teléfono o el ordenador.

## Tareas en la muñeca

Añade la complicación **Tareas** a la esfera para ver cuántas tareas hay en **Para ti**. Es el mismo número que muestra **Para ti** en la app. Tócala para abrir la app del reloj. El mosaico **Tareas** muestra los tres primeros títulos, y la app del reloj muestra todas las tareas de **Para ti** en el mismo orden que la app. Las preguntas de tu Fleet y las tareas que queden después de las 100 primeras siguen en el teléfono. Al final de la lista se indica cuántas quedan.

Toca una tarea para leer su título, un resumen de una línea y cuándo vence («Vence mañana», «Vence el jue»). Luego pulsa **Hablar**, **Marcar como hecha** o **Posponer**. No hay un botón directo para enviar desde el reloj. Solo se puede enviar con la lectura y confirmación de Hablar, o desde el teléfono o el ordenador.

Para ahorrar batería, el reloj nunca consulta si hay novedades siguiendo un horario. El teléfono envía las tareas nuevas cuando tu Machine manda una actualización, después de una acción y cada 15 minutos mientras haya un reloj emparejado, incluso si la app del teléfono está cerrada. Si abres la app del reloj, el mosaico o la complicación y las tareas tienen más tiempo, el reloj pide otras nuevas al teléfono.

## La pequeña Machine

Añade el mosaico **The Machine** para ver el robot de tu Machine en la muñeca. Su cara LED muestra cómo va todo: tranquila, con un recuento de lo que necesita tu atención; de vez en cuando, pensando mientras trabaja en una tarea **Hazlo**; contenta cuando todo está hecho; y dormida si has cerrado la sesión en el teléfono o aún no ha respondido. Tócala para abrir la app del reloj.

Si se duerme porque el teléfono no ha respondido, vuelve a intentarlo automáticamente y se despierta cuando el teléfono responde. No hace falta abrir la app.

En las demás esferas, nuestra complicación se llama **Tareas**: muestra lo que necesita tu atención y funciona en cualquier esfera.

### Esfera de The Machine

En Wear OS 6, la app del reloj incluye su propia esfera. Aparece en la lista de esferas cuando instalas la app, pero la esfera que tienes no cambia a menos que la elijas. Para usarla, pulsa **Usar la esfera de The Machine** en la parte inferior de la app del reloj, o mantén pulsada la esfera y selecciona **The Machine**. Wear OS te pregunta una vez si permites que la app cambie la esfera. Si dijiste que no, selecciónala en la lista.

El botón solo aparece si aún no tienes esta esfera.

La esfera muestra la hora y la fecha, la pequeña Machine en el centro con una insignia que indica qué necesita tu atención y el nivel de batería en la parte inferior. The Machine forma parte de la esfera, no es una complicación que puedas cambiar. Tócala para abrir la app del reloj. Se alegra cuando todo está hecho y luego descansa para ahorrar batería.

Mientras algo necesita tu atención, adopta una pose cada vez y se mueve un poco cuando miras el reloj: saluda, lee, se estira, toma café o escucha música. Cambia de pose cada tres minutos. Por la noche bosteza y se limita a las poses tranquilas. Los fines de semana aparece una mariposa.

Mientras tu Machine trabaja en una tarea **Hazlo**, de vez en cuando se la ve trabajando: escribe, piensa o lee el periódico. El recuento no cambia. Deja de hacerlo cuando termina o, si el proceso dura más, al cabo de 10 minutos.

Puedes elegir qué muestran los dos anillos laterales: empiezan con el tiempo (o los pasos cuando no hay información del tiempo) y la frecuencia cardíaca. Mantén pulsada la esfera y pulsa **Personalizar** para cambiarlos. Toca un anillo para abrir su app. El anillo de frecuencia cardíaca abre la app de frecuencia cardíaca del reloj.

Nada más arrancar el reloj, el anillo derecho muestra tu frecuencia cardíaca o, hasta que esté disponible, lo que hayas elegido mientras el reloj lo carga. Si elegiste **Vacío** ahí, la frecuencia cardíaca vuelve a aparecer cuando se reinicia el reloj.

En la pantalla siempre activa, la esfera se vuelve gris y tenue, sin brillo, color ni movimiento. La pequeña Machine mantiene la pose y el ánimo que tenía: tranquila con su recuento, animada o dormida. La hora, la batería, los anillos y el recuento de tareas siguen actualizándose.

## Grabar notas de reuniones

Pulsa **Grabar reunión** en el reloj (o en el mosaico **Hablar**). La pantalla te recuerda que avises a las personas de la reunión de que la grabación está activada. La grabación solo empieza cuando pulsas **Empezar a grabar**.

Mientras graba, el reloj muestra un temporizador en directo, los botones **Pausar** y **Detener**, y un indicador de actividad en la esfera. Puedes grabar hasta 2 horas. **Pausar** apaga el micrófono y detiene el temporizador. **Reanudar** continúa la misma grabación.

¿Se ha quedado el reloj sin batería, se ha reiniciado o se ha actualizado durante la grabación? Las notas se basan en lo grabado hasta ese momento (hasta el último medio minuto) cuando el reloj vuelva a estar encendido y cerca del teléfono. Abre The Machine en el reloj para enviarlas enseguida.

El audio se transmite al teléfono en clips de 30 segundos. Tu Machine lo transcribe como se describe en [Entrada de voz](voice-input.md), lo relaciona con la reunión del calendario con la que coincide y redacta las notas de la reunión y las tareas de seguimiento. Si coinciden varias reuniones, va primero una con otras personas y después una a solas. Si una incluye un enlace de Zoom, Meet o Teams, va antes que una que no lo tenga. Si no hay una reunión clara, las notas se guardan como propias.

Cuando las notas estén listas, tu móvil y tu reloj muestran **Notas listas**. Una tarea llamada **Notas de tu grabación de las 14:02** (o **Notas de** seguido del nombre de la reunión) incluye el resumen completo. **Leer notas** las abre. Si nadie más se ha encargado de un siguiente paso, te corresponde a ti. Si alcanzas el límite de uso de tu IA, recibirás las notas cuando termine el periodo del límite, en un plazo de 3 días.

El audio se elimina del reloj y del teléfono en cuanto tu Machine confirma que ha recibido cada clip. No se envía nada a terceros, salvo al proveedor de IA configurado en tu Machine.

## Escuchar todo el día

Es un experimento, desactivado de forma predeterminada. Solo se activa si lo enciendes tú con `"wear_listen_all_day": true` en el `config.json` de tu Machine. No está disponible en ningún otro sitio. Cuando está activado, la pantalla principal del reloj muestra **Escuchar todo el día**.

Mientras escucha, **Escuchando todo el día** aparece al principio de la pantalla principal, con un punto rojo, y la esfera muestra el icono de actividad. Toca una vez para pausar y apagar el micrófono. **Dejar de escuchar** lo desactiva.

El reloj solo conserva la voz: sonidos con el tono de una persona hablando, que varía como lo hace una voz. Cada fragmento de conversación, que termina tras un minuto de silencio o al cabo de 10 minutos, se envía a tu Machine. Si el fragmento coincide con una reunión del calendario, se añade a las notas de esa reunión.

El resto se guarda discretamente como conversaciones: los fragmentos separados por unos minutos o menos se agrupan en una conversación, con una transcripción y un conjunto de notas. Se añaden a las búsquedas, a tu Graph y a la memoria, como las demás fuentes, pero no crean una tarea llamada «Notas de tu grabación». Solo se crea una tarea si hay un seguimiento real, como algo que prometiste o que alguien te pidió, y la conversación queda como fuente.

Cada una aparece también como una línea fina en tu [Calendario](calendar.md#conversations-outside-a-meeting), donde puedes abrirla o eliminarla. Pregúntale a [Chat](main-chat.md) «¿De qué hablé anoche?» y te las resumirá.

El silencio, los ruidos como el roce, los pasos o el tráfico, los sonidos constantes como los de un ventilador o una nevera y los sonidos breves nunca salen del reloj. Tampoco lo hace un fragmento con muy poca voz ni la música que casi no se interrumpe, como mucha música pop. Se conserva la conversación que suena en la tele o con música de fondo suave. Si la música suena casi tan alta como la conversación, puede que no se conserve. El audio de cada fragmento se elimina del reloj y del teléfono cuando tu Machine lo recibe.

Después de actualizar la app, reiniciar el reloj o si el reloj la detiene para liberar memoria, Android no permite que una app vuelva a activar el micrófono por sí sola. En ese caso, la esfera y las notificaciones muestran **Escucha detenida tras una actualización** (o tras un reinicio). Toca una vez para volver a empezar. Si pausaste o detuviste la escucha, se mantiene así y no se muestra ningún aviso.

Tener el micrófono abierto consume batería, así que cuando no hay ruido el reloj solo toma muestras: escucha medio segundo cada 5 segundos y mantiene el micrófono apagado y el reloj en reposo entre muestras. En cuanto detecta algo que podría ser una voz, el micrófono permanece encendido hasta que termina ese fragmento. Por eso, normalmente se pierden los primeros 2 o 3 segundos de una conversación, y a veces hasta unos 5. De todas formas, los comentarios breves nunca se conservan.

El micrófono también se apaga automáticamente cuando te quitas el reloj, activas el modo descanso o el modo cine. En ese caso, la pantalla principal muestra **Fuera de la muñeca: micrófono apagado** u **Hora de dormir: micrófono apagado**. La escucha se reanuda automáticamente cuando vuelves a ponerte el reloj. No todos los relojes avisan a las apps cuando te los quitas.

Para reducir el coste del envío, el reloj comprime el audio hasta dejarlo en una décima parte de su tamaño (si la app del teléfono está actualizada) y lo envía en lotes cada pocos minutos, en vez de cada 30 segundos. Si está cargando, lo envía enseguida. Por eso las notas tardan unos minutos en llegar.

Un segundo experimento, `"listen_richer_notes": true`, añade más detalles a las notas. Un fragmento solo se asocia a una reunión a la que vayas a asistir: nunca a una que hayas rechazado, a la reunión de un compañero en un calendario compartido en la que no participes ni a un bloque de concentración. Si esa reunión tiene su propia transcripción, de Google Meet, Zoom u otra app de reuniones, las notas se redactan a partir de ella cuando termina la reunión.

Si está activado, una conversación fuera de una reunión recibe un título breve que indica de qué trataba, en vez de «Conversación».

Un tercer experimento, `"listen_voice_labels": true`, indica quién dijo cada cosa. Tu Machine distingue a las personas por sí sola: tus intervenciones aparecen como «Tú» y las demás como «Speaker 2», «Speaker 3», etc. Además, las notas atribuyen cada promesa a quien la hizo. Si se puede identificar claramente a alguien por los invitados de la reunión o por un nombre dicho en voz alta, las notas usan ese nombre.

Solo aprende cómo suena tu voz a partir de tus propias entradas de voz: primero úsala durante un minuto en total. Lo que aprende se queda en tu Machine. En **Ajustes**, **General**, **Tu voz**, **Eliminar** puedes borrarlo. Las voces de otras personas solo se conservan mientras se procesa un fragmento, nunca se guardan y no se envía audio fuera de tu Machine para esto. A veces las etiquetas pueden equivocarse, sobre todo en intervenciones breves.

En **Dejar de escuchar**, el reloj muestra el consumo por hora cuando han pasado 15 minutos y, después, el nivel de batería al empezar a escuchar y el actual. El tiempo en el cargador no cuenta. El cálculo vuelve a empezar cuando quitas el reloj del cargador. Cuando dejas de escuchar, se conserva la última medición. Avisa a las personas que tengas cerca cuando esté activado.

## Cuando no tienes el teléfono cerca

Si no tienes el teléfono cerca, el reloj muestra **Móvil no conectado**. La función **Hablar** en directo necesita el teléfono y no se inicia hasta que vuelva a conectarse. Las acciones como **Añadir una tarea**, **Marcar como hecha**, **Posponer** y los clips grabados de reuniones se quedan guardados de forma privada en el reloj y se envían automáticamente cuando el teléfono vuelve a conectarse. Si no se puede acceder a tu Machine, se quedan en cola y se vuelven a intentar.

Las grabaciones pendientes de envío nunca se eliminan automáticamente. En **Grabar reunión** aparecen con las opciones **Enviar ahora** y **Descartar**.

Todo lo que esté pendiente pertenece a la Machine en la que tenías iniciada la sesión en el teléfono cuando lo creaste. Si ahora has iniciado sesión en otra Machine, el reloj lo descarta y te lo indica, en lugar de enviarlo a esa otra Machine.
