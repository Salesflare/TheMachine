---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesita tu atención, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 9ff1b2cbaebc8b11
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que gestiona tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: en la parte superior aparece un último paso que confirmaste, como un formulario o una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también se avisa a tu móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo ejecuta), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú sabes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un resumen de una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen novedades desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se terminaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una breve nota sobre una decisión que ha tomado tu Machine, como por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen notas. Usa fuentes del área de la tarea y excluye las que se mantienen privadas.

Después de enviar, aparece una breve nota que indica adónde ha ido la tarea, por ejemplo, «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lunes». Si tu respuesta requiere una comprobación, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo prometa hacer el trabajo, como «Te lo envío el martes», mantiene abierta la tarea. El aviso de envío explica el motivo. **Abrir** te lleva a la tarea. Puedes buscarla por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está atrasado o vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las tareas más recientes. Una tarea conserva su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las que están atrasadas o vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: su importancia, una promesa que hayas hecho, una fecha límite de esta semana, la cercanía que tengas con las personas y si esperar empeora las cosas o les resta relevancia. No tienes que configurar nada ni pagar un coste extra por la IA.

Si has añadido [objetivos](dashboard.md), una tarea que ayuda a avanzar uno de ellos aparece antes que otras que no vencen pronto. Debajo indica **Ayuda a:** y el objetivo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo ha terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se terminó antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji sin más o una respuesta que dice que se adjunta un archivo cuando no es así no la cierran.

Si un mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example cuando la dirección real es sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso correspondiente. Se queda en **Esperando a otros** hasta que un mensaje nuevo o la hora del siguiente seguimiento la haga volver. Para esperar solo su respuesta, pide que no haya recordatorios en el chat de la tarea.

Una tarea pendiente de una fecha aparece en **Vuelve más tarde** y muestra cuándo volverá. Si tu Machine ha prometido hacer una comprobación, la hace en ese momento y muestra lo que ha encontrado. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana anterior a la fecha límite, el mismo día si la fecha límite es más tarde, o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando respuesta y muestra el botón **Escribe un mensaje para recordar**, que prepara un borrador breve para que lo revises y envíes. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea volverá a **Esperando a otros** hasta la siguiente comprobación. Si te correspondía responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo prometa hacer el trabajo la mantiene abierta.

Si una tarea depende de un resultado que entrega otra persona, como un contrato firmado, **Detalles** indica **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje indique que se ha conseguido el resultado. Entonces se cierra automáticamente con el resultado y **Deshacer**. Si no llega nada cuando toca hacer el seguimiento, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar lo que se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide y explica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta ya aparece en otra tarea, como una respuesta que les hayas enviado, se cierra la tarea que estaba esperando y enlaza con la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado aparecerá en una página web pública que mencionan sus mensajes, como un artículo en el que aparecerá tu nombre, tu Machine lee esa página cuando llega la hora de hacer el seguimiento. Si aparece el resultado y no aparecía cuando la tarea empezó a esperar, lo comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a leerla a la mañana siguiente. Si no, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas unos días después. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca todas las tareas de Más antiguos como innecesarias tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si algo cambia en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Abrirla, escribir en el chat, editarla, posponerla o recibir un mensaje nuevo hace que vuelva a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un único siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te avisa. Si una comprobación falla o se retrasa, lo indica en una línea y muestra **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. En el móvil y el ordenador aparece la misma selección. Cuando está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas. Un aviso sobre tu Machine, como que un componente se reinicia continuamente, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila superior de la lista muestra el nombre de tu último resumen de la mañana o de la tarde y lo que incluye, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Pulsa la fila para volver a leerlo. Usa **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si aparecen más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, empezando por lo que más necesita tu atención. Pulsa un nombre para abrir ese elemento o **Todo** y el número correspondiente para abrirlos todos, también los que no caben en la fila. Si hay tres o menos, aparecen sin agrupar. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue abierto, para Trabajo y Personal o solo para la opción que hayas filtrado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia con ella lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita tu otra área para avanzar y todos los mensajes de origen están allí, se mueve automáticamente y continúa. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que pulses el botón. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces no aparece ni en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de origen. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas van a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero nunca adónde responde: siempre responde en la conversación original, aunque la hayas movido, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti permite revisarlas de una en una, en el orden de la lista. Muestra cada borrador completo y ofrece **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta aparecen en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En un ordenador, `O` inicia la revisión, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la última acción y Esc detiene la revisión. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** muestra un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que hayas escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto a tus palabras. Pulsa Enter para continuar mientras se reescribe. Cuando el nuevo borrador esté listo, vuelve al final de la revisión y aparece como **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en la revisión: **Responder** permite dar tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas tareas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se añaden a la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en un chat o pulsas una tarea por la noche, las comprobaciones vuelven a ejecutarse con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación inmediatamente.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, pulsa la línea de tu Machine para ver **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03**, en la parte superior, para ver qué leyó la última comprobación y qué resultado tuvo. También aparece **Revisar ahora**.

Ese mismo lugar indica cuándo se ejecuta una comprobación, si ha fallado o si se ha retrasado. Vuelve a pulsarlo para cerrar los detalles, incluso si hay una comprobación en curso. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare siguen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre tus tareas que indica lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «Comprobados 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva queda pendiente hasta un mejor momento, como el resumen de la mañana, indica hasta cuándo: «1 tarea pendiente hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». No aparece ningún motivo si la comprobación solo ha encontrado uno poco concreto. Pulsa un elemento para leerlo y ver lo que se dijo alrededor.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya está en la lista solo aparece una vez. La línea se muestra durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para aportar contexto y detectar promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de solución, nunca se leen ni se muestran. Los correos sobre facturación, el periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, junto a **Posponer**. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, lo indica primero con el nombre y el número de personas, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack en un canal, el canal aparece debajo de **Dónde**. En un chat privado, aparece la persona.

Cuando una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca la conversación como hecha. Si vuelves a abrir la tarea, también vuelve a abrirse la conversación. Un chat permanece en la Bandeja de entrada hasta que marques el chat como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué hay que cambiar: cómo hacer la tarea o, cuando el borrador ya está listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo elimina.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene visible el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…** (**Trabajando en ello…** si es un mensaje del chat de la tarea, que también puede ser una pregunta). **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y aparece un breve motivo.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece junto a los demás botones cuando caben en una línea. En un móvil, aparece a la vista en las tareas listas sin borrador o que te hacen una pregunta; en los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro lugar, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hayas hecho en otro sitio a la tarea: tus propios correos o mensajes de chat a esas personas, o una reunión a la que hayas asistido con ellas, desde las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para hacerlo de otra manera, díselo en el **Chat** de la tarea. Su respuesta menciona solo lo que ha cambiado, como la duración de una pausa y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve de forma periódica](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Se abre sobre la tarea: describe cómo sería un resultado satisfactorio, cuánto tiempo tienes y cuáles son tus límites. Tu Machine hace planes, prepara tareas y hace seguimiento hasta conseguirlo o hasta que lo detengas. Tú sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiar el nombre de la tarea. También puedes pedírselo en el chat, por ejemplo, «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando pasa algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y aparece como nueva. El chat continúa donde se quedó, aunque hayan pasado varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluye. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta registrada, no se convierten en tareas. Si un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente cuando llega esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y hace que Slack los lea. Si un mensaje posterior indica que la tarea ya está hecha, por ejemplo, porque se lo han pedido y ha dicho que sí, se cierra automáticamente. **Deshacer** la recupera durante un día.

Después de pulsar **Hazlo**, el borrador aparece enseguida con el aviso «Comprobando Slack» hasta que termine la comprobación. Ya puedes enviarlo. Si algo cambia en Slack, el borrador se actualiza, a menos que lo hayas editado, abierto para enviarlo o enviado. Si resulta que la tarea ya está hecha, no se cierra: aparece como **Parece hecha**, con el motivo, y tú decides. Un borrador preparado con antelación espera primero a que Slack termine.

Si otra persona ha escrito en la misma conversación después de crear el borrador, **Enviar** lo retiene y muestra «No enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Vuelve a pulsar **Enviar** para enviar el borrador tal como está.

Cuando un mensaje más reciente cambie el plan, por ejemplo, si una fiesta cambia de lugar o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Las que sigan siendo relevantes se ajustan al nuevo plan. Las que ya no requieran ninguna acción pasan a **Hecho / descartado** como «No hace falta». El chat explica el motivo con «Actualizado:» y **Deshacer** las recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica su estado, cuándo vence, cómo se repite, de quién trata, la organización si corresponde, aunque no solo porque alguien trabaje allí, el proyecto, Personal cuando ves todas las tareas y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

En **Detalles** aparecen si la has añadido tú, su área y el ciclo completo de repetición. Mientras The Machine siga trabajando en ella, por ejemplo, «Preparando…» o «Escribiendo 3 mensajes de seguimiento…», un punto pequeño junto a las palabras parpadea suavemente. Se queda quieto si tu dispositivo tiene activada la opción para reducir el movimiento.

Los resúmenes o borradores largos muestran las primeras líneas y terminan con «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, aparecen sus iniciales. Si el logotipo no se lee bien en ese tamaño, como uno blanco sobre fondo transparente o un logotipo ancho con el nombre completo, también aparece la inicial.

A veces, una línea discreta indica qué se desconoce, como «Último contacto hace 12 días por correo; nada desde entonces». Aparece cuando el último contacto es antiguo o no ha recibido respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Una tarea hecha conserva su título y muestra debajo cómo terminó, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat aparece como conversación, con un cuadro para responder; un correo aparece como hilo, con **Responder** debajo. El borrador muestra el logotipo del servicio al que se envía para que veas al instante si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro sitio, como la sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que originó la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, igual que en la app.

Los mensajes de la tarea se marcan como «Esta tarea» y se abren en una vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado por encima y por debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre allí en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores incluidos en la respuesta se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para obtener más información sobre títulos largos de conversaciones, nombres de remitentes y tablas anchas.

Los mensajes se abren de la misma manera desde las búsquedas, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en su encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece nada.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la app original del mensaje, aparece en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa uno para cambiarlo), cómo se repite, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas ocupan poco espacio; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa primero **Mostrar más**. Copiar añade al portapapeles solo el valor, incluidos los saltos de línea.

Una tarea que indique «Esperando a» enlaza con el último mensaje que enviaste a la persona cuya respuesta esperas, por ejemplo: «Correo a Pat · martes».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para cualquier asunto. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según quién sea y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, la próxima vez encontrarás el texto y las opciones tal como los dejaste. Los archivos no se guardan. **Descartar** en el mensaje los elimina.

- **Vence**: escribe una fecha o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu propio idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve de forma periódica. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde viene, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, igual que en el chat. Consulta [Añadir archivos](card-chat.md#add-files). × quita un archivo.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. Los archivos por sí solos bastan: completa la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
