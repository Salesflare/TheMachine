---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiera tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6be41160097731b5
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo requiere tu atención. Una tarea por asunto, aunque incluya varios mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba aparece un último paso que confirmaste, como un formulario o una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, durante un día como máximo. También recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero requiere que tomes una decisión o respondas; si el trabajo no puede avanzar o no se puede usar sin algo que solo tú tienes, como un precio, un dato o una elección, una línea bajo el título lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de la información previa a una reunión o del resumen diario, indica que solo tienes que leerlo y no hacer nada (**Hecho** la quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que terminaron, como «Hecha hace 5 minutos». Las tareas que parecen estar terminadas ya llevan la marca **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica adónde fue la tarea, como «Enviado. Se movió a Hecho» o «Enviado. Se movió a Más tarde hasta el lun.». Una respuesta que solo promete hacer el trabajo, como «Te lo enviaré el martes», deja la tarea abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por destinatario, también en Más tarde y Hecho.

En **Para ti**, primero aparecen las tareas vencidas o que vencen mañana o antes, después las preguntas de tu Fleet, luego las tareas de seguimiento de un tablero y, por último, el resto. Dentro de cada grupo, aparecen de la más reciente a la más antigua. Una tarea mantiene su lugar mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Justo después de las tareas que vencen pronto aparecen las más importantes. Las que van perdiendo relevancia quedan al final. Tu Machine lo calcula según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, lo mucho que conoces a las personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada ni supone un coste adicional de IA.

Con los [objetivos](dashboard.md) activados, una tarea que ayude a avanzar uno de ellos aparece antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra sola al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se terminó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y la notificación se cancela.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra sola. Si una respuesta dice que se adjunta un archivo, pero no hay ninguno, no se cierra.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La identifica con su dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona que tiene la dirección que ya conoces, nunca con quien lo ha escrito.

Una tarea que siga pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que llegue un mensaje nuevo. Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana antes de la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Si una tarea depende de un resultado que debe entregar otra persona, como un contrato firmado, en **Detalles** aparece **Hecho cuando**. Enviar tu parte no la cierra: queda en **Esperando a otros** hasta que un mensaje indique que ha llegado el resultado. Entonces se cierra sola, con el resultado y **Deshacer**. Si no llega nada cuando toque insistir, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar lo que se considera terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si hay alguna diferencia, no han dado su visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta que les enviaste, la tarea pendiente se cierra y enlaza a la otra, con **Deshacer**. Así, una respuesta corresponde a una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de insistir. Si el resultado aparece en la página y no aparecía cuando la tarea empezó a estar pendiente, lo comprueba de la misma manera antes de cerrar la tarea. Solo lee la página como cualquier visitante y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. Si no, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Con solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso permanecen en Para ti. También lo hacen las tareas importantes, las que empeoran si esperas, las que prometiste y las que ayudan a un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como innecesarias, tras una confirmación, todas las tareas de Más antiguos, igual que **No hace falta** las marca de una en una. Puedes **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado en una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y ofrece **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje por el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te avisa. Si una comprobación falla o se retrasa, la línea lo indica y muestra **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Mientras esté seleccionado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como que un componente se reinicia continuamente, no es de Trabajo ni de Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre de tu último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el filtro seleccionado.

Una tarea de un proyecto muestra el nombre del proyecto bajo el título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia desde dónde puede leer y enviar mensajes. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita pasar a tu otra área para continuar y todos los mensajes relacionados proceden de allí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área a la que pertenece. Hasta entonces no indica Trabajo ni Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente que te escribe por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece y con quién se comparte, nunca dónde responde: la respuesta siempre se envía a la conversación correspondiente, también después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las presenta de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente. Puedes deshacerlo. En un ordenador, Enter envía lo que aparece en pantalla, `C` permite pedir cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. A continuación, la tarea muestra **Reescribiendo…** con tus palabras. Puedes pulsar Enter para pasar a la siguiente mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del repaso con la marca **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** te permite dar tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando. Se comprueban todos juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas durante la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba todo en el momento.

**Revisar ahora** lee todas las fuentes en el momento. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se ejecuta una comprobación o si ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre tus tareas que indica lo que ha encontrado en todas las fuentes consultadas, como «Se han comprobado 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera un momento más adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo está en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo ha dado un motivo impreciso, no se muestra ninguno. Toca un elemento para leerlo junto con los mensajes relacionados.

Se muestran los 10 primeros. Toca debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran. Los mensajes sobre facturación, tu periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, junto a **Posponer**. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

Si una tarea está vinculada a una conversación de [Bandeja de entrada](inbox.md), al posponerla también se pospone la conversación. Al marcar como terminada la última tarea pendiente, se marca como terminada la conversación. Si reabres la tarea o dejas de posponerla, la conversación vuelve a aparecer.

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador esté listo, qué modificar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo elimina.

**Marcar como hecho** indica que ya está resuelta. En un ordenador, aparece junto a los demás botones cuando caben en una sola línea. En un móvil, está a la vista en las tareas listas que no tienen borrador o que te hacen una pregunta. En las demás, aparece en la parte superior de **…**. La tarea sale de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has resuelto en otro sitio, como respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hayas hecho en otro sitio con la tarea: tus correos o mensajes de chat a esas personas, o una reunión con ellas a la que hayas asistido, desde las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se resuelva de otra manera, díselo en su **Chat**. La respuesta solo indica lo que ha cambiado, como que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, puedes indicar el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». Se conserva el título que elijas.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y aparece como nueva. El chat continúa donde lo dejaste, incluso después de varias semanas.

Una factura que tengas que pagar tú, de cualquier país, crea una tarea con el importe, la fecha de vencimiento y los datos de pago que figuran en la factura. Las facturas que se pagan automáticamente, como un recibo domiciliado o un pago con una tarjeta guardada, no crean tareas. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra sola. Puedes **Deshacer** durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola cuando llega esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». Puedes **Deshacer** durante un día.

Antes de marcar como lista una tarea con un mensaje o un traspaso para otra persona, tu Machine comprueba los chats recientes que tienes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra sola. Puedes **Deshacer** durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo deja en espera: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje nuevo cambia los planes, por ejemplo, porque la fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza sus tareas. Si la tarea sigue siendo necesaria, se adapta a los nuevos planes. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En su chat aparece «Actualizada:» junto con el motivo. Puedes **Deshacer** durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, un mensaje de bienvenida aparece en la parte superior de Tareas e indica quién lleva más tiempo esperando tu respuesta. Tu Machine prepara primero esa respuesta para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde, el proyecto, Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Si Graph tiene una foto o un logotipo de una persona o una organización, lo muestra; si no, aparecen sus iniciales. Si un logotipo no se distingue a ese tamaño, por ejemplo, si es blanco sobre un fondo transparente o una marca denominativa alargada, también aparecen las iniciales.

A veces, una línea discreta indica qué información se desconoce, como «Último contacto hace 12 días por correo. No ha habido nada más». Aparece si hace mucho que no hablas con esa persona o si sigue pendiente una respuesta. También indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en vez de adivinar.

Si se menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas terminadas conservan su título y muestran debajo cómo acabaron, como «Hecha: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat que puedes responder desde el propio chat, con el cuadro para escribir, o un correo en su hilo con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona ha aportado en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Tócala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats de Slack, WhatsApp, Telegram, Intercom y otros servicios se muestran como una sola conversación, en orden cronológico: primero los mensajes anteriores al que trata la tarea y después las respuestas. En WhatsApp, Telegram y Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado arriba y abajo. **Volver a la tarea**, en el menú **⋮** y con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación por correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber más sobre los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

En **Detalles** de un correo solo aparecen los datos que no figuran en el encabezado, como las direcciones completas en Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta sección.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o la app del mensaje está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área, que puedes tocar para cambiar, además de tu última nota y el resultado de un agente de programación. Al tocar el título se abre el chat. Las tareas terminadas ocupan poco espacio; el mensaje del que proceden aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea**, bajo **Buscar** en un ordenador, **+** en un móvil o `N`, permite añadir una tarea sobre cualquier asunto. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se conservarán para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe una fecha o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o por remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se conservan con la tarea y The Machine los lee cuando trabaja en ella. Basta con añadir archivos: crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
