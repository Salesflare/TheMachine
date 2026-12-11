---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiera tu atención, lista para que des tu visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1ea4d89ae3368946
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, aunque haya muchos mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, muestra el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día. También te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, empezando por lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o no puede usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un resumen para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora de finalización, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen estar terminadas ya se marcan como **Parece hecha**.

Después de enviar, aparece una nota breve que indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lunes». Si una respuesta solo promete hacer el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a ella. La búsqueda permite encontrar tareas por título o por destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, lo más reciente aparece primero. La tarea conserva su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o las que vencen mañana o antes, y luego el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. En caso contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se completó antes de la primera notificación programada, la tarea se cierra y aparece **Deshacer**. La notificación se cancela.

Una tarea que ya hayas gestionado por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que se adjunta un archivo cuando no hay ninguno no la cierra.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a esa persona con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, de una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que respondas con una pregunta: vuelve la mañana anterior a la fecha límite, el mismo día si la fecha límite es más tarde, o a la mañana siguiente si ya ha pasado. También indica de quién sigue pendiente.

Si la tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, en **Detalles** aparece **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando sea el momento de insistir, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo que se acordó en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, y te indica qué ha comprobado. Si hay alguna diferencia, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y te explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta que les has enviado, se cierra la tarea pendiente y te lleva a la otra. Aparece **Deshacer**, así una respuesta solo genera una tarea.

Si el resultado se va a publicar en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine consulta esa página cuando llega el momento de insistir. Si aparece ahí y no aparecía cuando la tarea empezó a esperar, se comprueba de la misma manera antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y la fecha límite aún no ha llegado, tu Machine la consulta una vez más a la mañana siguiente. En caso contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que lo reciente aparezca primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes en otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta un máximo de tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, la línea lo indica y muestra **Revisar ahora**.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, permiten mostrar todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está seleccionado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas. Una alerta sobre tu Machine, como una pieza que se reinicia constantemente, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: si estás en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál es tu último resumen de la mañana o de la tarde y qué incluía, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, estará disponible en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el área que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. Lo que puede leer y desde dónde puede enviar también cambia. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de los que procede están allí, se mueve y continúa automáticamente. En caso contrario, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área a la que pertenece. Hasta entonces, no aparece como Trabajo ni Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un familiar que escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Las tareas que hayas movido o asignado tú siempre se quedan donde las has puesto. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: la respuesta siempre se envía a la conversación original, aunque la tarea se haya movido, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos tareas pendientes o más, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente. Aparece Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Entonces aparece **Reescribiendo…** con tus palabras, y Enter pasa a la siguiente tarea mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final del repaso con la etiqueta **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** permite contestarla. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, día y noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30, para que las tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «En pausa durante la noche. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones siguen como siempre hasta que lleves una hora sin usarla. **Revisar ahora** inicia la comprobación de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla y acceder a **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece en la parte superior de la pantalla en un ordenador. La línea breve solo aparece mientras se realiza una comprobación o cuando ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, se indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo estaba en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo ha encontrado un motivo impreciso, el hilo no muestra ningún motivo. Pulsa un elemento para leerlo y ver el contexto.

Se muestran los primeros 10 elementos. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que te llega a ti. Tus respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de solución, nunca se leen ni aparecen en la lista. Los correos sobre facturación, tu periodo de prueba o una invitación se leen como siempre.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** te permite indicar qué hay que cambiar: cómo hacerlo o, cuando el borrador esté listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador, aparece con los demás botones cuando caben en una línea. En un móvil, está a la vista en una tarea lista sin borrador o en una tarea que te hace una pregunta. En los demás casos, aparece en la parte superior de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro medio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que has hecho por otro medio con la tarea: tu propio correo o mensaje de chat a las personas correspondientes, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No se muestra en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en su **Chat**. La respuesta solo indica qué ha cambiado, como si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnala a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer siguiendo un ritmo](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, puedes indicar el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat de la tarea, por ejemplo, «Cámbiale el nombre a…». Tu título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo ha vuelto y aparece ordenada como nueva. El chat continúa donde se quedó, incluso después de varias semanas.

Una factura que tengas que pagar tú, sea del país que sea, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluye la factura. Las facturas que se pagan automáticamente, como una domiciliación o una tarjeta guardada, no. Cuando un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo era relevante hasta una hora concreta, como una confirmación antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya se ha hecho, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se preparara el borrador, **Enviar** lo retiene y muestra: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal cual.

Cuando un mensaje nuevo cambia el plan, por ejemplo, si una fiesta cambia de lugar o se cancela una reserva, The Machine actualiza las tareas automáticamente. Las que siguen siendo necesarias se ajustan al nuevo plan. Las que ya no necesitan ninguna acción pasan a **Hecho / descartado** como «No hace falta». En su chat aparece «Actualizado:» con el motivo, y **Deshacer** las recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**. También te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, en la parte superior de Tareas aparece un saludo que indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque esa persona trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Si Graph tiene una foto o un logotipo, se muestra junto al nombre o la organización. Si no, aparecen sus iniciales. Los logotipos que no se distinguen bien en pequeño, como un logotipo blanco sobre fondo transparente o un nombre largo, también muestran la inicial.

A veces, una línea discreta indica qué datos se desconocen, como «Último contacto por correo hace 12 días; nada desde entonces». Aparece si hace mucho que no hay noticias de esa persona o si aún no ha respondido. También indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de hacer suposiciones.

Si se menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia cuando cambia la tarea. Una tarea completada conserva el título y muestra debajo cómo terminó, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, junto al logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat que puedes responder directamente, con el campo para escribir, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona ha dicho en otro lugar, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de más antiguo a más reciente: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la etiqueta «Esta tarea» y aparecen abiertos en la vista, el chat y el hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. El resto del hilo de correo aparece plegado encima y debajo del mensaje. **Volver a la tarea**, en el menú **⋮** y con una flecha de retroceso, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan sus imágenes.

Los mensajes también se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparece lo que no se ve en su encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta sección.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o la app del mensaje aparece en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área, que puedes pulsar para cambiarlos, además de tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea completada se muestra de forma resumida; el mensaje de origen aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área correspondiente según quién sea y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se guardan para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu propio idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer siguiendo un ritmo. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado con la tarea, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde viene, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado te permite sacar una foto. Puedes adjuntar hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan con la tarea y The Machine los lee mientras trabaja en ella. No hace falta añadir nada más: puede crear la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
