---
title: Tareas
area: cards
summary: Una tarea por cada cosa que requiere tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: af1e90e7d0662fb7
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de asistencia que gestiona tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba, aparece un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día, y también te llega al móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; cuando el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de la preparación de una reunión o del resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita).
- **Más antiguos**: tareas plegadas que no han tenido novedades durante una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como por qué eligió otra hora. Toca la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no llevan nota. Usa fuentes del área de la propia tarea y omite las fuentes que se mantienen privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lunes». Si la respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que ya ha vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparece lo más reciente. La tarea mantiene su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparece lo que ya ha vencido o vence mañana o antes, y después el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

Justo después de las tareas que vencen pronto aparecen las más importantes, y al final las que están perdiendo relevancia. Tu Machine lo decide según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, la cercanía que tienes con las personas y si esperar empeora las cosas o las vuelve menos relevantes. No tienes que configurar nada y no hay ningún coste adicional de IA.

Con los [objetivos](dashboard.md) activados, una tarea que contribuya a uno de ellos aparece antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra sola al cabo de un día, con **Deshacer**. Si no, espera a que toques **Marcar como hecho**.

Si un mensaje indica que el trabajo ya estaba hecho antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo requiere una respuesta se cierra sola cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que hay un archivo adjunto cuando no lo hay no la cierra.

Cuando un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a esa persona por su propia dirección, nunca por el nombre que ha usado. Tu Machine lo comprueba con la persona de la dirección que ya tienes, nunca con quien escribió el mensaje.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso correspondiente. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la devuelve a la lista.

Lo mismo ocurre después de que hayas hecho una pregunta: la tarea vuelve la mañana anterior a la fecha límite, el mismo día de la fecha límite si es más tarde, o a la mañana siguiente si ya ha pasado. Indica de quién sigue pendiente y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio mensaje de recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te tocaba responder, la tarea puede pasar a **Hecho** cuando la respuesta la resuelva. Si la respuesta solo promete hacer el trabajo, la tarea sigue abierta.

Cuando una tarea depende de un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** muestra **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado. Entonces se cierra sola, con el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden, e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si la respuesta ya aparece en otra tarea, como una respuesta que te han enviado, se cierra la tarea que estaba pendiente y señala la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Cuando el resultado vaya a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerás, tu Machine lee esa página cuando toca insistir. Si aparece y no aparecía cuando la tarea empezó a esperar, se comprueba de la misma manera antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y la fecha límite aún no ha llegado, vuelve a leerla a la mañana siguiente. De lo contrario, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas tras unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** lo hace una por una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a la lista.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un siguiente paso concreto, como máximo tres veces por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa con la lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, lo indica en la línea, con **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. En el móvil y el ordenador se mantiene la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como que un componente se reinicia continuamente, no es de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también cambia directamente a la otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 completadas, 3 abiertas. Tócala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, seguirá apareciendo en todos tus dispositivos hasta el siguiente resumen.

Si se juntan más de tres elementos adicionales en la parte superior, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero lo que más necesita tu atención. Toca un nombre para abrir ese elemento o **Todo** con el número de elementos para verlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue pendiente, para Trabajo y Personal, o solo para la opción que hayas seleccionado.

Las tareas de un proyecto muestran su nombre bajo el título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiar el proyecto o quitar la tarea de él. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia de área lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Cuando una tarea necesita la otra área para avanzar y todos los mensajes de los que procede están allí, se mueve a esa área y continúa por su cuenta. Si no, muestra **Mover a Trabajo** y no se mueve hasta que lo toques. Una tarea que añadas sin elegir Trabajo o Personal se mueve por su cuenta cuando descubre dónde corresponde. Hasta entonces no indica ni Trabajo ni Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otras empresas tuyas se asignan a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o ubicado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, nunca adónde responde: la respuesta siempre va a la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una que hayas omitido, `Z` deshace y Esc detiene el repaso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, como «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que escribas y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus indicaciones. Pulsa Enter para seguir mientras se reescribe. Cuando el nuevo borrador esté listo, vuelve al final del repaso, con la marca **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, tócala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final se cuentan las tareas enviadas o cerradas y las que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se revisan la próxima vez, en menos de una hora.

Por la noche, de 00:00 a 06:30, se pausan las comprobaciones: los mensajes nuevos siguen leyéndose y guardándose, y se revisan juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «Pausadas durante la noche. Se ponen al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en un chat o tocas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba las fuentes al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes nada abierto, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, toca **Comprobado a las 10:03** en la parte superior: muestra lo que se leyó en la última comprobación y qué pasó después, con **Revisar ahora**. En ese mismo sitio también se indica cuándo se realiza una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare siguen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que encontró en todas las fuentes que leyó, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en la lista siguen pendientes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, la línea indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estaba en copia. Un compañero está respondiendo» o «La reunión ya está programada para el jueves». Un hilo no muestra ningún motivo si la comprobación solo encontró uno impreciso. Toca un elemento para leerlo y ver el contexto de la conversación.

Se muestran los 10 primeros. Toca debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo se cuentan los correos que has recibido. Tus respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de una solución, nunca se leen ni se muestran. Los correos de facturación, de tu periodo de prueba o de una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer una tarea](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde va el mensaje del chat. Si es un grupo, lo indica primero con su nombre y el número de personas, como «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Cuando una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea pendiente también marca como hecha la conversación. Si reabres la tarea, la conversación vuelve a la bandeja de entrada. Un chat se queda en la bandeja de entrada hasta que lo marques como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** te pregunta qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué quieres cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si el cambio falla, se conserva el borrador anterior y se muestra un motivo breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En el ordenador, aparece con los demás botones cuando caben en una sola línea. En el móvil, se ve en las tareas listas sin borrador o que te hacen una pregunta. En los demás casos, está en la parte superior de **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como al responder en Gmail o Slack o al asistir a una reunión? Durante un día después de tocar **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: tus propios correos o mensajes de chat a las personas correspondientes, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en su **Chat**. La respuesta indica solo lo que ha cambiado, como una tarea pospuesta y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dirá.

En **…**:

- **Pasar…**: asígnala a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer periódicamente](recurring.md).
- **No hace falta**: desaparece de la lista. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat de la tarea, por ejemplo: «Cámbiale el nombre a…». Tu título se mantiene.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve por sí sola si ocurre algo nuevo, como recibir otro mensaje de esa persona, pero no cuando respondes tú. En ese caso, indica cuándo volvió y aparece como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en la factura. Las facturas que se pagan automáticamente, como las domiciliadas o las que usan una tarjeta guardada, no se convierten en tareas. Si un correo posterior indica que se ha pagado, como una confirmación del remitente, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo tenía sentido hasta una hora concreta, como confirmar algo antes de una reunión, se cierra sola después de esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de indicar que un mensaje o traspaso para otra persona está listo, tu Machine comprueba los chats recientes que has tenido con las personas incluidas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo pidieron y dijo que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para enviar el borrador tal como está.

Cuando un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se ha cambiado de sitio o se ha cancelado una reserva, The Machine actualiza sus tareas. Las tareas que siguen siendo necesarias se ajustan al nuevo plan. Las que ya no requieren ninguna acción pasan a **Hecho / descartado** como «No hace falta». En el chat se indica «Actualizado:» y el motivo, y **Deshacer** las recupera durante un día.

La primera vez que tienes tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Primero se prepara un borrador para esa respuesta, para que esté listo cuando llegues.

Cada tarea empieza con el título. La línea de debajo indica de quién trata, la organización si corresponde, el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, aparecen sus iniciales. Si un logotipo no se distingue a ese tamaño, como uno blanco sobre un fondo transparente o un logotipo horizontal con el nombre, también aparecen las iniciales.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece si el último contacto es antiguo o sigue sin respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en lugar de adivinar.

Si aparece el nombre de un canal que no está conectado, toca Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas hechas conservan su título y muestran debajo cómo terminaron, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede, junto con el logotipo del servicio. Tócala para abrir esa conversación en la misma ventana que la bandeja de entrada: un chat al que puedes responder como si fuera el propio chat, con el campo para escribir, o un correo como hilo con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de alguien en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, en orden cronológico: primero los mensajes anteriores al que trata la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea llevan la marca «Esta tarea» y aparecen abiertos, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes antiguos. El resto del hilo de correo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, usa el clip para adjuntar archivos, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre allí en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes antiguos que incluye como cita se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin procesar `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber más sobre los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Preguntar o la última comprobación. Llevan la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

Los **Detalles** de un correo solo muestran la información que no aparece en el encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparecen.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrirlo en la app correspondiente está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea, que puedes tocar para cambiarlos, además de tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas ocupan menos espacio; el mensaje del que proceden aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, toca **Mostrar más** primero. Copiar pone solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea que indica «Esperando a» enlaza el último mensaje que enviaste a esa persona y que estás esperando: «Correo a Pat · mar».

## Crear una tarea

**Nueva tarea**, debajo de **Buscar** en el ordenador, **+** en el móvil o `N`, añade una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área que corresponda según de quién trate y qué sea. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones estarán ahí la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas con la tarea, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado con la tarea, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, puedes tocar la cámara para hacer una foto. Se pueden añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Toca × para quitar un archivo.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. Puedes crearla solo con archivos: completa la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
