---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 15ccb907ff5085ec
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como enviar un formulario o resolver un problema mientras no estabas. Se queda ahí hasta que toques **Entendido**, durante un día como máximo, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo pone en marcha), **Te necesita** (antes necesita que tomes una decisión o respondas; si no se puede seguir trabajando o usar el resultado sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un resumen de una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades durante una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, empezando por las más recientes, con la hora a la que se terminaron, por ejemplo, «Hecho hace 5 minutos». Las que parecen terminadas aparecen marcadas como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como por qué eligió otra hora. Toca la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen notas. Tu Machine usa fuentes de la misma área que la tarea y omite las que se mantienen privadas.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Movida a Hecho» o «Enviado. Movida a Más tarde hasta el lunes». Si tu respuesta necesita una comprobación, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer algo, como «Te lo envío el martes», no cierra la tarea. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes buscarla por título o por la persona a quien se envió, también en Más tarde y Hecho.

En **Para ti**, primero aparecen las tareas vencidas o que vencen mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, las más recientes aparecen primero. La tarea mantiene su posición mientras tu Machine la prepara y cuando está hecha, solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y luego el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto, aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: la importancia, una promesa que hiciste, una fecha límite esta semana, la cercanía con las personas y si esperar empeora las cosas o las hace menos relevantes. No tienes que configurar nada ni pagar más por la IA.

Si activas los [objetivos](dashboard.md), las tareas que hacen avanzar uno de ellos aparecen antes que las que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que ya está hecha, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que la marques como **Marcar como hecho**.

Si un mensaje muestra que el trabajo se terminó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no hay ninguno no la cierra.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a esa persona con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece en **Esperando a otros** hasta que llegue un mensaje nuevo o su siguiente recordatorio. Si solo quieres esperar su respuesta, pide que no haya recordatorio en el chat de la tarea.

Una tarea que espera a una fecha aparece en **Vuelve más tarde** e indica cuándo volverá. Si tu Machine prometió comprobar algo, lo hará entonces y te mostrará lo que haya encontrado. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas hecho una pregunta: la tarea vuelve la mañana antes de la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya ha pasado. Indica quién sigue pendiente de responder y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la próxima comprobación. Si te tocaba responder, la tarea puede pasar a **Hecho** cuando tu respuesta resuelva el asunto. Una respuesta que solo promete hacer el trabajo no la cierra.

Si la tarea consiste en esperar a que otra persona entregue un resultado, como un contrato firmado, **Detalles** lo muestra como **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que se ha entregado el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo es distinto, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si la respuesta ya aparece en otra tarea, como una respuesta que les enviaste, la tarea pendiente se cierra y señala la otra, con **Deshacer**, para que una respuesta solo genere una tarea.

Si el resultado aparece en una página web pública que se menciona en los mensajes, como un artículo donde aparecerá tu nombre, tu Machine lee esa página cuando toca insistir. Si aparece en la página y no aparecía cuando la tarea empezó a esperar, se comprueba de la misma manera antes de cerrar la tarea. Tu Machine solo lee la página, como cualquier visitante, y no envía nada.

Si no aparece en la página y aún no ha pasado la fecha límite, tu Machine vuelve a leerla a la mañana siguiente. Si no, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje de chat, editarla o posponerla. Consultarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También las importantes, las que empeoran si se espera, las que prometiste y las que ayudan a un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba algo, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en la línea y aparece **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como una pieza que no deja de reiniciarse, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también te lleva directamente a la otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La línea de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y qué incluía, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo y usar **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, aparecerá en todos tus dispositivos hasta el próximo resumen.

Si se juntan más de tres elementos extra en la parte superior, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una línea con sus nombres, primero lo que más necesita tu atención. Toca un nombre para abrirlo o **Todo** con el número de elementos para abrirlos todos, también los que no caben en la línea. Si hay tres o menos, aparecen por separado. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el área que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia qué puede leer y desde dónde puede enviar mensajes. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita pasar a tu otra área y todos los mensajes de origen están allí, se mueve y continúa automáticamente. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo toques. Una tarea que hayas añadido sin elegir Trabajo ni Personal se mueve automáticamente cuando encuentra el área a la que pertenece. Hasta entonces no aparece ni en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otras empresas tuyas van a las tareas de esa empresa, y las tareas sobre tu vida personal, como un mensaje de tu familia enviado a tu dirección de trabajo, son Personales desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o colocado tú se queda siempre donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero no dónde responde: las respuestas siempre se envían en la conversación original, incluso después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista, y muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** con tus indicaciones. Pulsa Enter para seguir mientras se prepara la nueva versión. Cuando el nuevo borrador esté listo, vuelve al final del recorrido con la marca **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, tócala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el recorrido: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando estén listas. Al final, verás cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Tu Machine comprueba los mensajes cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, se pausan las comprobaciones: los mensajes nuevos se siguen leyendo y guardando, pero se comprueban juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en un chat o tocas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación inmediata.

**Revisar ahora** lee todas las fuentes inmediatamente. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, toca **Comprobado a las 10:03** en la parte superior: muestra qué leyó la última comprobación y qué encontró, con **Revisar ahora**. En ese mismo sitio se indica cuándo se hará una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que encontró en todas las fuentes que leyó, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva espera a un mejor momento, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo en copia. Responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo impreciso, el hilo no muestra ninguno. Toca uno para leerlo y ver los mensajes relacionados.

Aparecen los 10 primeros. Toca debajo para ver el resto. El número junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Tu Machine nunca lee ni muestra los correos que te envía, como el resumen de la mañana o un aviso de reparación. Los correos sobre facturación, tu periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, junto a **Posponer**. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, lo indica primero con su nombre y tamaño, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack en un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Si una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca como hecha la conversación. Si reabres la tarea, la conversación vuelve a aparecer. Los chats se quedan en la Bandeja de entrada hasta que marques el chat como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué se debe cambiar: cómo hacerlo o, cuando haya un borrador listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que pediste aparece debajo de **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se mantiene el borrador anterior y se indica brevemente el motivo.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** significa que ya está resuelto. En el ordenador, aparece junto a los demás botones si caben en una línea. En el móvil, se ve en una tarea lista sin borrador o que te hace una pregunta. En los demás casos, está al principio de **…**. La tarea desaparece de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo hiciste en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hayas hecho en otro sitio con la tarea: tu propio correo o mensaje de chat dirigido a sus participantes, o una reunión a la que asististe con ellos, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo quita.

Si quieres que se haga de otra manera, díselo en su **Chat**. La respuesta solo indica qué ha cambiado, como el aplazamiento y hasta cuándo. Si no se ha podido cambiar algo, como una fecha de vencimiento, también lo indica.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [volverá a aparecer con cierta frecuencia](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Indica qué significa tener éxito y cuáles son tus límites. Tu Machine planifica, prepara tareas y hace seguimiento hasta conseguirlo o hasta que lo detengas. Tú sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarle el nombre. También puedes pedirlo en el chat, por ejemplo, «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y aparece ordenada como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en la factura. Las facturas que se pagan automáticamente, como las de domiciliación bancaria o las asociadas a una tarjeta, no se convierten en tareas. Cuando un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de que un mensaje o un traspaso para alguien aparezca como listo, tu Machine comprueba los chats recientes que tienes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo pidieron y respondió que sí, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Si respondes desde **Leerla**, cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, como cuando se cambia el lugar de una fiesta o se cancela una reserva, The Machine actualiza las tareas automáticamente. Las que sigan siendo relevantes se adaptan al nuevo plan. Las que ya no tengan nada pendiente pasan a **Hecho / descartado** como «No hace falta». El chat indica «Actualizado:» y explica por qué. **Deshacer** las devuelve durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica en qué estado está, cuándo vence, si se repite, de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal cuando se muestran todas las tareas y cuándo llegó. Toca un nombre para abrir su página en Graph.

En **Detalles** se indica si la has añadido tú, el área y el patrón completo de repetición. Mientras The Machine siga trabajando en la tarea, por ejemplo, «Preparando…» o «Escribiendo 3 seguimientos…», aparece un punto pequeño que parpadea suavemente junto al texto. Se queda quieto si el dispositivo reduce las animaciones.

Los resúmenes o borradores largos muestran las primeras líneas y terminan en «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, muestran sus iniciales. Los logotipos que no se leen bien en tamaño pequeño, como los blancos sobre fondo transparente o los nombres muy anchos, también muestran la inicial.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto por correo hace 12 días; no ha habido nada desde entonces». Aparece cuando la última conversación es antigua o no ha tenido respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine explica lo que no sabe en vez de hacer conjeturas.

Si menciona un canal que no está conectado, toca **Conectar**, junto a su nombre, para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas hechas mantienen su título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador aparece una línea tenue con el nombre del mensaje de origen y el logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder directamente, con el cuadro para escribir, o un correo que muestra el hilo con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de alguien en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, en orden cronológico: primero los mensajes anteriores al que originó la tarea y después las respuestas. En WhatsApp, Telegram y Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea aparecen marcados como «Esta tarea» y se abren en una vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado por encima y por debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores que se citan aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail donde lo recibiste. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en su encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece nada.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de iniciar el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (toca uno para cambiarlo), la frecuencia de repetición, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, toca primero **Mostrar más**. Copiar guarda solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea «Esperando a» enlaza al último mensaje que les enviaste, aquel cuya respuesta estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para lo que quieras. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que corresponda según quién sea y de qué trate. También busca el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se conservarán para la próxima vez. Los archivos no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe una fecha o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado muestra su origen, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, toca la cámara que hay al lado para hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Toca × para quitar un archivo.

Los archivos se guardan con la tarea y The Machine los lee mientras trabaja en ella. Puedes añadir solo archivos: The Machine crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
