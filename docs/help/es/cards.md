---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesite tu atención, lista para que des tu visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ff58b83e24d08ef0
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque haya varios mensajes.

Los chats que ya has respondido, las conversaciones de soporte que gestiona tu equipo o las propuestas que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde aparecen las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba aparece un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisará en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (antes hace falta que decidas o respondas; si el trabajo no puede continuar o utilizarse sin algo que solo tú puedes aportar, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una preparación para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen novedades desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se enviarán más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas completadas, de la más reciente a la más antigua, con la hora de finalización, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen estar terminadas aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que tomó tu Machine, como el motivo por el que eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué aprendió tu Machine. Los pasos habituales no llevan nota. Usa fuentes de la propia área de la tarea y omite las que se mantienen privadas.

Después de enviar algo, aparece una nota breve que indica adónde fue la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Si tu respuesta necesita una comprobación, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo prometa que harás el trabajo, como «Lo enviaré el martes», no cierra la tarea. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes buscarla por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo que ya ha vencido o vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, de más reciente a más antiguo. La tarea mantiene su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparece lo que ya ha vencido o vence mañana o antes, y después el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto, aparecen las tareas más importantes y, al final, las que van perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: la importancia del asunto, las promesas que hiciste, si hay una fecha límite esta semana, lo cercana que eres a las personas implicadas y si esperar empeora las cosas o hace que el asunto pierda relevancia. No tienes que configurar nada y no hay ningún coste adicional de IA.

Con los [objetivos](dashboard.md) activados, las tareas que ayudan a avanzar en uno de ellos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Si la tarea sigue abierta, **Reabrir** la vuelve a poner en tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje muestra que ya está hecho, la tarea se cierra sola al cabo de un día, con **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se hizo antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo necesita una respuesta se cierra sola cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierran.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo escribió.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso correspondiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive.

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve a aparecer la mañana antes de la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya ha pasado. Indica a quién sigue esperando y muestra el botón **Escribe un mensaje para recordar**: un borrador breve para que lo revises y envíes. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te tocaba responder, la tarea puede pasar a **Hecho** cuando tu respuesta resuelva el asunto. Una respuesta que solo prometa que harás el trabajo no la cierra.

Si la tarea consiste en esperar un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: queda en **Esperando a otros** hasta que un mensaje indique que ya se ha obtenido el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar qué cuenta como hecho, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y explica por qué.

Si la respuesta ya aparece en otra tarea, como una respuesta a otra persona, se cierra la tarea que estaba pendiente y te indica dónde está, con **Deshacer**, para que una misma respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de insistir. Si aparece ahí y no lo hacía cuando la tarea empezó a estar pendiente, se comprueba de la misma forma antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y la fecha límite aún no ha llegado, vuelve a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades cuando no llegan mensajes nuevos ni haces nada en ella, como enviar un mensaje por el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También las importantes, las que empeoran con la espera, las que incluyen una promesa tuya y las que ayudan a alcanzar un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como No hace falta todas las tareas de Más antiguos con una sola confirmación, igual que **No hace falta** las marca de una en una, con **Deshacer**. Si una tarea recibe novedades, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje por el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta un máximo de tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, lo verás en la línea, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Cuando está activo Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas. Los avisos sobre tu Machine, como que un componente se reinicia continuamente, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que cuenta, por ejemplo, **Resumen de ayer por la tarde** · 12 completadas, 3 abiertas. Púlsala para volver a leer ese resumen y usar **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Cuando se juntan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se pliegan en una fila con sus nombres, primero lo que más necesita tu atención. Pulsa un nombre para abrir ese elemento o **Todo**, con el número correspondiente, para abrirlos todos, incluidos los que no caben en la fila. Si hay tres o menos, se muestran por separado. Los límites de uso, **Te necesita** y otros avisos nunca se pliegan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue pendiente, tanto para Trabajo como para Personal, o solo para el filtro que tengas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También se mueve lo que puede leer y enviar. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita pasar a tu otra área y todos los mensajes de origen están allí, se mueve sola y continúa. De lo contrario, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que añadas sin elegir Trabajo ni Personal se moverá sola cuando encuentre el área que le corresponde. Hasta entonces, no será ni de Trabajo ni Personal y seguirá siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa, y una tarea sobre tu vida personal, como un familiar que escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre permanece donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero nunca adónde responde: las respuestas siempre se envían donde está la conversación, incluso después de mover la tarea, salvo que elijas otro método.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te las presenta de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En un ordenador, `O` la inicia, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como No hace falta, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la última acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardan las tareas a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en Mac) envía lo que hayas escrito y Esc vuelve a la tarea. Entonces, la tarea muestra **Reescribiendo…** y tus palabras. Enter pasa a la siguiente mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del proceso con la marca **Nuevo borrador**.

Si debajo del cuadro aparece una sugerencia de edición, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen durante el proceso: **Responder** permite dar tu respuesta. Las tareas que aún se están preparando se incorporan cuando estén listas. Al final, se cuentan las tareas enviadas o cerradas y las que todavía se están preparando.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo recibido cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación en el momento.

**Revisar ahora** lee todas las fuentes en el momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla y usa **Detalles**, que abre Comprobaciones dentro de Conexiones. Si tienes tareas abiertas, pulsa **Comprobado 10:03** en la parte superior: verás lo que leyó la última comprobación y lo que ocurrió, junto con **Revisar ahora**. Ahí también se indica cuándo se ejecuta una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare mantienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas que indica lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, se indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién escribió, el asunto o las primeras palabras, y la nueva tarea o el motivo por el que no hacía falta ninguna, como «Solo estás en copia, está respondiendo un compañero» o «La reunión ya está prevista para el jueves». Si la comprobación solo indica un motivo impreciso, no se muestra ningún motivo para el hilo. Pulsa uno para leerlo junto con los mensajes anteriores y posteriores.

Se muestran los 10 primeros y, al pulsar debajo, aparece el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. El correo sobre facturación, tu periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer una tarea](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, se indica primero el nombre y el tamaño, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, aparece el canal debajo de **Dónde**. En un chat privado, aparece la persona.

Si una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea pendiente también marca la conversación como hecha. Si vuelves a abrir la tarea, la conversación se reactiva. Los chats permanecen en la Bandeja de entrada hasta que marques el chat como hecho. Posponer una tarea nunca pospone la conversación.

**Pedir cambios** permite especificar qué cambiar: cómo hacer algo o, cuando el borrador está listo, qué cambiar en él. Si dejas el texto a medio escribir, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea permanece donde estaba y conserva a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y se muestra un motivo breve.

Un borrador preparado puede incluir **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece con los demás botones cuando caben en una línea. En el móvil, está a la vista en las tareas listas que no tienen borrador o que te hacen una pregunta; de lo contrario, aparece en la parte superior de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje para quitarlo o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro medio, como responder en Gmail o Slack, o asistir a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho por otro medio: tus propios correos o mensajes de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas del área de Trabajo o Personal correspondiente. No se muestra en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** elimina el vínculo.

Para que se complete de otra forma, díselo en su **Chat**. La respuesta solo indica lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no se ha podido cambiar algo, como una fecha de vencimiento, te lo dirá.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer periódicamente](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiar el nombre de la tarea. También puedes pedírselo en su chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve a aparecer sola cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo se reactivó y aparece en el orden de las tareas nuevas. El chat continúa donde lo dejaste, incluso si han pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica. Las facturas que se pagan automáticamente, como una domiciliación bancaria o una tarjeta guardada, no. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la devuelve durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola cuando pasa esa hora. Se mueve a **Hecho / descartado** con el motivo «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque alguien se lo pidió y la otra persona dijo que sí, la tarea se cierra sola. **Deshacer** la devuelve durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal cual.

Cuando un mensaje nuevo cambia los planes, por ejemplo, si una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta», su chat indica «Actualizado:» y explica el motivo, y **Deshacer** la devuelve durante un día.

En las primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te dice quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con un título. La línea de debajo indica de quién trata, la organización cuando corresponda (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en el Graph.

Los nombres y las organizaciones muestran su foto o logotipo si hay uno en el Graph; de lo contrario, aparecen sus iniciales. Si un logotipo no se ve bien en tamaño pequeño, como uno blanco sobre un fondo transparente o un logotipo horizontal con texto, también se muestran las iniciales.

A veces, una línea discreta indica qué se desconoce, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece cuando el último contacto es antiguo o sigue sin respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa Conectar a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas completadas conservan el título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede, junto al logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat que puedes responder como tal, con un cuadro para escribir, o un correo como hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas de inmediato si es una respuesta de Slack o un correo.

Si el borrador tiene en cuenta la opinión de alguien en otro lugar, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Deja de aparecer cuando una actualización sustituye ese borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de más antiguo a más reciente: los mensajes anteriores al que originó la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade los mensajes más antiguos. El resto del hilo de correo aparece plegado encima y debajo del mensaje. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber más sobre títulos largos de conversaciones, nombres de remitentes y tablas anchas.

Los mensajes se abren de la misma forma desde la búsqueda, el Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

**Detalles** de un correo muestra solo la información que no aparece en su encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra los mensajes anteriores al inicio del hilo. **Abrir en Slack**, o la app propia del mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas completadas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa primero **Mostrar más**. Copiar pone solo el valor en el portapapeles, incluidos los saltos de línea.

Las tareas «Esperando a» enlazan con tu último mensaje a esa persona, el que estás esperando: «Correo a Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para lo que necesites. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área correspondiente según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadirla, la próxima vez seguirán ahí el texto y las opciones que elegiste, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, por ejemplo, «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu propio idioma. El icono del calendario incluye accesos rápidos y **Elegir fecha**.
- **Se repite**: vuelve a aparecer periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde viene, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). × quita un archivo.

Los archivos permanecen en la tarea y The Machine los lee cuando trabaja en ella. No hace falta añadir nada más: crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
