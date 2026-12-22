---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesite tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b5cfc4d924279c
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque ocupe varios mensajes.

Un chat al que ya respondiste, una conversación de asistencia que gestiona tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como un formulario o una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo durante un día. Tu móvil también te avisa.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si no puede continuar o usar el resultado sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de un informe para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que terminaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, por ejemplo, por qué eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué aprendió tu Machine. Los pasos habituales no incluyen notas. Usa fuentes de la propia área de la tarea y no muestra las que se mantienen privadas.

Después de enviar algo, aparece una nota breve que indica adónde fue la tarea, por ejemplo, «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si tu respuesta necesita una comprobación, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer el trabajo, como «Lo enviaré el martes», mantiene abierta la tarea. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes encontrarla con Buscar por su título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo que ya venció o vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, aparecen de más reciente a más antiguo. La tarea conserva su lugar mientras tu Machine la prepara y cuando se completa: solo cambia su marca. Los demás grupos abiertos muestran primero lo vencido o lo que vence mañana o antes, y luego el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que pierden relevancia. Tu Machine lo decide según lo que ya sabe: cuánto importa, una promesa que hiciste, una fecha límite de esta semana, la cercanía con las personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada ni pagar un coste adicional por la IA.

Si tienes [objetivos](dashboard.md) activados, las tareas que hagan avanzar alguno de ellos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo terminó. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que ya está hecho, se cierra automáticamente al cabo de un día y aparece **Deshacer**. En caso contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje muestra que el trabajo se completó antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo no la cierra. Tampoco lo hace una respuesta que diga que adjunta un archivo si no hay ninguno.

Si un mensaje proviene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a quien escribió con su propia dirección, nunca con el nombre que usó. Tu Machine comprueba el mensaje con la persona cuya dirección ya tienes, nunca con quien lo escribió.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Se queda en **Esperando a otros** hasta que llegue un mensaje nuevo o sea la hora del siguiente seguimiento. Si solo quieres esperar a que responda, desactiva los recordatorios en el chat de la tarea.

Las tareas que esperan una fecha aparecen en **Vuelve más tarde** e indican cuándo volverán. Si tu Machine prometió hacer una comprobación, la hará entonces y te mostrará lo que encontró. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que devuelvas una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día, o a la mañana siguiente si ya pasó. Indica a quién sigue esperando y muestra el botón **Escribe un mensaje para recordar**, con un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envía, la tarea vuelve a **Esperando a otros** hasta la próxima comprobación. Si te correspondía responder, puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo promete hacer el trabajo la mantiene abierta.

Si la tarea consiste en esperar un resultado que entregará otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando sea el momento de insistir, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué comprobó. Si algo no coincide, se saltaron tu visto bueno o sigue pendiente tu parte de un intercambio, la tarea vuelve y explica por qué.

Si la respuesta ya está en otra tarea, por ejemplo, una respuesta que les enviaste, se cierra la tarea pendiente y te lleva a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo donde aparecerás, tu Machine lee esa página cuando llega el momento de insistir. Si el resultado aparece ahí y no estaba cuando la tarea empezó a esperar, lo comprueba de la misma manera antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a leerla la mañana siguiente a esa fecha. En caso contrario, la tarea vuelve como antes, con «Comprobado» o «No se pudo abrir» y la página en su chat.

Una tarea que lleva una semana sin novedades pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero después de unos días de ausencia. No hay novedades si no recibiste ningún mensaje nuevo ni hiciste nada en la tarea, como escribir en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También las importantes, las que empeoran si se espera, las que prometiste y las que ayudan a un objetivo, salvo que pierdan relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace con cada una por separado, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado en una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, pasa a Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Abrirla, escribir en el chat, editarla, posponerla o recibir un mensaje nuevo hace que vuelva.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y deja la lista vacía. Mientras hace una comprobación, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece en la línea, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Cuando Trabajo o Personal está seleccionado, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como una pieza que se reinicia continuamente, no es de Trabajo ni de Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o la tarde y lo que incluye, por ejemplo, **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Púlsala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, desaparecerá de todos tus dispositivos hasta el siguiente resumen.

Cuando aparecen más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero lo que más necesita tu atención. Pulsa un nombre para abrirlo o **Todo**, con el número de elementos, para verlos todos, también los que no caben en la fila. Si hay tres o menos, se muestran tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue abierto, tanto en Trabajo como en Personal, o solo en el área que hayas elegido.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. Los mensajes que puede leer y desde los que puede enviar también cambian. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes relacionados están allí, se mueve automáticamente y sigue adelante. En caso contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que añadiste sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces, no pertenece a ninguna de las dos y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que proviene. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que moviste o asignaste tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece y con quién se comparte, nunca dónde responde: la respuesta siempre se envía en la conversación original, también después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y continúan, con Deshacer. En el ordenador, `O` la inicia, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una tarea que omitiste, `Z` deshace la acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que escribiste y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus palabras. Pulsa Intro para continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del proceso con la marca **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el proceso: **Responder** permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas cosas se enviaron o cerraron y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, se pausan las comprobaciones: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche, se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes enseguida. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: muestra qué leyó la última comprobación y qué ocurrió después, con **Revisar ahora**.

Ese espacio también indica cuándo se inicia una comprobación, si ha fallado o si se ha retrasado. Vuelve a pulsarlo para cerrar los detalles, también mientras se está haciendo una comprobación. También puedes preguntarle por el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que encontró en cada fuente que leyó, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen como estaban. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién escribió, el asunto o las primeras palabras, y la nueva tarea o el motivo por el que no hacía falta ninguna, como «Solo estaba en copia, responde un compañero» o «Reunión ya programada para el jueves». Si la comprobación no pudo determinar un motivo, el hilo no lo muestra. Pulsa uno para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Las notificaciones de Android sobre un mensaje que ya aparece en la lista solo se muestran una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. Los correos de facturación, de prueba o de invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, lo indica primero, con su nombre y tamaño, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, el canal aparece debajo de **Dónde**. En un chat privado, aparece la persona.

Si una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), al marcar como terminada la última tarea abierta, se marca como terminada la conversación. Si vuelves a abrir la tarea, la conversación también se reabre. Los chats se quedan en la Bandeja de entrada hasta que marques el chat como terminado. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué cambiar: cómo hacer algo o, cuando el borrador está listo, qué modificar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que pediste aparece debajo de **Aplicando el cambio…** (**Trabajando en ello…** si se trata de un mensaje de su chat, que también puede ser una pregunta). **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se mantiene el borrador anterior y aparece una explicación breve.

Un borrador preparado puede incluir **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o conserva el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En el ordenador, aparece junto a los demás botones cuando caben en una sola línea. En el móvil, está a la vista en las tareas listas sin borrador o que te hacen una pregunta. En los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo hiciste en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula a la tarea lo que hiciste en otro lugar: tu propio correo o mensaje de chat a esas personas, o una reunión a la que asististe con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimiento](knowledge-export.md). **Deshacer** o **Reabrir** la elimina.

Para resolverlo de otra manera, díselo en el **Chat** de la tarea. La respuesta solo menciona lo que cambió, como la hora a la que se pospuso. Si no pudo cambiar algo, como una fecha de vencimiento, te lo dirá.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve periódicamente](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Se abre sobre la tarea: indica cómo es el éxito, cuánto tiempo tienes y cuáles son tus límites. Tu Machine hace planes, prepara tareas y hace seguimiento hasta lograrlo o hasta que lo detengas. Tú sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo, «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y aparece como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que todavía tienes que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluye. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada, no. Cuando un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que recibió el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo era importante hasta una hora concreta, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de indicar que un mensaje o un traspaso para otra persona está listo, tu Machine comprueba los chats recientes que tienes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo pidieron y respondió que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona escribió en la misma conversación después de que se creara el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Vuelve a pulsar **Enviar** para enviar el borrador tal cual.

Si un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta cambia de lugar o se cancela una reserva, The Machine actualiza las tareas por su cuenta. Las que siguen siendo necesarias se ajustan al nuevo plan. Las que ya no requieren ninguna acción pasan a **Hecho / descartado** con el estado «No hace falta». El chat indica «Actualización:» y el motivo. **Deshacer** las recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te dice quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica su estado, cuándo vence, si se repite, de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal cuando ves todas las tareas y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

En **Detalles** se indica que la añadiste tú, su área y el ciclo completo de repetición. Mientras The Machine sigue trabajando, por ejemplo, «Preparando…» o «Escribiendo 3 seguimientos…», aparece un punto pequeño que palpita suavemente junto a las palabras. Deja de moverse si tu dispositivo tiene activada la opción para reducir el movimiento.

Los resúmenes o borradores largos muestran las primeras líneas y terminan con «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno, y sus iniciales si no. Los logotipos que no se distinguirían bien a ese tamaño, como uno blanco sobre fondo transparente o un nombre largo, también muestran la inicial.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido novedades». Aparece cuando la última comunicación con esa persona es antigua o no ha recibido respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en lugar de hacer conjeturas.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas terminadas conservan el título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje proviene, con el logotipo del servicio. Púlsala para abrir esa conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder directamente, con el cuadro para escribir, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona dijo en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea como «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) se muestra como una conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y se abren en una vista de chat o de hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado arriba y abajo. **Volver a la tarea**, en el menú **⋮** y marcada con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en la Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren de la misma manera desde Buscar, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes.

**Detalles** de un correo solo muestra la información que no aparece en su encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la opción de la propia app del mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), la repetición, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. Su título abre el chat. Las tareas terminadas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa primero **Mostrar más**. Copiar pone solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea «Esperando a» enlaza con el último mensaje que les enviaste y cuya respuesta esperas: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área que le corresponda según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se guardan para la próxima vez; los archivos, no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie.», «3 nov», «14:00» o «dentro de 2 horas». También puedes hacerlo en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado muestra su origen, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite sacar una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. No hace falta nada más: puede crear la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
