---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 89216e783d12a640
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque haya varios mensajes.

Un chat al que ya has respondido, una conversación de asistencia que lleva tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de la lista.

## Dónde aparecen las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, muestra un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te llega al móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (necesita primero que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una presentación de reunión o el resumen diario, una línea que indica que solo hay que leerlo y no hay nada que hacer (**Hecho** la quita).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas completadas, de la más reciente a la más antigua, con la hora a la que se completaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen estar ya completadas llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como por qué eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen una nota. Usa fuentes de la misma área de la tarea y omite las que se mantienen privadas.

Después de enviar, aparece una nota breve que indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si la respuesta solo promete que se hará el trabajo, como «Te lo enviaré el martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por el destinatario, también en Más tarde y Hecho.

En **Para ti** aparecen primero las tareas atrasadas o que vencen mañana o antes, después las preguntas de tu Fleet, luego las tareas de seguimiento de los tableros y, por último, el resto. Dentro de cada grupo, las más recientes aparecen primero. La tarea conserva su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, aparecen primero las tareas atrasadas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Justo después de las tareas que vencen pronto, aparecen las más importantes. Al final quedan las que están perdiendo relevancia. Tu Machine lo determina con la información que ya tiene: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, la cercanía que tienes con esas personas y si esperar puede empeorar la situación o restarle relevancia. No hay que configurar nada ni pagar un coste adicional de IA.

Si tienes [objetivos](dashboard.md) activados, las tareas que contribuyen a uno de tus objetivos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a la lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que ya está hecho, la tarea se cierra automáticamente al cabo de un día y aparece **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se completó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierran.

Si un mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a la persona con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso que falta. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive.

Lo mismo ocurre después de que hagas una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. Indica a quién sigue esperando y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior está en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te tocaba responder, la tarea puede pasar a **Hecho** cuando tu respuesta resuelva el asunto. Una respuesta que solo prometa que se hará el trabajo la mantiene abierta.

Cuando una tarea se refiere a un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje muestre el resultado. Entonces se cierra automáticamente con el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar lo que cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si hay alguna diferencia, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta ya aparece en otra tarea, como una respuesta que les has enviado, la tarea que estaba esperando se cierra y te lleva a la otra, con **Deshacer**, para que una sola respuesta genere una sola tarea.

Si el resultado aparecerá en una página web pública que se menciona en los mensajes, como un artículo que incluirá tu nombre, tu Machine consulta esa página cuando llega el momento de insistir. Si aparece allí y no aparecía cuando la tarea empezó a esperar, se comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea que lleva una semana sin novedades pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas unos días después. No hay novedades si no hay mensajes nuevos ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a alcanzar un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como No hace falta todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace una por una, con **Deshacer**. Si una tarea recibe algo nuevo, vuelve a Para ti.

Si nadie toca una tarea durante una semana, aparece una vez la pregunta **¿Aún hace falta?**. **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen matinal. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine se queda inactiva y la lista aparece vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, aparece una línea que lo explica, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Las alertas sobre tu Machine, como una parte que se reinicia continuamente, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también te lleva directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el resumen matinal o vespertino más reciente y lo que incluye, por ejemplo, **Resumen de ayer por la tarde** · 12 completadas, 3 abiertas. Púlsala para volver a leerlo, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, se ocultará en todos tus dispositivos hasta el siguiente resumen.

Cuando se acumulan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se pliegan en una fila con sus nombres, empezando por lo que más necesita tu atención. Pulsa un nombre para abrirlo o **Todo** y su número para verlos todos, incluidos los nombres que no caben. Si hay tres o menos, se muestran tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se pliegan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue abierto, tanto en Trabajo como en Personal, o solo en el área que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia con ella el contenido que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Si añades una tarea sin elegir Trabajo o Personal, se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces, no aparece ni en Trabajo ni en Personal, y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita leer otros mensajes de la otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otras empresas tuyas se asignan a las tareas de esa empresa, y una tarea sobre tu vida personal, como un familiar que escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece y con quién se comparte, nunca adónde responde: la respuesta siempre se envía a la conversación correspondiente, aunque la tarea se haya movido, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las va mostrando de una en una, en el orden de la lista, con el borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como no necesaria, `→` la omite, `←` vuelve a una tarea que habías omitido, `Z` deshace la última acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto con tus indicaciones, y puedes pulsar Intro para continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final del proceso, marcado como **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, púlsala para pedir ese cambio al momento.

Las tareas que te hacen una pregunta también aparecen en el proceso: **Responder** permite dar tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuentan los elementos enviados o cerrados y los que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando haya 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleve 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, dentro de la hora.

Por la noche, desde las 00:00 hasta las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que las tareas estén listas antes del resumen matinal. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones vuelven a funcionar con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: muestra lo que leyó la última comprobación y qué encontró, con **Revisar ahora**. Ahí también se indica cuándo se ejecutará una comprobación, si ha fallado o si se ha retrasado. También puedes preguntárselo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas que indica lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en la lista siguen igual. Si una tarea nueva se espera hasta un momento más conveniente, como el resumen matinal, la línea indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras y la nueva tarea que ha generado o por qué no hacía falta, como «Solo estaba en copia. Un compañero está respondiendo» o «La reunión ya está programada para el jueves». Un hilo no muestra ningún motivo si la comprobación solo ha encontrado uno poco claro. Pulsa uno para leerlo junto con los mensajes relacionados.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. Un número después del nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta los correos que recibes. Tu Machine lee tus respuestas para entender el contexto y las promesas, pero no las cuenta como correo nuevo. Nunca lee ni muestra los correos que te envía, como el resumen matinal o un aviso de reparación. Los correos sobre facturación, el periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer una tarea](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, primero lo indica con el nombre y el número de personas, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, aparece el canal bajo **Dónde**. En un chat privado, aparece la persona.

Si una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca como hecha la conversación. Si reabres la tarea, la conversación vuelve a aparecer. Un chat permanece en la Bandeja de entrada hasta que lo marques como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué puedes cambiar: cómo hacerlo o, cuando el borrador está listo, qué modificar. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y tal como lo dejaste. Lo que has pedido aparece donde lo escribiste, bajo **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y aparece un motivo breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En el ordenador aparece junto a los demás botones si caben en una línea. En el móvil está a la vista en las tareas listas sin borrador o que te hacen una pregunta. De lo contrario, aparece en la parte superior de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otra parte, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula con la tarea lo que hayas hecho en otra parte: un correo o mensaje de chat que hayas enviado a sus participantes o una reunión con ellos a la que hayas asistido, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para pedir que se complete de otra forma, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, como una posposición y hasta cuándo. Si no se ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md) o [pide una revisión](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo, «Cámbiale el nombre a…». Se conserva el título que elijas.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de la otra persona, pero no cuando respondes tú. En ese caso, indica cuándo ha vuelto y se ordena como una tarea nueva. El chat continúa donde se quedó, aunque hayan pasado varias semanas.

Una factura que tengas que pagar personalmente, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. No se crean tareas para facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada. Cuando un correo posterior indique que se ha pagado, por ejemplo, porque quien lo envía confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo era importante hasta una hora concreta, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Aparece en **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con quienes participan, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque ya se lo habían pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se haya creado el borrador, **Enviar** lo deja pendiente: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje más reciente cambia el plan, como si una fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza las tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» y el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica a quién se refiere, la organización si corresponde, el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si aparece en Graph y, si no, sus iniciales. Si un logotipo no se lee bien en pequeño, por ejemplo, porque es blanco sobre un fondo transparente o tiene un logotipo horizontal con el nombre, también muestra la inicial.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece cuando el último mensaje es antiguo o no ha tenido respuesta e indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en lugar de hacer suposiciones.

Si aparece el nombre de un canal que no está conectado, pulsa **Conectar** a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Una tarea completada conserva el título y muestra debajo cómo terminó, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Púlsala para abrir esa conversación en la misma ventana que la Bandeja de entrada: un chat que puedes responder directamente, con el cuadro de texto, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador tiene en cuenta una aportación de otra persona en otro lugar, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que dio lugar a la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y se abren en la conversación, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba muestra los mensajes más antiguos. Los demás mensajes de un hilo de correo aparecen plegados encima y debajo. **Volver a la tarea**, en el menú **⋮** junto a una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Pulsa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto `<mailto:…>` sin formato.

Puedes leer y recorrer un correo mientras sus imágenes siguen cargándose.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo ver títulos de conversaciones largos, nombres de remitentes y tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Llevan la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas en Cc, Bcc o una dirección de respuesta distinta. Si no hay nada que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la opción de la propia app del mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. Pulsa el título para abrir el chat. Las tareas completadas ocupan menos espacio. El mensaje de origen está en **Detalles**.

Una tarea que indica «Esperando a» enlaza tu último mensaje a la otra persona, el que está pendiente de respuesta: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) añade una tarea para lo que necesites. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que le corresponde según a quién y a qué se refiere. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se conservan para la próxima vez. Los archivos no se conservan. Pulsa **Descartar** en el mensaje para eliminarlos.

- **Vence**: escribe un día o una hora, como «mañana», «el vie que viene», «3 nov», «14:00» o «dentro de 2 horas», también en tu propio idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan con la tarea y The Machine los lee cuando trabaja en ella. También puedes crear una tarea solo con archivos: la completa a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
