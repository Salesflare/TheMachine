---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiera tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 64217a1b6e2ad938
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat que ya has respondido, una conversación de soporte de la que se ocupa tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece un último paso que confirmaste, como enviar un formulario o resolver un problema, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o no se puede usar sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una nota para una reunión o el resumen diario, una línea que indica que solo tienes que leerla y no hay nada que hacer (**Hecho** la quita).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, empezando por las más recientes, con la hora a la que se completaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, como por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no llevan nota. Usa fuentes del área de la tarea y omite las que sean privadas.

Después de enviar algo, aparece una nota breve que indica adónde ha ido la tarea, por ejemplo: «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Vuelve más tarde hasta el lunes». Si hace falta comprobar tu respuesta, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer el trabajo, como «Lo enviaré el martes», no cierra la tarea. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes buscarla por título o por el destinatario, también en Vuelve más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, aparecen primero las más recientes. La tarea mantiene su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los otros grupos abiertos, primero aparecen las vencidas o las que vencen mañana o antes, y después el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

Justo después de las tareas que vencen pronto aparecen las más importantes, y al final las que van perdiendo sentido. Tu Machine lo decide según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, la cercanía que tienes con esas personas y si esperar empeora la situación o hace que pierda relevancia. No hay nada que configurar ni costes adicionales de IA.

Si tienes [objetivos](dashboard.md) activados, una tarea que ayude a avanzar uno de ellos aparece antes que las demás que no vencen pronto. Debajo verás **Ayuda a:** y el objetivo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras la tarea siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo ya estaba hecho antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que hay un archivo adjunto cuando no lo hay no la cierra.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine lo comprueba con la persona de la dirección que ya tienes, nunca con quien ha escrito el mensaje.

Si una tarea sigue pendiente de otra persona, por ejemplo, de una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece en **Esperando a otros** hasta que llega un mensaje nuevo o la hora del siguiente seguimiento. Para esperar solo su respuesta, pide que no se envíe ningún recordatorio en el chat de la tarea.

Las tareas pendientes de una fecha aparecen en **Vuelve más tarde** e indican cuándo volverán. Si tu Machine prometió comprobar algo, lo hace entonces y te trae el resultado. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que tú hayas respondido con una pregunta: la tarea vuelve la mañana antes de la fecha límite, el mismo día de la fecha límite si es más tarde, o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve para que lo revises y lo envíes. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta el siguiente seguimiento. Si te correspondía responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo prometa hacer el trabajo no la cierra.

Si la tarea consiste en esperar a que otra persona entregue un resultado, como un contrato firmado, en **Detalles** aparece **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra automáticamente, muestra el resultado y aparece **Deshacer**. Si no llega nada cuando toque hacer seguimiento, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y lo explica.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les has enviado, se cierra la tarea pendiente y te lleva a la otra. Aparece **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo que vaya a incluirte, tu Machine lee esa página cuando llega el momento de hacer seguimiento. Si aparece el resultado y no estaba cuando la tarea pasó a estar pendiente, lo comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y no envía nada.

Si el resultado no aparece en la página y aún no ha pasado la fecha límite, vuelve a leerla a la mañana siguiente. En los demás casos, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero después de unos días sin entrar. No hay novedades si no has recibido mensajes nuevos ni has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También las importantes, las que empeoran si esperas, las que has prometido y las que ayudan a avanzar un objetivo, salvo que estén perdiendo sentido. **Descartar todo** marca como innecesarias, tras una confirmación, todas las tareas de Más antiguos, igual que **No hace falta** lo hace de una en una. Aparece **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie haya tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes en otra semana, pasa a Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Si nada requiere tu atención, tu Machine descansa y la lista queda vacía. Cuando comprueba algo, se activa y te lo indica. Si falla una comprobación o se retrasa, aparece una línea que lo explica y debajo está **Revisar ahora**.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Cuando está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como que una pieza se reinicia constantemente, no es de Trabajo ni de Personal y solo aparece en Todo.

La línea de la parte superior de la lista también te permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que cuenta, por ejemplo, **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Púlsala para volver a leerlo. Con **Copiar** puedes pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si se juntan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres. Primero aparece lo que más requiere tu atención. Pulsa un nombre para abrirlo o **Todo**, con el número de elementos, para verlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo del área que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. En **Detalles**, **Proyecto** permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

En **Detalles**, **Área** mueve una tarea a tu otra área. También cambia de área lo que puede leer y enviar. Con **Deshacer** en la nota, la tarea vuelve a su área anterior.

Si una tarea necesita pasar a tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces no aparece ni en Trabajo ni en Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente que te escribe por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde se responde: la respuesta siempre se envía en la conversación original, también después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y continúan con la siguiente. Aparece Deshacer. En el ordenador, `O` la inicia; Intro envía lo que aparece en pantalla; `C` pide cambios; `D` la marca como hecha; `S` la pospone; `N` la marca como innecesaria; `→` la omite; `←` vuelve a una tarea que hayas omitido; `Z` deshace la última acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto con tus palabras. Intro pasa a la siguiente tarea mientras se reescribe el borrador. Cuando está listo, vuelve al final de la secuencia con la marca **Nuevo borrador**.

Si debajo del cuadro aparece una sugerencia de cambio, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en la secuencia: **Responder** te permite dar tu respuesta. Las tareas que aún se están preparando se incorporan en cuanto estén listas. Al final se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones vuelven a funcionar con normalidad hasta que lleves una hora sin usarla. **Revisar ahora** siempre inicia una comprobación de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla y acceder a **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior. Verás qué ha leído la última comprobación y qué ha encontrado, junto con **Revisar ahora**.

En ese mismo lugar también se indica cuándo se ejecuta una comprobación, si ha fallado o si va con retraso. Vuelve a pulsarlo para cerrar los detalles, incluso mientras se ejecuta una comprobación. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare siguen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre las tareas con lo que ha encontrado en todas las fuentes que ha leído, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo está en copia. Un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo ha encontrado un motivo impreciso, el hilo no muestra ninguno. Pulsa uno para leerlo y ver el contexto de la conversación.

Aparecen los 10 primeros resultados. Pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece visible durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus respuestas para entender el contexto y las promesas, pero no las cuenta como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. Los correos sobre la facturación, el periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica dónde se envía un mensaje de chat. Si es un grupo, primero lo indica junto con el nombre y el número de integrantes, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack de un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Cuando una tarea está vinculada a una conversación de correo de la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta marca como hecha la conversación. Si reabres la tarea, también se vuelve a abrir la conversación. Los chats permanecen en la Bandeja de entrada hasta que marcas el chat como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador ya esté listo, qué cambiar en él. Si dejas el texto a medias, estará ahí cuando vuelvas. **Cancelar** lo elimina.

Después de **Guardar cambios**, la tarea se queda donde está y conserva a la vista su borrador actual, atenuado y abierto tal como lo dejaste. Se cierra el cuadro y lo que has pedido aparece debajo de **Aplicando el cambio…** (**Trabajando en ello…** para un mensaje del chat de la tarea, que también puede ser una pregunta). **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y aparece una explicación breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir un cambio.

**Marcar como hecho** indica que el asunto está resuelto. En el ordenador aparece con los demás botones si caben en una línea. En el móvil, siempre está a la vista en las tareas listas que no tienen borrador o que te hacen una pregunta. En las demás, está en la parte superior de **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje para quitarlo o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que has hecho en otro sitio con la tarea: un correo o mensaje de chat que hayas enviado a sus participantes, o una reunión a la que hayas asistido con ellos, desde las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en su **Chat**. La respuesta solo indica qué ha cambiado, como si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve con cierta frecuencia](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Explica cómo es un buen resultado y cuáles son tus límites. Tu Machine planifica, prepara tareas y hace seguimiento hasta conseguirlo o hasta que se lo indiques. Sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica por qué: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre** en **Detalles** para cambiarle el nombre. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre por…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve automáticamente si ocurre algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. Entonces indica cuándo ha vuelto y aparece entre las tareas nuevas. El chat continúa donde lo dejaste, incluso después de varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica. No ocurre con las facturas que se pagan automáticamente, como las de domiciliación bancaria o las de una tarjeta guardada. Si más adelante llega un correo que indica que se ha pagado, como la confirmación del remitente, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con la marca «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba los chats recientes que tienes con las personas involucradas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que el asunto ya está resuelto, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Si otra persona ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo detiene y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje nuevo cambia el plan, como cuando una fiesta cambia de lugar o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo relevante, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con la marca «No hace falta». En el chat aparece «Actualización:» y el motivo. **Deshacer** la devuelve durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y con un aviso de que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas que indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica en qué estado está, cuándo vence, si se repite, quién está involucrado, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal si estás viendo todas las tareas y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

En **Detalles** se indica si la has añadido tú, cuál es su área y cuál es el intervalo completo de repetición. Mientras The Machine sigue trabajando en ella, por ejemplo, «Preparando…» o «Escribiendo 3 seguimientos…», aparece un pequeño punto que parpadea suavemente junto al texto. Si tu dispositivo tiene activada la opción para reducir el movimiento, el punto no se mueve.

Los resúmenes o borradores largos muestran las primeras líneas y terminan con «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, aparecen sus iniciales. Si el logotipo no se puede leer a ese tamaño, por ejemplo, porque es blanco sobre un fondo transparente o porque es una palabra alargada, también se muestran las iniciales.

A veces aparece una línea discreta con información que no se conoce, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece cuando el último mensaje de esa persona es antiguo o no ha tenido respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en vez de adivinar.

Si se menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas hechas conservan el título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Sobre el borrador, una línea tenue indica de qué mensaje procede, junto con el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder como parte de la conversación, con el cuadro de texto, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona ha dicho en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat de Slack, WhatsApp, Telegram, Intercom u otro servicio aparece como una sola conversación, empezando por los mensajes más antiguos: primero los mensajes anteriores al que originó la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea llevan la marca «Esta tarea» y se abren en una vista de chat o en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, la cierra y vuelve a mostrar la tarea.

En un correo o una conversación de WhatsApp, puedes adjuntar archivos con el clip, pegar una captura de pantalla en la respuesta o arrastrar archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados aparecen plegados tras **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como tales, nunca como texto sin formato `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de los remitentes y las tablas anchas.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Llevan la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes instalada.

En **Detalles**, los correos muestran solo lo que no aparece en su encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que mostrar, no aparece esta sección.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o en la app del mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa uno para cambiarlo), si se repite, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas ocupan menos espacio; el mensaje del que proceden aparece en **Detalles**.

Los valores que aparecen en cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa primero **Mostrar más**. Copiar añade solo el valor al portapapeles, incluidos los saltos de línea.

Una tarea que indica «Esperando a» enlaza con tu último mensaje a esa persona, el que está pendiente de respuesta: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, con **+** en el móvil o con `N`) añade una tarea para cualquier asunto. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que corresponde según quién esté involucrado y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras la tarea antes de añadirla, se guardarán el texto y las opciones para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos permanecen en la tarea y The Machine los lee cuando trabaja en ella. También puedes crear una tarea solo con archivos: completará los datos a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
