---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c0eb7f4797d44259
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque abarque varios mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como un formulario o una incidencia que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo durante un día. También te avisamos en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero hace falta que decidas o respondas; si no se puede seguir con el trabajo o usarlo sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de un informe para una reunión o del resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen novedades desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas ya llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como el motivo por el que eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos normales no llevan nota. Usa fuentes de la misma área que la tarea y excluye las que se mantienen privadas.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, por ejemplo, «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Vuelve más tarde hasta el lunes». Si la respuesta solo promete que se hará el trabajo, como «Lo enviaré el martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por destinatario, también en Vuelve más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, lo más reciente aparece primero. La tarea mantiene su sitio mientras tu Machine la prepara y cuando termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que van perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, la cercanía que tienes con las personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no hay ningún coste adicional de IA.

Si tienes activados los [objetivos](dashboard.md), las tareas que ayudan a avanzar en uno de ellos aparecen antes que las demás tareas que no vencen pronto. Debajo verás **Ayuda a:** y el objetivo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo ha terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje confirma que está terminado, se cierra automáticamente al cabo de un día y aparece **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo ya se había completado antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierran.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a la persona con su propia dirección, nunca con el nombre que ha usado. Tu Machine consulta el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, de una revisión o una respuesta, indica **Esperando a:** y el paso que falta. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas respondido con una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica de quién sigue pendiente.

Si una tarea consiste en esperar un resultado que otra persona debe entregar, como un contrato firmado, **Detalles** muestra el resultado en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que el resultado ha llegado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toque hacer el seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, indícalo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que has enviado. Solo la cierra si coincide y te indica qué ha comprobado. Si hay alguna diferencia, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y te explica el motivo.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les has enviado, se cierra la tarea que estaba pendiente y señala la otra con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerás, tu Machine consulta la página cuando toca hacer el seguimiento. Si aparece y no lo hacía cuando la tarea empezó a estar pendiente, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y la fecha límite aún no ha pasado, la consulta una vez más a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Echarle un vistazo no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío pendiente se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si esperas, las que has prometido y las que ayudan a un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como innecesarias, tras una sola confirmación, todas las tareas de Más antiguos, igual que **No hace falta** lo hace con cada tarea por separado. Aparece **Deshacer**. Si una tarea recibe alguna novedad, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto. Como máximo, se crean tres por semana. Consulta [Proyectos](projects.md).

Cuando no hay nada que necesite tu atención, tu Machine se queda en reposo y la lista queda vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, lo indica en una línea con **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Las alertas sobre tu Machine, como que un componente se reinicia continuamente, no son de Trabajo ni de Personal, así que solo aparecen en Todo.

La línea de la parte superior de la lista también te lleva directamente a la otra opción: si está activado **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica el último resumen de la mañana o de la tarde y qué incluía, por ejemplo, **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Pulsa la fila para volver a leer ese resumen. Con **Copiar** puedes pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para la opción que hayas elegido.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Si has añadido una tarea sin elegir Trabajo o Personal, se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces, no pertenece ni a Trabajo ni a Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otra empresa tuya se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un mensaje de un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la has puesto. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, pero nunca dónde se responde. La respuesta siempre se envía a la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo. Nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas de una en una, en el orden de la lista. Cada borrador aparece completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente. Aparece Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el proceso. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, aparece **Reescribiendo…** junto con tus palabras. Puedes pulsar Intro para continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del proceso con la marca **Nuevo borrador**.

Si debajo del cuadro aparece una sugerencia de edición, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también forman parte del proceso: **Responder** te permite dar tu respuesta. Las tareas que aún se están preparando se incorporan cuando estén listas. Al terminar, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo recibido cuando hay 40 mensajes pendientes o cuando el más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, se pausan las comprobaciones. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, la sección de comprobaciones indica «Pausa nocturna. Se pone al día a las 06:30». Si por la noche haces clic, escribes, desplazas la pantalla en la app, escribes en un chat o pulsas una tarea, las comprobaciones se reanudan como de costumbre hasta que pase una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para ver la información, con **Detalles**, que abre la sección de comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado 10:03** en la parte superior. Verás qué ha leído la última comprobación y qué ha ocurrido, con **Revisar ahora**. En ese lugar también se indica cuándo se está ejecutando una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece encima de tus tareas una línea con lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «Se han comprobado 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién ha escrito, el asunto o las primeras palabras y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estás en copia, está respondiendo un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo encuentra un motivo impreciso, el hilo no muestra ningún motivo. Pulsa uno para leerlo, junto con el contexto de la conversación.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus propias respuestas para tener contexto y detectar promesas, pero no las cuenta como correo nuevo. Tu Machine nunca lee ni muestra los correos que te envía, como el resumen de la mañana o un aviso de reparación. Los correos sobre facturación, tu prueba o una invitación se leen como de costumbre.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica dónde se envía un mensaje de chat. Si es un grupo, se indica primero el nombre y el tamaño, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack en un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Si una tarea está vinculada a una conversación de la [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Al marcar como terminada la última tarea abierta, la conversación también se marca como terminada. Si vuelves a abrir la tarea o dejas de posponerla, la conversación vuelve a aparecer.

**Pedir cambios** te permite especificar qué quieres cambiar: cómo hacerlo o, cuando el borrador está listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Un borrador preparado puede incluir **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para ver cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece con los demás botones cuando caben en una línea. En un móvil, se muestra en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has hecho en otro sitio, como al responder en Gmail o Slack o al asistir a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: los correos o mensajes de chat que hayas enviado a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas del área Trabajo o Personal correspondiente. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para cambiar la forma de completar una tarea, indícalo en su **Chat**. La respuesta menciona solo lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se conserva.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no si respondes tú. En ese caso, se indica cuándo ha vuelto y aparece como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Las facturas que todavía tengas que pagar tú, de cualquier país, se convierten en tareas con el importe, la fecha de vencimiento y los datos de pago que aparecen en ellas. No ocurre lo mismo con las facturas que se pagan automáticamente, como las de domiciliación bancaria o las cargadas a una tarjeta guardada. Si un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora concreta, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Se mueve a **Hecho / descartado** con la indicación «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine revisa tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque alguien lo ha pedido y ha recibido una respuesta afirmativa, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo retiene y aparece «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, como cuando una fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza las tareas automáticamente. Si una tarea sigue siendo relevante, se adapta al nuevo plan. Si ya no queda nada por hacer, se mueve a **Hecho / descartado** como «No hace falta». Su chat indica «Actualización:» y el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas, aparece un breve consejo con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te saluda y te indica quién lleva más tiempo esperando tu respuesta. El borrador de esa respuesta se prepara primero, para que esté listo cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, muestran sus iniciales. Si un logotipo no se entiende a ese tamaño, por ejemplo, porque es blanco sobre fondo transparente o porque es un logotipo horizontal con el nombre, también se muestran las iniciales.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece cuando la última comunicación es antigua o no ha recibido respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica lo que hay que hacer y solo cambia si eso cambia. Las tareas terminadas conservan el título y muestran debajo cómo se completaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat que puedes responder directamente en el chat, con el cuadro para escribir; un correo, en su hilo con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de más antiguo a más reciente: los mensajes anteriores al que corresponde la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea llevan la marca «Esta tarea» y aparecen abiertos en el chat y en el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. El resto del hilo de correo aparece plegado encima y debajo del mensaje. **Volver a la tarea**, que aparece con una flecha hacia atrás en el menú **⋮**, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores que se citan aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo aparecen los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas en Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. Al pulsar el título se abre el chat. Las tareas terminadas ocupan menos espacio; el mensaje del que proceden está en **Detalles**.

Una tarea que indica «Esperando a» enlaza el último mensaje que les has enviado con el mensaje que estás esperando, por ejemplo: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para lo que necesites. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que le corresponde según las personas y el tema. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadirla, el texto y las opciones se conservarán para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día u hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas». También puedes usar tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje correspondiente, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, puedes hacer una foto con la cámara que aparece al lado. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. También puedes crear una tarea solo con archivos: extrae la información del PDF o del archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
