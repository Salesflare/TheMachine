---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a73eddb3a3be4e59
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque incluya muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba aparece el último paso que confirmaste, como un formulario o un problema que se ha resuelto mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (necesita primero una decisión o respuesta tuya; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, debajo del título aparece una línea que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un resumen de reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora en que se terminaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen notas. Usa fuentes de la misma área que la tarea y omite las que se mantienen privadas.

Después de enviar algo, aparece una nota breve que indica adónde ha ido la tarea, como «Enviado. Pasó a Hecho» o «Enviado. Pasó a Más tarde hasta el lunes». Una respuesta que solo prometa hacer el trabajo, como «Te lo envío el martes», mantiene abierta la tarea: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por la persona a quien se enviaron, también en Más tarde y Hecho.

En **Para ti**, primero aparecen las tareas atrasadas o que vencen mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, aparecen de la más reciente a la más antigua. Una tarea mantiene su posición mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas atrasadas o que vencen mañana o antes, y luego el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de las tareas que vencen pronto aparecen las más importantes. Las que van perdiendo relevancia quedan al final. Tu Machine lo decide según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, la relación que tienes con esas personas y si esperar empeora la situación o hace que importe menos. No tienes que configurar nada y no hay costes adicionales de IA.

Si tienes [objetivos](dashboard.md) activados, una tarea que impulse uno de ellos aparece antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje confirma que ya está terminada, se cierra automáticamente al cabo de un día y puedes pulsar **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo ya estaba hecho antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example para sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». Muestra a esa persona con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba estos mensajes con la persona cuya dirección ya tienes, nunca con quien los ha escrito.

Una tarea que todavía dependa de otra persona, como una revisión o una respuesta, indica **Esperando a:** ese paso. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la vuelva a mostrar.

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, en esa fecha si es más tarde hoy o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior está en **Detalles**.

Si la tarea depende de un resultado que otra persona tiene que entregar, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toca hacer el seguimiento, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden, e indica qué ha comprobado. Si algo es diferente, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y explica por qué.

Si la respuesta de la otra persona ya aparece en otra tarea, como una respuesta suya a un mensaje, la tarea que estaba esperando se cierra y enlaza a la otra, con **Deshacer**, para que una respuesta genere una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de hacer el seguimiento. Si aparece allí y no aparecía cuando la tarea empezó a esperar, se comprueba de la misma manera antes de cerrar la tarea. Tu Machine solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, tu Machine vuelve a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas al cabo de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si esperas, las que has prometido y las que ayudan a un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como no necesarias todas las tareas de Más antiguos con una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, aparece una vez la pregunta **¿Aún hace falta?**. **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto, hasta tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba las novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece una línea que lo explica, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como una parte que no para de reiniciarse, no es de Trabajo ni de Personal y solo aparece en Todo.

La línea de la parte superior de la lista también te lleva directamente a la otra vista: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y qué incluía, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Pulsa la fila para volver a leer el resumen y usa **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si se acumulan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero el que más necesita tu atención. Pulsa un nombre para abrir ese elemento o **Todo** con el número para abrirlos todos, incluidos los que no caben en la fila. Si hay tres o menos, se muestran normalmente. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo del área que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia de área aquello que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando descubre dónde corresponde. Hasta entonces, no pertenece a Trabajo ni a Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa. Las tareas sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, son personales desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, pero nunca adónde responde: la respuesta siempre va a la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista, y muestra cada borrador completo con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como no necesaria, `→` la omite, `←` vuelve a una que hayas omitido, `Z` deshace la acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que hayas escrito y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** con tus indicaciones. Pulsa Intro para continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del recorrido con la marca **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el recorrido: **Responder** permite contestar. Las tareas que todavía se están preparando se añaden en cuanto están listas. Al terminar, se indica cuántas cosas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, entre las 00:00 y las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea durante la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba los mensajes de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no hay tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones dentro de Conexiones. Si hay tareas abiertas, pulsa **Comprobado 10:03** en la parte superior: muestra qué ha leído la última comprobación y qué ha ocurrido, con **Revisar ahora**. En ese mismo lugar también se indica cuándo se ejecutará una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas que indica qué ha encontrado en todas las fuentes consultadas, por ejemplo: «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya están en tu lista siguen pendientes. Si una tarea nueva tiene que esperar a un momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada conversación de correo, chat y notificación, con el icono de su fuente: quién escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estás en copia. Responde un compañero» o «La reunión ya está programada para el jueves». Una conversación no muestra ningún motivo si la comprobación solo encontró uno poco claro. Pulsa una para leerla y ver qué se dijo a su alrededor.

Se muestran los 10 primeros resultados. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos de tu Machine, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. El correo sobre la facturación, la prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer una tarea](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía el mensaje del chat. Si es un grupo, primero lo indica con el nombre y el número de personas, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Si una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea pendiente también marca la conversación como hecha. Si reabres la tarea, la conversación vuelve a aparecer. Los chats permanecen en la Bandeja de entrada hasta que marcas el chat como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando el borrador está listo, qué cambiar en él. Si dejas el texto a medias, estará ahí cuando vuelvas. **Cancelar** lo descarta.

Después de pulsar **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. Lo que has pedido aparece debajo de **Aplicando el cambio…**, en el cuadro donde lo escribiste. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, el borrador anterior se conserva junto con un motivo breve.

Un borrador preparado puede incluir **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En el ordenador, aparece junto a los demás botones cuando caben en una línea. En el móvil, está a la vista en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, está al principio de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje para quitarlo o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: un correo o mensaje tuyo a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de su área de Trabajo o Personal. No aparece en la tarea. Se incluye en tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres que se dé por hecha de otra manera, indícalo en su **Chat**. La respuesta solo menciona lo que ha cambiado, como si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** recupera una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje de esa persona, pero no cuando respondes tú. Entonces muestra cuándo volvió y se ordena como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, genera una tarea con el importe, la fecha de vencimiento y los datos de pago que indique. Las facturas con pago automático, como la domiciliación bancaria o una tarjeta registrada, no generan tareas. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine revisa tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y ha respondido que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo pone en pausa: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, si una fiesta cambia de local o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Las tareas que sigan siendo relevantes se adaptan al nuevo plan. Las que ya no tengan nada pendiente pasan a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» y el motivo. **Deshacer** las recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te dice quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con el título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Si Graph tiene una foto o un logotipo, aparecen junto al nombre y la organización. Si no, se muestran sus iniciales. Si el logotipo no se distingue en tamaño pequeño, por ejemplo, porque es blanco sobre fondo transparente o porque es un logotipo alargado con texto, también se muestran las iniciales.

A veces aparece una línea discreta que indica qué datos se desconocen, como «Último contacto por correo hace 12 días; no ha habido nada más». Se muestra cuando la última comunicación con esa persona es antigua o no tiene respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para conectarlo.

El título indica qué hay que hacer y solo cambia si eso también cambia. Las tareas hechas conservan el título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador aparece una línea tenue con el mensaje del que procede y el logotipo del servicio. Púlsala para abrir esa conversación en la misma ventana que la Bandeja de entrada: un chat que puedes responder como tal, con el cuadro de texto, o un correo con el hilo y **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador incorpora la aportación de otra persona en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores a la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, igual que en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, marcado con una flecha hacia atrás en el menú **⋮**, cierra el mensaje y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o suelta archivos en la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en la Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes antiguos citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin procesar `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas en Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta sección.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o la app del mensaje está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas aparecen de forma resumida; el mensaje del que proceden está en **Detalles**.

Una tarea que indique «Esperando a» enlaza con tu último mensaje a esa persona, el que estás esperando que responda: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para lo que necesites. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que corresponda según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se conservan para la próxima vez, pero no los archivos. Pulsa **Descartar** en el mensaje para eliminarlos.

- **Vence**: escribe una fecha o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o suelta archivos en el formulario. En el móvil, pulsa la cámara que aparece al lado para hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. No necesitas nada más: crea una tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
