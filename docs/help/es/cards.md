---
title: Tareas
area: cards
summary: Una tarea por cada cosa que te necesita, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 76efb83261182c11
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo te necesita. Una tarea por asunto, aunque haya varios mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece un último paso que confirmaste, como enviar un formulario o resolver un problema mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día. También te avisa el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo llevan a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una sesión informativa de una reunión o el resumen diario, una línea que indica que solo tienes que leerlo y que no hay nada que hacer (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que terminaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que tomó tu Machine, por ejemplo, por qué eligió otra hora. Toca la nota para leer el mensaje anterior o ver qué aprendió tu Machine. Los pasos habituales no llevan nota. Usa fuentes de la propia área de la tarea y omite las que se hayan marcado como privadas.

Después de enviar, aparece una nota breve que indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si tu respuesta necesita comprobarse, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Si una respuesta solo promete que se hará el trabajo, como «Lo enviaré el martes», la tarea sigue abierta. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes buscarla por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las tareas más recientes. Una tarea conserva su sitio mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes; después, el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, la cercanía que tienes con las personas y si esperar lo empeora o hace que pierda relevancia. No tienes que configurar nada ni pagas ningún coste adicional de IA.

Si tienes [objetivos](dashboard.md) activados, una tarea que te ayude a avanzar en uno de ellos aparece antes que otras que no venzan pronto. Debajo aparecen **Ayuda a:** y el objetivo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que está hecha, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que toques **Marcar como hecho**.

Si un mensaje indica que el trabajo se hizo antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «No es Sam Lee». Muestra a la persona con su dirección real, nunca con el nombre que haya usado. Tu Machine consulta sobre ese mensaje a la persona cuya dirección ya tienes, nunca a quien lo escribió.

Una tarea que aún depende de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Se queda en **Esperando a otros** hasta que llega un mensaje nuevo o la hora del siguiente seguimiento. Si solo quieres esperar a que responda, pide que no haya recordatorio en el chat de la tarea.

Una tarea pendiente de una fecha aparece en **Vuelve más tarde** e indica cuándo volverá. Si tu Machine prometió comprobar algo, lo hace entonces y te muestra lo que encontró. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hagas una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya ha pasado. Indica a quién sigue esperando y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio mensaje de recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si la respuesta te correspondía a ti, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Si la respuesta solo promete que se hará el trabajo, la tarea sigue abierta.

Si una tarea consiste en esperar un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ya tienes el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando sea hora de insistir, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, indícalo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide y te indica qué comprobó. Si hay alguna diferencia, omitieron tu visto bueno o aún está pendiente tu parte de un intercambio, la tarea vuelve y te explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta a la persona, se cierra la tarea pendiente y te dirige a la otra, con **Deshacer**, para que una respuesta genere una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerás, tu Machine consulta esa página cuando llega el momento de insistir. Si aparece el resultado y no aparecía cuando la tarea empezó a esperar, lo comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla la mañana siguiente. Si no, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea que lleve una semana sin novedades pasa de Para ti a **Más antiguos**, para que las tareas recientes aparezcan primero cuando vuelvas tras unos días. No hay novedades si no hay ningún mensaje nuevo ni actividad tuya en la tarea, como un mensaje en el chat, una edición o posponerla. Consultarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que prometiste y las que ayudan a alcanzar un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como No hace falta todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie ha tocado una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, pasa a Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a Para ti.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada te necesita, tu Machine descansa y la lista queda vacía. Mientras comprueba algo, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en la línea y muestra **Revisar ahora**.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como que un componente no deja de reiniciarse, no es de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también te permite cambiar directamente a otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre de tu último resumen de la mañana o la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo. Usa **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, desaparecerá de todos tus dispositivos hasta el siguiente resumen.

Si se juntan más de tres elementos adicionales en la parte superior, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, empezando por el que más te necesita. Toca un nombre para abrirlo o toca **Todo** y el número para abrirlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen por separado. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que has terminado hoy y lo que sigue abierto, en Trabajo y Personal o solo en la opción seleccionada.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, permite pasar una tarea a tu otra área. También cambia lo que puede leer y desde dónde puede enviar mensajes. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de origen están allí, se mueve a esa área automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y la tarea no se mueve hasta que lo toques. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces, no aparece en ninguna de las dos áreas y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita leer otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra de tus empresas va a las tareas de esa empresa, y las tareas sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, son Personales desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) de trabajo, es de Trabajo desde el principio.

Las tareas que hayas movido o asignado tú siempre se quedan donde las pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero no adónde responde: la respuesta siempre se envía a la conversación correspondiente, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` inicia el repaso, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` marca la tarea como hecha, `S` la pospone, `N` la marca como no necesaria, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la acción y Esc detiene el repaso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en Mac) envía lo que escribas y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto con tus palabras. Pulsa Enter para continuar mientras se prepara la nueva versión. Cuando el nuevo borrador esté listo, vuelve al final del repaso y aparece como **Nuevo borrador**.

Si debajo del cuadro se sugiere una edición, tócala para solicitar ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** permite escribir tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 esperando o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, dentro de una hora.

Por la noche, entre las 00:00 y las 06:30, se pausan las comprobaciones: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea por la noche, las comprobaciones vuelven a ejecutarse con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, toca la línea de tu Machine para verla y acceder a **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, toca **Comprobado a las 10:03** en la parte superior para ver qué se leyó en la última comprobación y qué ocurrió. También aparece **Revisar ahora**. Ahí se indica cuándo se ejecuta una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen sus propios tiempos de actualización.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que se encontró en cada fuente consultada, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo indica el resultado de esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva tiene que esperar a un momento más adecuado, como el resumen de la mañana, se indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estaba en copia; responde otra persona del equipo» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo poco concreto, no se muestra ningún motivo para el hilo. Toca uno para leerlo y ver los mensajes relacionados.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante las 12 horas siguientes a la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus respuestas para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso sobre una reparación, nunca se leen ni aparecen en la lista. El correo sobre facturación, tu periodo de prueba o una invitación sí se lee con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, lo indica primero con su nombre y tamaño, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, el canal aparece debajo de **Dónde**. En un chat privado, aparece la persona.

Cuando una tarea está vinculada a una conversación de correo en la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca la conversación como hecha. Si reabres la tarea, la conversación vuelve a aparecer. Un chat permanece en la Bandeja de entrada hasta que lo marques como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** te pregunta qué quieres cambiar: cómo hacerlo o, si ya hay un borrador, qué quieres cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de tocar **Guardar cambios**, la tarea se queda donde está y conserva a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que pediste aparece debajo de **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y aparece una explicación breve.

Un borrador preparado puede incluir la opción **Otro enfoque** debajo. Ábrela para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En el ordenador, aparece con los demás botones si caben en una sola línea. En el móvil, se ve en las tareas listas que no tienen borrador o que te hacen una pregunta. En los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista inmediatamente y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has resuelto en otro sitio, como con una respuesta en Gmail o Slack o en una reunión? Durante un día después de tocar **Marcar como hecho**, tu Machine vincula lo que hagas en otro sitio con la tarea: tus correos o mensajes de chat a las personas correspondientes, o una reunión a la que hayas asistido con ellas, en las cuentas del área de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** la elimina.

Para resolverlo de otra manera, indícalo en el **Chat** de la tarea. La respuesta solo menciona lo que ha cambiado, como que se ha pospuesto y hasta cuándo. Si no se ha podido cambiar algo, como la fecha de vencimiento, te lo indica.

En **…**:

- **Pasar…**: asígnasela a alguien del equipo, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [volverá a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, indica por qué: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». Tu título se conserva.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente si ocurre algo nuevo, como un mensaje nuevo de la otra persona, pero no si respondes tú. La tarea indica cuándo volvió y aparece como nueva en la lista. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada, no. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea necesaria hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba los chats recientes con quienes participan, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque alguien pidió algo y la otra persona dijo que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo retiene y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. La respuesta que envíes desde **Leerla** cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, como cuando una fiesta cambia de lugar o se cancela una reserva, The Machine actualiza las tareas automáticamente. Si sigue siendo necesaria, la tarea se ajusta al nuevo plan. Si ya no hay nada que hacer, pasa a **Hecho / descartado** con el estado «No hace falta». El chat indica «Actualizado:» y explica por qué. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón correspondiente o pulsas ×.

El primer día, en la parte superior de Tareas aparece un saludo y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con el título. La línea que aparece debajo indica en qué estado está, cuándo vence, si se repite, de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal cuando ves todas las tareas y cuándo llegó. Toca un nombre para abrir su página en Graph.

En **Detalles** puedes ver que la tarea la has añadido tú, su área y toda la frecuencia con la que se repite. Mientras The Machine sigue trabajando en ella, por ejemplo, «Preparando…» o «Escribiendo 3 seguimientos…», aparece un pequeño punto que parpadea suavemente junto al texto. Si el dispositivo tiene activada la opción para reducir el movimiento, el punto no se mueve.

Si el resumen o el borrador son largos, se muestran las primeras líneas y terminan en «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, aparecen sus iniciales. Si un logotipo no se entiende bien a ese tamaño, por ejemplo, porque es blanco sobre un fondo transparente o tiene un nombre muy ancho, también aparecen las iniciales.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo. No ha habido nada desde entonces». Aparece cuando el último mensaje con esa persona es antiguo o no tiene respuesta e indica los canales que no están conectados, como WhatsApp. Tu Machine explica lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, toca Conectar a su lado para conectarlo.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas hechas conservan el título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje de origen y muestra el logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la Bandeja de entrada: en el chat puedes responder directamente y escribir en el cuadro; el correo aparece como un hilo con **Responder** debajo. El borrador muestra el logotipo del destino, para que sepas enseguida si vas a responder por Slack o por correo.

Si el borrador tiene en cuenta lo que otra persona ha dicho en otro lugar, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que origina la tarea y las respuestas posteriores. En WhatsApp, Telegram y Signal, tus mensajes aparecen a la derecha, igual que en la app.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y abiertos en la vista, tanto en el chat como en el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. El resto del hilo de correo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en la Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados aparecen plegados bajo **•••**, como en Gmail. Pulsa ahí para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta diferente. Si no hay nada más que añadir, no aparece.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de iniciar el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (toca cualquiera para cambiarlo), la frecuencia, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea hecha ocupa poco espacio; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, toca **Mostrar más** primero. Copiar coloca solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea que indica «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) añade una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, se conservarán el texto y las opciones para la próxima vez, pero no los archivos. **Descartar** en el mensaje elimina todo.

- **Vence**: escribe un día o una hora, por ejemplo, «mañana», «el próximo vie.», «3 nov», «14:00» o «dentro de 2 horas». También puedes hacerlo en tu idioma. El icono del calendario tiene opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado hace una foto. Puedes adjuntar hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan con la tarea y The Machine los lee mientras trabaja en ella. Puedes adjuntar solo archivos: crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
