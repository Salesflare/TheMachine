---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: d2499e3d78ce8494
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo requiere tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que gestiona tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde aparecen las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba aparece un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también se notifica en tu móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar ni usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de la información para una reunión o el resumen diario, una línea que indica que solo tienes que leerla, sin hacer nada (**Hecho** la quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que tomó tu Machine, por ejemplo, por qué eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no llevan nota. Usa fuentes del área de la propia tarea y no incluye las fuentes privadas.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si tu respuesta requiere una comprobación, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer el trabajo, como «Lo enviaré el martes», deja la tarea abierta. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes buscarla por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. Una tarea conserva su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparece lo vencido o lo que vence mañana o antes, y después el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo decide según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, la cercanía con las personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no supone ningún coste adicional de IA.

Si activas los [objetivos](dashboard.md), una tarea que haga avanzar uno de ellos aparecerá antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras la tarea siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra automáticamente al cabo de un día, con **Deshacer**. En caso contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se terminó antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que dice que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso que falta. Se queda en **Esperando a otros** hasta que un mensaje nuevo o la hora del siguiente seguimiento la devuelva a la lista. Si solo quieres esperar su respuesta, pide que no haya recordatorio en el chat de la tarea.

Una tarea que espera a una fecha aparece en **Vuelve más tarde** y muestra cuándo volverá. Si tu Machine prometió comprobar algo, lo hace entonces y te trae lo que encuentre. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando una respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio mensaje de recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si la respuesta te correspondía a ti, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo promete hacer el trabajo deja la tarea abierta.

Si la tarea espera un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que se ha conseguido el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque insistir, vuelve con **Escribe un mensaje para recordar**. Para cambiar lo que cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o aún está pendiente tu parte de un intercambio, la tarea vuelve y explica por qué.

Si la respuesta de la otra persona ya aparece en otra tarea, como una respuesta que le enviaste, la tarea pendiente se cierra y enlaza a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo donde aparecerás, tu Machine lee esa página cuando llega el momento de insistir. Si aparece allí y no aparecía cuando la tarea empezó a esperar, se comprueba del mismo modo antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y no envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, tu Machine la vuelve a leer a la mañana siguiente. En caso contrario, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo y tampoco has hecho nada en ella, como enviar un mensaje en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío pendiente se quedan en Para ti. También las tareas importantes, las que empeoran si se espera, aquellas para las que hiciste una promesa y las que ayudan a alcanzar un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una confirmación, igual que **No hace falta** lo hace con cada una por separado, con **Deshacer**. Si hay alguna novedad, vuelve a Para ti.

Si nadie ha tocado una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Abrirla, escribir un mensaje en el chat, editarla, posponerla o recibir un mensaje nuevo hace que vuelva a la lista.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba, se activa y te lo indica. Si falla una comprobación o se retrasa, lo indica en la línea, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. En el móvil y en el ordenador se muestra la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a la lista completa. Un aviso sobre tu Machine, como que un componente se reinicia constantemente, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el resumen más reciente de la mañana o la tarde y lo que incluye, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Pulsa para volver a leerlo, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Cuando se juntan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se pliegan en una fila con sus nombres, primero lo que más necesita tu atención. Pulsa un nombre para abrirlo o **Todo** con el número de elementos para verlos todos, incluidos los que no caben en la fila. Si hay tres o menos, se muestran tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se pliegan.

Si no hay un resumen reciente, se muestra **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue abierto, tanto en Trabajo como en Personal, o solo en el área que hayas elegido.

Una tarea de un proyecto muestra el nombre del proyecto debajo del título. Pulsa el nombre para abrirlo. **Proyecto**, en **Detalles**, permite cambiar el proyecto o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia el contenido que puede leer y desde dónde puede enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita continuar en la otra área y todos los mensajes de origen están allí, se mueve y continúa por sí sola. Si no, muestra **Mover a Trabajo** y no se mueve hasta que pulses el botón. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve por sí sola cuando encuentra el área a la que pertenece. Hasta entonces no aparece en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra empresa tuya se asigna a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: la respuesta siempre se envía en la conversación original, incluso después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas una por una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una tarea que habías omitido, `Z` deshace la última acción y Esc detiene el repaso. Cada botón muestra su tecla. El botón indica cuánto tardará el repaso a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que escribas y Esc vuelve a la tarea. Entonces muestra **Reescribiendo…** junto con tus palabras. Intro te permite seguir mientras se reescribe. Cuando el nuevo borrador esté listo, vuelve al final del repaso con la marca **Nuevo borrador**.

Si aparece una edición sugerida debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** te permite contestar. Las tareas que aún se están preparando se incorporan cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que aún se están preparando.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo recibido cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, dentro de la hora.

Por la noche, entre las 00:00 y las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones vuelven a funcionar con normalidad hasta que lleves una hora sin usarla. **Revisar ahora** siempre comprueba todo inmediatamente.

**Revisar ahora** lee todas las fuentes inmediatamente. Si no tienes nada abierto, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones dentro de Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: muestra lo que leyó la última comprobación y el resultado, con **Revisar ahora**. En ese mismo sitio también se indica cuándo se ejecuta una comprobación, si ha fallado o si va con retraso. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre las tareas con lo que ha encontrado en cada fuente que ha leído, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Cuando una tarea nueva espera a un momento mejor, como el resumen de la mañana, se indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo en copia. Responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo ha encontrado un motivo poco concreto, el hilo no muestra ninguno. Pulsa un elemento para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros y puedes pulsar debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para tener contexto y detectar promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. Los correos sobre facturación, tu prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, primero lo indica con su nombre y tamaño, como «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, aparece el canal en **Dónde**. En un chat privado, aparece la persona.

Si una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), al marcar como hecha la última tarea pendiente, la conversación también se marca como hecha. Si reabres la tarea, la conversación vuelve a aparecer. Los chats se quedan en la Bandeja de entrada hasta que marcas como hecho el propio chat. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué quieres cambiar: cómo hacer algo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde estaba y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…** (**Trabajando en ello…** si se trata de un mensaje de su chat, que también puede ser una pregunta). **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y se indica brevemente el motivo.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En el ordenador, aparece con los demás botones si caben en una línea. En el móvil, está a la vista en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula lo que has hecho en otro sitio con la tarea: tu propio correo o mensaje de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas del área de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra forma, díselo en el **Chat** de la tarea. La respuesta solo indica lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no se ha podido cambiar algo, como la fecha límite, te lo indica.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide una revisión](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con cierta frecuencia](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Explica cómo sería un buen resultado y cuáles son tus límites. Tu Machine crea un plan, prepara tareas y hace un seguimiento hasta conseguirlo o hasta que lo detengas. Sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre** en **Detalles** para cambiarlo, o pídelo en el chat, por ejemplo, «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve por sí sola cuando ocurre algo nuevo, como recibir un mensaje nuevo de esa persona, pero no si respondes tú. Entonces indica cuándo volvió y aparece como nueva. El chat continúa donde se quedó, incluso después de varias semanas.

Una factura que todavía tienes que pagar tú, sea del país que sea, se convierte en una tarea con el importe, la fecha límite y los datos de pago que aparecen en la factura. Las facturas que se pagan automáticamente, como las domiciliadas o las que se cargan a una tarjeta guardada, no. Cuando un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo era relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas incluidas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo habían pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona escribe en la misma conversación después de crear el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje nuevo cambia el plan, por ejemplo, porque una fiesta se traslada a otro lugar o se cancela una reserva, The Machine actualiza las tareas por su cuenta. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no hay nada que hacer, pasa a **Hecho / descartado** como «No hace falta», el chat indica «Actualizado:» y el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica su estado, cuándo vence, con qué frecuencia se repite, de quién trata, la organización si tiene que ver con una (no solo porque alguien trabaje allí), el proyecto, Personal si estás viendo todas las tareas y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

En **Detalles** se indica si la has añadido tú, a qué área pertenece y cada cuánto se repite. Mientras The Machine siga trabajando en ella, por ejemplo, si indica «Preparando…» o «Escribiendo 3 seguimientos…», un pequeño punto junto al texto parpadea suavemente. Se queda quieto si tu dispositivo reduce las animaciones.

Los resúmenes o borradores largos muestran las primeras líneas y terminan en «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. En caso contrario, muestran sus iniciales. Si un logotipo no se ve bien en tamaño pequeño, por ejemplo, si es blanco sobre fondo transparente o tiene un nombre ancho, también se muestra la inicial.

A veces, una línea discreta indica qué datos faltan, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece si el último mensaje con esa persona es antiguo o no ha recibido respuesta, e indica qué canales no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, pulsa Conectar al lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas hechas conservan su título e indican debajo cómo terminaron, como «Hecho: Sam lo firmó el martes».

Sobre el borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder como chat, con el cuadro para escribir, o un correo en forma de hilo con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador tiene en cuenta lo que ha dicho alguien en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de más antiguo a más reciente: primero los mensajes anteriores al que trata la tarea y luego las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea llevan la marca «Esta tarea» y se abren en la vista, en un chat y en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade los mensajes más antiguos. El resto del hilo de correo aparece plegado por encima y por debajo. **Volver a la tarea**, en el menú **⋮** y con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en ese mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados se pliegan tras **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos de conversación largos, los nombres de los remitentes y las tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Llevan la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

**Detalles** de un correo muestra solo lo que no aparece en el encabezado, como las direcciones completas de Cc, Cco o una dirección distinta para responder. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la app correspondiente al mensaje, aparece en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), la frecuencia con la que se repite, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa primero **Mostrar más**. Copiar pone solo el valor en el portapapeles, con sus saltos de línea.

Una tarea que indica «Esperando a» enlaza al último mensaje que les enviaste y cuya respuesta estás esperando: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para lo que necesites. Al crearla no se envía nada. Si no has elegido **Trabajo** ni **Personal**, se asigna al área que corresponda según la persona y el asunto. También busca el correo al que da seguimiento, aunque sea antiguo.

Si cierras la tarea antes de añadirla, el texto y las opciones seguirán ahí la próxima vez. Los archivos no se conservan. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día u hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica su origen, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. También puedes adjuntar solo archivos: tu Machine crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen en tamaño reducido. Púlsalas para verlas a tamaño completo.
