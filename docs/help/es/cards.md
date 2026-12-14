---
title: Tareas
area: cards
summary: Una tarea por cada asunto que te necesita, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 535edd221e88a5a2
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo te necesita. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como enviar un formulario o resolver un problema, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo durante un día, y también recibirás un aviso en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un resumen para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, empezando por las más recientes, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, por ejemplo, por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos normales no incluyen ninguna nota. Usa fuentes del área de la propia tarea y omite las que se hayan mantenido privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lunes». Si la respuesta solo promete que hará el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, aparecen primero las tareas más recientes. Una tarea mantiene su lugar mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes; después, el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que van perdiendo sentido. Tu Machine lo decide según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, lo cerca que estás de las personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no hay costes adicionales de IA.

Con los [objetivos](dashboard.md) activados, las tareas que hacen avanzar uno de tus objetivos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje muestra que el trabajo está terminado, la tarea se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo ya estaba hecho antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierran.

Cuando el remitente usa una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a esa persona con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica el paso con **Esperando a:**. Aparece en **Esperando a otros**, plegada encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que respondas con una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya ha pasado. También indica de quién sigue pendiente.

Si la tarea depende de que otra persona entregue un resultado, como un contrato firmado, en **Detalles** aparece como **Hecho cuando**. Enviar tu parte no la cierra: queda en **Esperando a otros** hasta que un mensaje indique que el resultado está listo; entonces se cierra automáticamente, con el resultado y **Deshacer**. Si no llega nada cuando toque insistir, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden e indica qué ha comprobado. Si hay alguna diferencia, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y lo explica.

Si la respuesta de la otra persona ya está en otra tarea, como una respuesta a un mensaje que le enviaste, se cierra la tarea que estaba esperando y se enlaza con la otra, con **Deshacer**. Así, una respuesta corresponde a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo que te incluirá, tu Machine consulta la página cuando toca insistir. Si aparece ahí y no aparecía cuando la tarea empezó a esperar, también lo comprueba antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. En caso contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. Se considera que no hay novedades si no hay mensajes nuevos ni acciones tuyas, como enviar un mensaje en el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a cumplir un objetivo, salvo que estén perdiendo sentido. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una sola confirmación, igual que **No hace falta** permite hacerlo una a una, con **Deshacer**. Si hay novedades en alguna, vuelve a Para ti.

Una tarea que nadie haya tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes un mensaje en el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede recibir una tarea con un siguiente paso concreto, como máximo tres veces por semana. Consulta [Proyectos](projects.md).

Cuando nada te necesita, tu Machine descansa y deja la lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece en la línea, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. En el móvil y el ordenador aparece la misma selección. Si tienes Trabajo o Personal activado, **Mostrar todo** vuelve a mostrar todas las tareas. Los avisos sobre la propia Machine, como que un componente se reinicia constantemente, no son de Trabajo ni de Personal, así que solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: si tienes **Solo personal** activado, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre del último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leer el resumen y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses la **×**, estará disponible en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la opción que hayas filtrado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrirlo. En **Detalles**, **Proyecto** permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

En **Detalles**, **Área** permite mover una tarea a la otra área. También se mueve lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita acceder a la otra área para continuar y todos los mensajes de origen están ahí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo**, y no se mueve nada hasta que la pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentre su área. Hasta entonces, no pertenece ni a Trabajo ni a Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los mensajes de otra de tus empresas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia enviado a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un mensaje de un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece y con quién se comparte una tarea, nunca dónde se responde: la respuesta siempre va a la conversación original, también después de moverla, a menos que elijas otra forma.

Una tarea Personal de este tipo sigue respondiendo desde la dirección del trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite avanzar por ellas de una en una, en el orden de la lista. Muestra cada borrador completo y ofrece **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como completada y pasa a la siguiente, con Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como completada, `S` la pospone, `→` la omite y Esc detiene el proceso. El encabezado indica cuánto se tarda a tu ritmo, como «unos 2 min».

**Pedir cambios** sustituye los botones por un cuadro de texto. Ctrl+Enter (⌘Enter en un Mac) envía lo que hayas escrito y Esc vuelve a la tarea. Después, aparece **Reescribiendo…** con tus instrucciones, y puedes pulsar Enter para continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del proceso con la marca **Nuevo borrador**.

Si debajo del cuadro aparece un cambio sugerido, púlsalo para pedirlo directamente.

Las tareas que te hacen una pregunta también se incluyen en el proceso: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuenta lo que se ha enviado o cerrado y lo que sigue en preparación.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo recibido cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, avisos y recibos se incluyen en la siguiente comprobación, dentro de la hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, la sección Comprobaciones indica «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes, desplazas la pantalla en la app, escribes en un chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba todo al momento.

**Revisar ahora** lee todas las fuentes inmediatamente. Si no tienes tareas abiertas, pulsa la línea de tu Machine para ver **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, en el ordenador aparece en la parte superior. Solo se muestra una línea breve mientras se ejecuta una comprobación o cuando ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en cada fuente que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya están en tu lista siguen pendientes como antes. Si una tarea nueva se reserva para un momento más oportuno, como el resumen de la mañana, la línea indica hasta cuándo: «1 tarea reservada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo en copia, está respondiendo un compañero» o «La reunión ya está fijada para el jueves». Si la comprobación solo ha dado un motivo impreciso, el hilo no muestra ninguno. Pulsa un elemento para leerlo junto con los mensajes anteriores y posteriores.

Se muestran los 10 primeros; pulsa debajo para ver el resto. El número que aparece junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece visible durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus respuestas para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que te envía tu Machine, como el resumen de la mañana o un aviso de una corrección, nunca se leen ni se muestran en la lista. Los correos sobre la facturación, la prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

Si una tarea está vinculada a una conversación de la [Bandeja de entrada](inbox.md), al posponerla también se pospone la conversación. Si marcas como hecha la última tarea pendiente, también se marca como hecha la conversación. Al reabrir o dejar de posponer la tarea, la conversación vuelve a aparecer.

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

Un borrador preparado puede incluir **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir cambios.

**Marcar como hecho** significa que ya está resuelto. En un ordenador, aparece junto a los demás botones cuando caben en una sola línea. En el móvil, siempre está a la vista en una tarea lista sin borrador o en una que te hace una pregunta. En los demás casos, está en la parte superior del menú **…**. La tarea desaparece de la lista enseguida y el mensaje muestra **Deshacer**. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro lado, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho por otro lado: tus correos o mensajes de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea y forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para hacerla de otra forma, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, como si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, puedes indicar el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». Tu título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando pasa algo nuevo, como un mensaje nuevo de otra persona, pero no cuando respondes tú. Entonces indica que ha vuelto y se ordena como una tarea nueva. El chat continúa donde lo dejaste, incluso después de varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluya. Las facturas que se pagan automáticamente, como una domiciliación o un pago con una tarjeta guardada, no se convierten en tareas. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo era importante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine revisa los chats recientes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal cual.

Si un mensaje nuevo cambia el plan, por ejemplo, porque se ha cambiado el lugar de una fiesta o se ha cancelado una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». El chat indica «Actualizado:» y explica el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te indica quién lleva más tiempo esperando tu respuesta. Primero se prepara un borrador de esa respuesta, para que esté listo cuando llegues.

Cada tarea empieza con su título. La línea debajo indica de quién trata, la organización si tiene que ver con una (no solo porque esa persona trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, aparecen sus iniciales. Si un logotipo no se distingue bien en pequeño, por ejemplo, si es blanco sobre un fondo transparente o una marca denominativa muy ancha, también aparecen las iniciales.

A veces, una línea discreta indica qué se desconoce, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece si la última comunicación con esa persona es antigua o no tiene respuesta, e indica qué canales no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de hacer conjeturas.

Si se menciona un canal que no está conectado, pulsa Conectar a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Una tarea hecha conserva su título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat al que puedes responder como chat, con el cuadro de texto, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en una aportación que alguien ha hecho en otro lugar, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo: «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de más antiguo a más reciente: primero, los mensajes anteriores al que originó la tarea y, después, las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y aparecen abiertos, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y junto a una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra los archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre allí en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores que cita aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo ver títulos de conversaciones largos, nombres de remitentes y tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Llevan la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparece la información que no está en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta sección.

En una conversación de Slack, las respuestas del hilo también muestran lo que se dijo antes de que empezara. **Abrir en Slack** o abrir el mensaje en su propia app está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto, el área (pulsa una opción para cambiarla), tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea hecha se mantiene breve; el mensaje de origen aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, la próxima vez se conservarán el texto y las opciones que hayas elegido, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «en 2 horas». También puedes usar tu propio idioma. El icono del calendario ofrece accesos rápidos y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica su origen, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, puedes hacer una foto con la cámara que aparece al lado. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee mientras trabaja en ella. Puedes añadir solo archivos: completará los datos de la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas; púlsalas para verlas a tamaño completo.
