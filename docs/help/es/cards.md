---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesite tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: b4247a9e63300256
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque haya varios mensajes.

Un chat al que ya has respondido, una conversación de soporte que gestiona tu equipo o una propuesta que nadie ha pedido normalmente no aparece en tu lista.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, muestra un último paso que confirmaste, como un formulario o una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, durante un día como máximo. También recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; cuando el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ella) o, si es un informe para una reunión o el resumen diario, indica que solo tienes que leerlo, sin hacer nada (**Hecho** la quita de la lista).
- **Más antiguos**: plegadas, las tareas en las que no ha habido novedades durante una semana (más abajo).
- **Esperando a otros**: plegadas, las tareas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, primero las más recientes, con la hora a la que terminaron, por ejemplo, «Hecha hace 5 minutos». Las tareas que parecen terminadas aparecen marcadas como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, por ejemplo, por qué ha elegido otra hora. Toca la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen notas. Usa información de las fuentes del área de esa tarea y excluye las fuentes marcadas como privadas.

Después de enviar algo, aparece una nota breve que indica adónde ha ido la tarea, por ejemplo, «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Si tu respuesta necesita una comprobación, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer el trabajo, como «Te lo envío el martes», deja la tarea abierta. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes encontrarla con Buscar por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparece lo más reciente. Una tarea mantiene su sitio mientras tu Machine la prepara y cuando está hecha: solo cambia su marca. En los otros grupos abiertos, primero aparece lo vencido o lo que vence mañana o antes, y después lo más reciente. La barra lateral mantiene el mismo orden.

Justo después de lo que vence pronto aparecen las tareas más importantes. Las que pierden relevancia van al final. Tu Machine lo determina según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, la cercanía que tienes con esas personas y si esperar empeora la situación o hace que importe menos. No hay nada que configurar ni ningún coste adicional de IA.

Si tienes [objetivos](dashboard.md) activados, las tareas que te ayudan a avanzar en uno de ellos aparecen antes que las otras que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que está hecha, se cierra automáticamente al cabo de un día y aparece **Deshacer**. En las tareas pospuestas, el día empieza cuando termina el aplazamiento. En los demás casos, la tarea espera a que la marques con **Marcar como hecha**.

Si un mensaje indica que el trabajo se terminó antes de la primera notificación de una tarea, esa notificación no se envía. Encontrarás la tarea en **Hecho / descartado**, marcada como **Parece hecha**, y se cerrará automáticamente un día después de la hora prevista para la notificación.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje viene de una dirección que se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su dirección real, nunca con el nombre que haya usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Se queda en **Esperando a otros** hasta que llega un mensaje nuevo o la hora del siguiente seguimiento. Para esperar solo su respuesta, pide en el chat de la tarea que no haya ningún recordatorio.

Una tarea pendiente para una fecha aparece en **Vuelve más tarde** e indica cuándo volverá. Si tu Machine prometió hacer una comprobación, la hace entonces y muestra lo que ha encontrado. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas hecho una pregunta: la tarea vuelve la mañana antes de la fecha límite, el mismo día si la fecha límite es más tarde, o a la mañana siguiente si ya ha pasado. Indica a quién sigue esperando y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si debías responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo prometa hacer el trabajo la deja abierta.

Si la tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo es distinto, no dieron su visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les enviaste, se cierra la tarea pendiente y enlaza con la otra. También muestra **Deshacer**, para que una respuesta genere una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de insistir. Si aparece allí y no aparecía cuando la tarea empezó a esperar, también lo comprueba antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, la vuelve a consultar a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las tareas recientes aparezcan primero después de unos días fuera. No hay novedades si no has recibido mensajes nuevos ni has hecho nada en ella, como enviar un mensaje de chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que prometiste y las que ayudan a alcanzar un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca todas las tareas de Más antiguos como no necesarias tras una sola confirmación, igual que **No hace falta** permite hacerlo una por una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si nadie responde durante otra semana, se pliega en Vuelve más tarde, y deja de contar en el número del icono de la app y en el resumen de la mañana. Abrirla, enviar un mensaje de chat, editarla, posponerla o recibir un mensaje nuevo hace que vuelva a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un único siguiente paso concreto, hasta un máximo de tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine espera con la lista vacía. Mientras hace una comprobación, se activa y te lo indica. Si una comprobación falla o se retrasa, lo verás en la línea, con **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como una pieza que no para de reiniciarse, no es ni de Trabajo ni Personal, y solo aparece en Todo.

La línea de la parte superior de la lista también te permite cambiar directamente a la otra vista: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica el último resumen de la mañana o de la tarde y lo que cuenta, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leer el resumen y usar **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, seguirá apareciendo en todos tus dispositivos hasta el siguiente resumen.

Cuando se acumulan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se pliegan en una fila con sus nombres, primero lo que más necesita tu atención. Toca un nombre para abrirlo o **Todo**, con el número de elementos, para abrirlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se pliegan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el filtro que tengas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, permite mover una tarea a tu otra área. También se mueve el acceso a los mensajes que puede leer y desde los que puede enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita tu otra área para continuar y todos los mensajes de origen están allí, se mueve a esa área automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo toques. Si creas una tarea sin elegir Trabajo o Personal, se mueve automáticamente cuando descubre dónde corresponde. Hasta entonces, no indica ni Trabajo ni Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de tus otras empresas va a las tareas de esa empresa, y las tareas sobre tu vida personal, como un mensaje de tu familia a tu dirección del trabajo, son personales desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: las respuestas siempre se envían en la conversación original, también después de moverla, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar**, **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como no necesaria, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que escribas y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus palabras, y Enter permite continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del proceso, marcado como **Nuevo borrador**.

Si debajo del cuadro aparece una sugerencia de edición, tócala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el proceso: **Responder** te permite dar tu respuesta. Las tareas que aún se están preparando se añaden en cuanto están listas. Al final, se cuenta lo que se ha enviado o cerrado y lo que sigue preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, toca **Comprobado a las 10:03** en la parte superior: muestra lo que leyó la última comprobación y lo que ocurrió, con **Revisar ahora**.

Ese espacio también indica cuándo se inicia una comprobación, si ha fallado o si se ha retrasado. Tócalo otra vez para cerrar los detalles, incluso mientras se ejecuta una comprobación. También puedes preguntar en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes que ha leído, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva queda a la espera de un momento más adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, junto al icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo en copia. Responde un compañero» o «La reunión ya está fijada para el jueves». Si la comprobación solo ha encontrado un motivo poco claro, el hilo no muestra ningún motivo. Toca uno para leerlo y ver el contexto de la conversación.

Se muestran los 10 primeros y, al tocar debajo, aparece el resto. El número que aparece junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Las notificaciones de Android sobre un mensaje que ya está en la lista solo aparecen una vez. La línea se muestra durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para obtener contexto y registrar promesas, pero no cuentan como correo nuevo. Los correos de The Machine, como el resumen de la mañana o un aviso de corrección, nunca se leen ni se muestran. El correo sobre la facturación, el periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, primero lo indica junto con su nombre y tamaño, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack de un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Cuando una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca la conversación como hecha. Si vuelves a abrir la tarea, la conversación vuelve a aparecer. Los chats se quedan en la Bandeja de entrada hasta que marcas el chat como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué cambiar: cómo hacerlo o, cuando el borrador está listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo borra.

Después de **Guardar cambios**, la tarea permanece donde está y mantiene visible el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…** (**Trabajando en ello…** para un mensaje del chat de la tarea, que también puede ser una pregunta). **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si el cambio falla, se conserva el borrador anterior y se muestra un motivo breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecha** significa que ya está resuelta. En el ordenador aparece junto a los demás botones cuando caben en una línea. En el móvil está visible en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has hecho en otra parte, como al responder en Gmail o Slack o al asistir a una reunión? Durante un día después de **Marcar como hecha**, tu Machine vincula lo que has hecho en otro sitio con la tarea: el correo o mensaje de chat que has enviado a esas personas, o una reunión a la que has asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimiento](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres que se haga de otra manera, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, como si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md) o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve periódicamente](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Se abre sobre la tarea: explica qué significa tener éxito, cuánto tiempo hay y cuáles son tus límites. Tu Machine planifica, prepara tareas y hace seguimiento hasta lograrlo o hasta que la detengas. Tú sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo, «Cámbiale el nombre a…». El título se conserva.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente si ocurre algo nuevo, como recibir otro mensaje de esa persona, pero no si respondes tú. En ese caso, indica cuándo volvió y aparece como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica. No ocurre con las facturas que se pagan automáticamente, como una domiciliación o una tarjeta guardada. Si un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la devuelve a la lista durante un día.

Una tarea que solo importa hasta una hora concreta, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Se mueve a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la devuelve a la lista durante un día.

Antes de que un mensaje o una tarea delegada aparezca como lista, tu Machine revisa tus chats recientes con las personas implicadas, incluidos los chats de grupo, y hace que Slack los lea. Si un mensaje posterior indica que la tarea ya está hecha, por ejemplo, porque se lo pidieron a alguien y dijo que sí, se cierra automáticamente. **Deshacer** la devuelve a la lista durante un día.

Después de **Hazlo**, el borrador aparece de inmediato, con «Slack se está revisando» hasta que termine la comprobación. Ya puedes enviarlo. Si algo en Slack cambia el borrador, este se actualiza, a menos que lo hayas editado, abierto para enviarlo o enviado. Si resulta que ya está hecho, no se cierra: aparece como **Parece hecha**, con el motivo, y tú decides. Los borradores preparados con antelación esperan a que Slack termine la comprobación.

Si otra persona ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque han cambiado de local una fiesta o se ha cancelado una reserva, The Machine actualiza sus tareas automáticamente. Una tarea que sigue siendo necesaria se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» y el motivo. **Deshacer** la devuelve a la lista durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón correspondiente o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te indica quién lleva más tiempo esperando una respuesta tuya. Esa respuesta se prepara primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica su estado, cuándo vence, si se repite, de quién se trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal si estás viendo todas las tareas y cuándo llegó. Toca un nombre para abrir su página en Graph.

En **Detalles** se indica si la has añadido tú, su área y la frecuencia completa con la que se repite. Mientras The Machine siga trabajando en ella, por ejemplo, con «Preparando…» o «Redactando 3 seguimientos…», aparece un pequeño punto que parpadea suavemente junto al texto. Si tu dispositivo tiene activada la reducción de movimiento, el punto se queda quieto.

Si el resumen o el borrador son largos, se muestran las primeras líneas y terminan con «…». **Mostrar más** abre el resto.

Los nombres de personas y organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, aparecen sus iniciales. Si el logotipo no se distingue en ese tamaño, por ejemplo, si es blanco sobre un fondo transparente o si es un logotipo horizontal con texto, también aparecen las iniciales.

La persona asociada a una tarea es aquella de la que trata: quien escribió el mensaje de origen, el invitado de la reunión o alguien a quien se menciona en el título o el texto. Una llamada que solo indica una hora no asocia a sus invitados. Si tu Machine no conoce a la persona, muestra el nombre del chat o no muestra a nadie.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo. No hay novedades desde entonces». Aparece cuando hace mucho que no tienes noticias de esa persona o no has respondido, e indica los canales que no están conectados, como WhatsApp. Tu Machine explica lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, toca Conectar a su lado para abrir esa conexión.

El título indica lo que hay que hacer y solo cambia si cambia la tarea. Las tareas hechas conservan su título y muestran debajo cómo terminaron, por ejemplo, «Hecha: Sam la firmó el martes».

Encima del borrador, una línea tenue indica el mensaje de origen, junto con el logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder como chat, con el campo de texto, o un correo como hilo, con **Responder** debajo. El borrador muestra el logotipo de su destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro lugar, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que originó la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea aparecen marcados como «Esta tarea» y abiertos en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado arriba y abajo. **Volver a la tarea**, con una flecha hacia atrás en el menú **⋮**, cierra el mensaje y muestra la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores que cita se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras sus imágenes se siguen cargando.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de las conversaciones, los nombres de los remitentes y las tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

Los **Detalles** de un correo solo muestran lo que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparecen.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrirlo en la app correspondiente está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (toca uno para cambiarlo), la frecuencia con la que se repite, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código incluyen un botón **Copiar**. Si la tarea está plegada, toca **Mostrar más** primero. Copiar pone solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea que indica «Esperando a» enlaza con el último mensaje que enviaste a esa persona, el que está pendiente de respuesta: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) permite añadir una tarea para cualquier asunto. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área correspondiente según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se guardan para la próxima vez. Los archivos no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes hacerlo en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado muestra su origen, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara de al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). × quita un archivo.

Los archivos se quedan con la tarea y The Machine los lee cuando trabaja en ella. No hace falta nada más: puede completar la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
