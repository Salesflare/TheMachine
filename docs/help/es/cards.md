---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiere tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 22988daf81ab94ec
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, aunque incluya varios mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste y que se completó mientras no estabas, como un formulario o una incidencia. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también recibirás un aviso en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (antes hace falta que tomes una decisión o respondas; si el trabajo no puede continuar o utilizarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una reunión informativa o el resumen diario, una línea que indica que solo tienes que leerlo, sin nada que hacer (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya se marcan como **Parece hecha**.

Después de enviar algo, una nota breve indica dónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun». Si una respuesta solo promete hacer el trabajo, como «Te lo envío antes del martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a ella. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

En **Para ti** aparecen primero las tareas vencidas o que vencen mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. La tarea conserva su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su estado. En los demás grupos abiertos aparecen primero las vencidas o las que vencen mañana o antes; el resto va de más reciente a más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR n.º 3451 fusionada», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si el estado aparece en un mensaje, la tarea se cierra sola al cabo de un día y tienes la opción **Deshacer**. En los demás casos, espera a que pulses **Marcar como hecha**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo respondiendo en Gmail o Slack, también se cierra sola. En cambio, una respuesta que diga que se adjunta un archivo cuando no hay ninguno no la cierra.

Si un mensaje viene de una dirección que solo parece la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine verifica el mensaje con la persona de la dirección que ya tienes, nunca con quien lo escribió.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica cuál es ese paso con **Esperando a:**. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que respondas con una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si la fecha límite ya pasó. También indica quién sigue teniendo que responder.

Si una tarea depende de un resultado que entregará otra persona, como un contrato firmado, **Detalles** lo muestra como **Hecho cuando**. Enviar tu parte no la cierra: queda en **Esperando a otros** hasta que un mensaje indique que el resultado está listo. Entonces se cierra sola y muestra el resultado y la opción **Deshacer**. Si no llega nada cuando toca hacer el seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden, e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta de otra persona ya aparece en otra tarea, por ejemplo en una respuesta que le enviaste, la tarea pendiente se cierra y enlaza a la otra, con **Deshacer**. Así, una respuesta corresponde a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta la página cuando llega el momento de hacer el seguimiento. Si aparece y no estaba cuando la tarea quedó pendiente, lo comprueba del mismo modo antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. En los demás casos, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en ella, como enviar un mensaje en el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** permite hacerlo de una en una, con la opción **Deshacer**. Si una tarea recibe alguna novedad, vuelve a Para ti.

Una tarea que nadie ha tocado en una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con la opción **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes en otra semana, pasa a Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Al abrirla, escribir en el chat, editarla, posponerla o recibir un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, como máximo tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece una línea que lo explica, con **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** en la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si tienes activado Trabajo o Personal, **Mostrar todo** vuelve a la vista general. Las alertas sobre tu Machine, como una pieza que se reinicia continuamente, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra vista: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que ha contabilizado, por ejemplo **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Púlsala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, estará disponible en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha terminado hoy y lo que sigue abierto, tanto de Trabajo como de Personal, o solo de la vista que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia el contenido que puede leer y desde el que puede enviar. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve a esa área y continúa por su cuenta. En caso contrario, aparece **Mover a Trabajo** y no se mueve nada hasta que la pulses. Si creas una tarea sin elegir Trabajo o Personal, se mueve por su cuenta cuando encuentra dónde corresponde. Hasta entonces no aparece como Trabajo ni como Personal y permanece privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un familiar que escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca desde dónde responde: la respuesta siempre se envía en la conversación de origen, incluso después de moverla, salvo que elijas otra opción.

Una tarea Personal de este tipo seguirá respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparecerá en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas una por una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

**Hecho** la marca como terminada y pasa a la siguiente, con la opción Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto con tus palabras. Puedes pulsar Intro para pasar a la siguiente mientras se reescribe. Cuando el nuevo borrador esté listo, volverá a aparecer al final del repaso, marcado como **Nuevo borrador**.

Las tareas que te hacen una pregunta también forman parte del repaso: **Responder** permite dar tu respuesta. Las tareas que todavía se están preparando se incorporan cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que aún se están preparando.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, día y noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando haya 40 pendientes o cuando el mensaje más antiguo de una persona lleve 15 minutos esperando. Los boletines, las notificaciones y los recibos se incorporan en la siguiente comprobación, como máximo en una hora.

Por la noche, las comprobaciones se pausan entre las 00:00 y las 06:30: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** comprueba todo de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, junto con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Allí solo aparece una línea breve mientras se realiza una comprobación, o si ha fallado o va con retraso. También puedes preguntarle por el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, una línea encima de tus tareas indica lo que ha encontrado en cada fuente consultada, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, la línea indica hasta cuándo: «1 tarea pendiente hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su servicio: quién escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear ninguna, como «Solo estaba en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo impreciso, el hilo no muestra ningún motivo. Pulsa uno para leerlo, junto con los mensajes que lo rodean.

Se muestran los 10 primeros; pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los propios correos de The Machine, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran. El correo sobre la facturación, la prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador esté listo, qué quieres modificar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

**Marcar como hecha** indica que ya está resuelta. En un ordenador, aparece con los demás botones cuando caben en una línea. En un móvil, está a la vista en las tareas listas sin borrador o que te hacen una pregunta; en los demás casos, aparece arriba en **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de pulsar **Marcar como hecha**, tu Machine vincula lo que hayas hecho fuera con la tarea: un correo o mensaje de chat tuyo dirigido a las personas correspondientes, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra forma, díselo en su **Chat**. La respuesta indica solo lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no se ha podido cambiar algo, como la fecha de vencimiento, también te lo indica.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide una revisión](ask-to-review.md).
- **Repetir…**: la tarea [vuelve con cierta periodicidad](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo; también puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título que elijas se conserva.

**Reabrir** devuelve a la lista una tarea cerrada. También puede volver por sí sola si ocurre algo nuevo, como recibir un mensaje nuevo de esa persona, pero no si respondes tú. Entonces indica cuándo volvió y aparece como nueva. El chat continúa donde se quedó, aunque hayan pasado varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluye. Las facturas con pago automático, como una domiciliación o una tarjeta guardada, no se convierten en tareas. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo importa hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola al llegar esa hora. Pasa a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso aparezcan como listos para otra persona, tu Machine comprueba los chats recientes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo pidieron y dijo que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** de nuevo para enviar el borrador tal como está.

Si un mensaje nuevo cambia el plan, por ejemplo, porque una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no hay nada que hacer, pasa a **Hecho / descartado** con el estado «No hace falta». En su chat aparece «Actualizado:» con el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas, aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y te indica que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, un mensaje de bienvenida en la parte superior de Tareas te indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque esa persona trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en el Graph.

Si el Graph tiene una foto o un logotipo de una persona o una organización, se muestra; de lo contrario, aparecen sus iniciales. Si un logotipo no se distingue en pequeño, por ejemplo, porque es blanco sobre un fondo transparente o porque es una palabra muy ancha, también se muestran las iniciales.

A veces aparece una línea discreta con información que falta, como «Último contacto hace 12 días por correo; nada desde entonces». Se muestra si el último contacto con esa persona es antiguo o no ha recibido respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa **Conectar** al lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas terminadas conservan el título y muestran debajo cómo acabaron, por ejemplo: «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea discreta indica el mensaje de origen y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat se abre como conversación, con el cuadro para responder; un correo se abre como hilo, con **Responder** debajo. El borrador muestra el logotipo del servicio al que se enviará para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de alguien en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de más antiguo a más reciente: primero los mensajes anteriores al que dio origen a la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea se marcan como «Esta tarea» y se abren a la vista, tanto en chats como en hilos de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade los mensajes más antiguos. En los correos, el resto del hilo aparece plegado encima y debajo del mensaje. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra el mensaje y vuelve a mostrar la tarea.

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Los mensajes se abren del mismo modo desde la búsqueda, el Graph, las respuestas de Ask o la última comprobación, y aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail que lo recibió. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas en Cc, Bcc o una dirección distinta para las respuestas. Si no hay nada más que añadir, no aparece ningún detalle.

En un hilo de Slack también se muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas se muestran de forma resumida; el mensaje de origen está en **Detalles**.

Las tareas que esperan a alguien enlazan al último mensaje que le enviaste, el que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) permite crear una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área correspondiente según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se conservarán para la próxima vez; los archivos, no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «en 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve con cierta periodicidad. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas u organizaciones relacionadas.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde viene, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan en la tarea y The Machine los lee mientras trabaja en ella. No hace falta nada más: puede crear la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
