---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ea848f450ed53e2d
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque ocupe muchos mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba aparece el último paso que confirmaste, como enviar un formulario o resolver una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te llega al móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, una línea bajo el título lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si se trata de un resumen de una reunión o del resumen diario, indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora en que terminaron, como «Hecha hace 5 minutos». Las tareas que parecen terminadas se marcan como **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica dónde ha ido la tarea, como «Enviado. Movida a Hecho» o «Enviado. Movida a Más tarde hasta el lun.». Si una respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. Puedes buscarla por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparece lo más reciente. Una tarea mantiene su sitio mientras tu Machine la prepara y cuando se termina: solo cambia su estado. Los demás grupos abiertos muestran primero lo vencido o lo que vence mañana o antes, y después el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que está terminada, como «PR #3451 integrada», pero todavía no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Nunca aparece como atrasada. Si un mensaje indica que ya está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecha**.

Una tarea que ya has resuelto por tu cuenta, por ejemplo respondiendo en Gmail o Slack, también se cierra automáticamente. Si una respuesta dice que hay un archivo adjunto cuando no lo hay, la tarea no se cierra.

Si el remitente usa una dirección que se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que todavía depende de otra persona, como una revisión o una respuesta, indica **Esperando a** quién o qué. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que llega un mensaje nuevo. Lo mismo ocurre después de que hagas una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, el mismo día si la fecha límite es más tarde, o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Si la tarea depende de un resultado que entregará otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toca hacer el seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, y te indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y te explica por qué.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerás, tu Machine consulta esa página cuando llega el momento de hacer el seguimiento. Si aparece en la página y no aparecía cuando la tarea pasó a estar pendiente, se comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. En los demás casos, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea lleva una semana sin novedades, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Consultarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos con una sola confirmación, igual que **No hace falta** las marca una a una, con **Deshacer**. Si una tarea recibe novedades, vuelve a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto, como máximo tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y muestra la lista vacía. Mientras comprueba, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece una línea que lo explica, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrarlo todo. Una alerta sobre tu Machine, como que un componente no deja de reiniciarse, no es de Trabajo ni Personal y solo aparece en Todo.

La línea de arriba de la lista también te lleva directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de arriba de la lista muestra el nombre de tu último resumen de la mañana o de la tarde y lo que incluía, como **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Púlsala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, se muestra **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el filtro seleccionado.

Una tarea de un proyecto muestra el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, te permite cambiarlo o quitarlo. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia con ella lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su sitio.

Si una tarea necesita tu otra área para continuar y todos los mensajes de los que depende están allí, se mueve automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que añadas sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área a la que pertenece. Hasta entonces, no aparece en Trabajo ni Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra de tus empresas va a las tareas de esa empresa, y una tarea sobre tu vida personal, como un familiar que te escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero no dónde responde: la respuesta siempre va a la conversación de origen, también después de moverla, salvo que elijas otra forma.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, te permite recorrerlas de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En un ordenador, Enter envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el repaso. El encabezado indica cuánto se tarda a tu ritmo, como «unos 2 min».

Al terminar, se cuentan los elementos enviados o cerrados y los que todavía se están preparando.

Las tareas que te hacen una pregunta no se incluyen: necesitan tu respuesta, no que pulses un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30, para que las tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «En pausa por la noche; se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones se ejecutan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación inmediata.

**Revisar ahora** lee todas las fuentes en ese mismo momento. Si no tienes nada pendiente, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas pendientes, la opción aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se está haciendo una comprobación, o si ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes consultadas, como «Comprobados 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea se refiere solo a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva espera al momento oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo está en copia, otra persona del equipo está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo dio un motivo impreciso, no se muestra ningún motivo para el hilo. Pulsa uno para leerlo y ver lo que se dijo alrededor.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. En Android, una notificación sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran en la lista. El correo sobre facturación, tu periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo** o **Revisar y enviar**, y la opción **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** te permite indicar qué cambiar: cómo hacerlo o, cuando haya un borrador listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecha** indica que ya está resuelta. En un ordenador, aparece con los demás botones cuando caben en una línea. En un móvil, se ve directamente en las tareas listas sin borrador o en las que te hacen una pregunta. En las demás, está arriba en **…**. La tarea desaparece de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje para quitarlo o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

Si quieres resolverla de otra manera, díselo en su **Chat**. La respuesta indica solo lo que ha cambiado, por ejemplo, si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a otra persona del equipo, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer periódicamente](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo, o pídeselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió a aparecer y se ordena como nueva. El chat sigue donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica la factura. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada, no se convierten en tareas. Si un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo importa hasta una hora concreta, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Se mueve a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de marcar como lista una tarea que incluya un mensaje o un traspaso para otra persona, tu Machine comprueba los chats recientes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está resuelta, por ejemplo, porque se lo pidieron y dijo que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de crear el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje, con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque la fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza las tareas por su cuenta. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no hay nada que hacer, se mueve a **Hecho / descartado** con el estado «No hace falta». En el chat aparece «Actualizada:» con el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, un mensaje de bienvenida en la parte superior de Tareas te indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero, para que esté lista cuando llegues.

Cada tarea empieza con el título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, muestran sus iniciales. Si un logotipo no se distingue bien a ese tamaño, por ejemplo, si es blanco sobre un fondo transparente o es un logotipo apaisado con texto, también se muestran las iniciales.

A veces aparece una línea discreta que indica qué datos se desconocen, como «Último contacto hace 12 días por correo; nada desde entonces». Se muestra si el último contacto es antiguo o no ha recibido respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, pulsa **Conectar** a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva el título y muestra debajo cómo terminó, como «Hecha: Sam la firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Púlsala para leer el hilo. El borrador muestra el logotipo del sitio al que se enviará, para que veas de un vistazo si es una respuesta de Slack o un correo.

Si el borrador se basa en una aportación de otra persona en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, como «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que originó la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app. El mensaje relacionado con la tarea se marca como «Esta tarea» y se abre directamente. **Mostrar mensajes anteriores** añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Se marcan como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail** abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no se muestra.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. El enlace de una tarea a su propio mensaje también lo abre aquí, con **Abrir en Slack** abajo.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza al último mensaje que enviaste a la persona, el que estás esperando que responda: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para cualquier asunto. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se coloca donde corresponde, según quién o de qué trata. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones que hayas elegido seguirán ahí la próxima vez. Los archivos no se guardan. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el vie. que viene», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje al que se refiere, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, puedes hacer una foto con la cámara que aparece al lado. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se guardan en la tarea y The Machine los lee cuando trabaja en ella. Los archivos por sí solos bastan: crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
