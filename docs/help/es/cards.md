---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: aee5e2085e3da453
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque incluya muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparece en tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba aparece un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita una decisión o una respuesta tuya; cuando no se puede continuar o usar el resultado sin algo que solo tú puedes aportar, como un precio, un dato o una elección, una línea bajo el título indica qué falta), **Preparando…** (tu Machine está trabajando en ello) o, si es un resumen para una reunión o el resumen diario, indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han recibido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas finalizadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen estar terminadas aparecen marcadas como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que tomó tu Machine, por ejemplo, por qué eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen ninguna nota. Usa fuentes del área de esa tarea y omite las fuentes que se mantienen privadas.

Después de enviar algo, una nota breve indica dónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Si la respuesta solo promete que se hará el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. Busca tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está atrasado o vence mañana o antes, después las preguntas de tu Fleet, luego las tareas de seguimiento de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. Una tarea mantiene su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas atrasadas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que van perdiendo relevancia. Tu Machine lo decide según lo que ya sabe: la importancia, una promesa que hiciste, una fecha límite esta semana, la cercanía con las personas y si esperar empeora las cosas o hace que pierdan relevancia. No tienes que configurar nada y no hay ningún coste adicional de IA.

Si activas los [objetivos](dashboard.md), una tarea que te ayude a avanzar en uno de ellos aparece antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que ya está terminado, la tarea se cierra automáticamente al cabo de un día y aparece **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo estaba hecho antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo no la cierra. Tampoco lo hace una respuesta que dice que se adjunta un archivo si no hay ninguno.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive.

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde hoy o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envía, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te correspondía responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Si la respuesta solo promete que se hará el trabajo, la tarea sigue abierta.

Si la tarea consiste en esperar un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: queda en **Esperando a otros** hasta que un mensaje indique que se ha obtenido el resultado. Entonces se cierra automáticamente, muestra el resultado y aparece **Deshacer**. Si no llega nada cuando toca hacer seguimiento, la tarea vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo es distinto, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer e indica el motivo.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta que les enviaste, se cierra la tarea pendiente y se indica dónde está la respuesta, con **Deshacer**, para que una respuesta solo genere una tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine consulta esa página cuando llega el momento de hacer seguimiento. Si aparece el resultado y no aparecía cuando la tarea pasó a estar pendiente, lo comprueba de la misma manera antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y la fecha límite todavía no ha llegado, vuelve a consultarla a la mañana siguiente de la fecha límite. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las tareas recientes aparezcan primero cuando vuelvas después de unos días. No hay novedades cuando no hay mensajes nuevos ni ninguna acción tuya, como un mensaje en el chat, una edición o posponer la tarea. Solo verla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También las importantes, las que empeoran si esperas, las que prometiste y las que ayudan a alcanzar un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace con cada una, y muestra **Deshacer**. Si hay alguna novedad, la tarea vuelve a Para ti.

Una tarea que nadie ha tocado en una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no hay respuesta durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la aplicación y en el resumen de la mañana. Si la abres, escribes un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto. Se pueden crear como máximo tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y muestra una lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en una línea, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Cuando está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como una pieza que se reinicia continuamente, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre de tu último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 completadas, 3 abiertas. Púlsala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Cuando se juntan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero lo que más necesita tu atención. Pulsa un nombre para abrir ese elemento o **Todo** con su número para verlos todos, incluidos los que no caben en la fila. Si hay tres o menos, se muestran tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue pendiente, tanto de Trabajo como de Personal o solo de la opción que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrirlo. **Proyecto**, en **Detalles**, permite cambiar el proyecto o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. Los mensajes que puede leer y desde los que puede enviar también cambian. **Deshacer**, en la nota, la devuelve al área anterior.

Cuando una tarea necesita la otra área para continuar y todos los mensajes relacionados ya están ahí, se mueve automáticamente a esa área y sigue adelante. De lo contrario, muestra **Mover a Trabajo**, y no se mueve hasta que lo pulses. Una tarea que añadas sin elegir Trabajo o Personal se mueve automáticamente cuando descubre a qué área pertenece. Hasta entonces, no aparece como Trabajo ni Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otras empresas tuyas van a las tareas de esa empresa, y una tarea sobre tu vida personal, como un familiar que escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: las respuestas siempre se envían en la conversación correspondiente, incluso después de mover la tarea, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, las recorre de una en una y en el orden de la lista, mostrando cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta aparecen en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En un ordenador, `O` la inicia, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la última acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardan las tareas a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que escribas y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** con tus indicaciones. Pulsa Intro para continuar mientras se reescribe. Cuando el nuevo borrador esté listo, vuelve a aparecer al final del proceso, con la marca **Nuevo borrador**.

Si debajo del cuadro se sugiere un cambio, púlsalo para solicitarlo directamente.

Las tareas que te hacen una pregunta también aparecen en el proceso: **Responder** permite contestarla. Las tareas que todavía se están preparando se añaden cuando están listas. Al final se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, desde las 00:00 hasta las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, en Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la aplicación, escribes en el chat o pulsas una tarea por la noche, las comprobaciones vuelven a funcionar con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación inmediatamente.

**Revisar ahora** lee todas las fuentes inmediatamente. Si no tienes nada abierto, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: verás lo que leyó la última comprobación y lo que encontró, con **Revisar ahora**. En ese mismo lugar también se indica cuándo se hará una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen sus propios tiempos.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas que indica lo que encontró en todas las fuentes que leyó, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Cuando una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, se indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estabas en copia, responde alguien de tu equipo» o «La reunión ya está programada para el jueves». No se muestra ningún motivo si la comprobación solo dio uno poco claro. Pulsa un elemento para leerlo y ver los mensajes de su contexto.

Se muestran los 10 primeros; pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para tener en cuenta el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. El correo sobre la facturación, la prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer una tarea](snooze.md).

En **Revisar y enviar**, la línea **Para** indica dónde se envía un mensaje de chat. Si es un grupo, lo indica primero con el nombre y el número de integrantes, como «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack en un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Cuando una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca como hecha la conversación. Si vuelves a abrir la tarea, la conversación vuelve a aparecer. Los chats permanecen en la Bandeja de entrada hasta que marques como hecho el propio chat. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué quieres cambiar: cómo hacer algo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se mantiene el borrador anterior y aparece un motivo breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o conserva el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o solicitar una edición.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece junto a los demás botones cuando caben en una sola línea. En un móvil, se muestra en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, aparece en la parte superior de **…**. La tarea desaparece de la lista al instante y el mensaje muestra **Deshacer**. Desliza el mensaje para quitarlo o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otra parte, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hayas hecho en otro lugar con la tarea: un correo o mensaje tuyo a esas personas o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres que se haga de otra manera, díselo en su **Chat**. La respuesta indica solo lo que ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como una fecha límite, te lo dice.

En **…**:

- **Pasar…**: asigna la tarea a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve de forma periódica](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo, «Cámbiale el nombre a…». Tu título se mantiene.

**Reabrir** vuelve a abrir una tarea cerrada. También puede volver a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no si respondes tú. En ese caso, indica cuándo volvió y aparece como nueva. El chat continúa donde lo dejaste, incluso después de varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea que incluye el importe, la fecha de vencimiento y los datos de pago de la factura. No ocurre con las facturas pagadas automáticamente, como las domiciliaciones o las tarjetas guardadas. Cuando un correo posterior indica que está pagada, por ejemplo, si quien la envía confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Se mueve a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de indicar que un mensaje o un traspaso para otra persona está listo, tu Machine comprueba tus chats recientes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque les preguntaron y dijeron que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si alguien ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo deja pendiente: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje más reciente cambia el plan, por ejemplo, si una fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza las tareas por su cuenta. Las que sigan siendo relevantes se ajustan al nuevo plan. Las que ya no tengan nada pendiente se mueven a **Hecho / descartado** con el estado «No hace falta». En su chat aparece «Actualizada:» con el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y un recordatorio de que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Primero se prepara esa respuesta, para que esté lista cuando llegues.

Cada tarea empieza con un título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Si Graph tiene la foto de una persona o el logotipo de una organización, aparece. Si no, se muestran sus iniciales. Los logotipos que no se leerían bien en ese tamaño, como uno blanco sobre fondo transparente o una marca denominativa ancha, también se muestran como iniciales.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo; no hay novedades». Se muestra cuando hace tiempo que no tienes noticias suyas o cuando no han respondido, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas hechas conservan el título y muestran debajo cómo terminaron, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea atenuada indica el mensaje de origen y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat que puedes contestar directamente, con el cuadro para escribir, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo de su destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de otra persona en otro lugar, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la aplicación.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y se abren a la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la aplicación Gmail si la tienes.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas en Cc, Bcc o una dirección de respuesta distinta. Si no hay nada que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia aplicación aparece en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza tu último mensaje y el mensaje que esperas recibir: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según quién y qué sea. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se guardan para la próxima vez, pero no los archivos. **Descartar**, en el mensaje, los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie.», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve de forma periódica. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas con la tarea, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que hay al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos permanecen en la tarea y The Machine los lee cuando trabaja en ella. Puedes usar solo archivos: The Machine crea la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
