---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiera tu atención, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4eb23ffe514ff9be
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

## Dónde están las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba, el último paso que confirmaste, como enviar un formulario o resolver un problema, se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, debajo del título se indica qué hace falta), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de la información previa a una reunión o del resumen diario, una línea que indica que solo tienes que leerlo y que no hay nada que hacer (**Hecho** lo quita).
- **Más antiguos**: tareas plegadas que no tienen novedades desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, primero las más recientes, con el momento en que se terminaron, como «Hecha hace 5 minutos». Las tareas que parecen terminadas se marcan como **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica dónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Si una respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a ella. La búsqueda encuentra tareas por el título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. Una tarea mantiene su lugar mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y luego el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 fusionada», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista, y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si aparece en un mensaje, se cierra sola al cabo de un día y puedes usar **Deshacer**. Si no, espera a que la **Marques como hecha**.

Una tarea que ya has resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra sola. Si respondes que has adjuntado un archivo y no es así, la tarea no se cierra.

Si el mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «No es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica el paso en **Esperando a:**. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la haga volver. Lo mismo ocurre después de que hayas hecho una pregunta: vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya ha pasado. También indica de quién sigue esperando una respuesta.

Si la tarea depende de un resultado que entregará otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje muestre el resultado; entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque hacer el seguimiento, vuelve con la opción **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrarse, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo se cierra si coincide, y te indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y te explica el motivo.

Si la respuesta ya aparece en otra tarea, por ejemplo, como respuesta a alguien, se cierra la tarea que estaba esperando y te lleva a la otra. También muestra **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo que incluirá tu nombre, tu Machine lee esa página cuando llega el momento de hacer el seguimiento. Si aparece el resultado y no aparecía cuando la tarea empezó a esperar, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, la vuelve a leer a la mañana siguiente. De lo contrario, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no hay mensajes nuevos ni has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca todas las tareas de Más antiguos como innecesarias después de una confirmación, igual que **No hace falta** lo hace de una en una. Puedes usar **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie haya tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, pasa plegada a Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede recibir una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en una línea y muestra **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. En el móvil y el ordenador aparece la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a la vista completa. Una alerta sobre tu Machine, como que una parte se reinicia continuamente, no es de Trabajo ni de Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre del último resumen de la mañana o de la tarde y lo que incluía, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leer el resumen y usar **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la opción que hayas filtrado.

Una tarea de un proyecto muestra el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También se mueve lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su lugar.

Si una tarea necesita tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve sola y sigue adelante. De lo contrario, aparece **Mover a Trabajo** y no se mueve hasta que lo toques. Si añades una tarea sin elegir Trabajo o Personal, se moverá sola cuando encuentre el lugar que le corresponde. Hasta entonces, no pertenece a Trabajo ni a Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los mensajes de otras empresas tuyas van a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección del trabajo, se considera Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, se considera Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: la respuesta siempre va al lugar de la conversación, también después de moverla, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas de una en una, en el orden de la lista. Muestra cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente. Puedes deshacerlo. En un ordenador, Intro envía lo que aparece en pantalla, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el proceso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

Al final, indica cuántas tareas se han enviado o cerrado y cuántas se siguen preparando.

Las tareas que te hacen una pregunta quedan fuera de este repaso: necesitan tu respuesta, no que toques un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes cuando haya 40 pendientes o cuando el más antiguo de una persona lleve 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, Comprobaciones indica: «Pausa nocturna. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en un chat o tocas una tarea durante la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba las fuentes de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, la opción aparece arriba en el ordenador. Solo se muestra una línea breve mientras se ejecuta una comprobación o si ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva espera al momento adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea pospuesta hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su servicio: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo estabas en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo dio un motivo impreciso, no se muestra ningún motivo junto al hilo. Toca uno para leerlo y ver lo que se dijo alrededor.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus respuestas para tener contexto y detectar promesas, pero no cuentan como correo nuevo. Los correos que te envía tu Machine, como el resumen de la mañana o un aviso de una solución, nunca se leen ni se muestran en la lista. Los correos sobre la facturación, la prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** te permite indicar qué cambiar: cómo hacerlo o, cuando haya un borrador, qué modificar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece con los demás botones cuando caben en una línea. En el móvil, se ve en las tareas listas que no tienen borrador o que te hacen una pregunta; en los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista enseguida y el mensaje muestra **Deshacer**. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula la tarea con lo que has hecho en otro sitio: tus correos o mensajes de chat a las personas correspondientes, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** la elimina.

Para que se haga de otra manera, indícalo en su **Chat**. La respuesta menciona solo lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título que escribas se mantiene.

**Reabrir** devuelve una tarea cerrada. También vuelve sola cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. En ese caso, indica cuándo volvió y se ordena como una tarea nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indique. Las facturas que se pagan automáticamente, como las de domiciliación bancaria o las que usan una tarjeta guardada, no se convierten en tareas. Si un correo posterior indica que ya está pagada, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola al pasar esa hora. Pasa a **Hecho / descartado** con el texto «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba los chats recientes con las personas involucradas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior muestra que ya está resuelto, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, como una fiesta que se traslada a otro local o una reserva cancelada, The Machine actualiza sus tareas automáticamente. Una tarea que siga siendo necesaria se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con el texto «No hace falta»; el chat indica «Actualizado:» y el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica a quién se refiere, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; de lo contrario, muestran sus iniciales. Si un logotipo no se ve bien en pequeño, por ejemplo, si es blanco sobre un fondo transparente o si es una palabra muy ancha, también se muestran las iniciales.

A veces aparece una línea discreta para indicar lo que no se sabe, como «Último contacto hace 12 días por correo; no hay nada desde entonces». Se muestra si el último intercambio con esa persona es antiguo o no ha recibido respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de adivinar.

Si se menciona un canal que no está conectado, **Conectar**, junto a su nombre, abre esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva su título y muestra debajo cómo terminó, como «Hecha: Sam la firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat al que puedes responder desde la propia conversación, con el cuadro para escribir, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona ha aportado en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, como «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye al borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) se muestra como una conversación, empezando por los mensajes más antiguos: primero los mensajes anteriores al que dio lugar a la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y se abren directamente en un chat o un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. El resto del hilo de correo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮**, cierra la conversación y muestra la tarea.

En un correo de texto sin formato, los mensajes antiguos citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes abrir un mensaje del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Lleva la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la opción de la app del mensaje, está en el menú **⋮**.

**Detalles** muestra su nombre, proyecto y área (toca uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea terminada ocupa menos espacio; el mensaje del que procede aparece en **Detalles**.

Una tarea con el estado «Esperando a» enlaza tu último mensaje a esa persona, el que está pendiente de respuesta: «Correo a Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para cualquier asunto. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se coloca donde corresponde según a quién y a qué se refiere. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, se conservarán el texto y las opciones para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el vie que viene», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara de al lado permite hacer una foto. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee mientras trabaja en ella. No hace falta añadir nada más: crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen en pequeño; tócalas para verlas a tamaño completo.
