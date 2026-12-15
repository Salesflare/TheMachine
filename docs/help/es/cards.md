---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 3e651ce2a1df592a
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, por muchos mensajes que incluya.

Un chat al que ya has respondido, una conversación de asistencia que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece un último paso que confirmaste, como enviar un formulario o resolver un problema, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo pone en marcha), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un informe para una reunión o el resumen diario, indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, primero las más recientes, junto con la hora a la que terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas se marcan como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, como por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen ninguna nota. Usa fuentes del área de la tarea y deja fuera las que se mantienen privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lunes». Si la respuesta solo promete que se hará el trabajo, como «Lo enviaré el martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que ya ha vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. La tarea mantiene su posición mientras tu Machine la prepara y cuando se completa. Solo cambia su marca. En los demás grupos abiertos, primero aparecen las que ya han vencido o vencen mañana o antes y luego el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

Después de las tareas que vencen pronto aparecen las más importantes. Las que van perdiendo sentido quedan al final. Tu Machine lo decide según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, lo cercana que es tu relación con esas personas y si esperar empeora la situación o hace que deje de ser relevante. No tienes que configurar nada y no supone ningún coste adicional de IA.

Con los [objetivos](dashboard.md) activados, una tarea que ayude a avanzar uno de ellos aparece antes que las demás que no vencen pronto. Debajo verás **Ayuda a:** y el objetivo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que ya está terminada, se cierra automáticamente al cabo de un día y puedes pulsar **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se terminó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y la notificación se cancela.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si el mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example para sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba si el mensaje es auténtico con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica el paso con **Esperando a:**. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive.

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. Indica quién tiene que responder y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior está en **Detalles**.

Cuando la tarea consiste en esperar un resultado que otra persona tiene que entregarte, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea. Se queda en **Esperando a otros** hasta que un mensaje indique que ha llegado el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega cuando toca hacer el seguimiento, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar qué cuenta como hecho, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo que se acordó en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, han omitido tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta que les has enviado, se cierra la tarea que estaba pendiente y enlaza con la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado debe aparecer en una página web pública que se menciona en los mensajes, como un artículo donde aparecerás, tu Machine consulta esa página cuando llega el momento de hacer el seguimiento. Si aparece y no estaba cuando la tarea empezó a estar pendiente, lo comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y no envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, la consulta una vez más a la mañana siguiente. En caso contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea lleva una semana sin novedades, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir un mensaje en el chat, editarla o posponerla. Echarle un vistazo no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También las importantes, las que empeoran con la espera, las que has prometido y las que ayudan a alcanzar un objetivo, a menos que estén perdiendo sentido. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si una tarea recibe novedades, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la aplicación y en el resumen de la mañana. Al abrirla, escribir un mensaje en el chat, editarla, posponerla o recibir un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto. Como máximo, tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, la línea lo indica y muestra **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si tienes activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Los avisos sobre tu Machine, como una pieza que se reinicia constantemente, no son ni de Trabajo ni de Personal, y solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Pulsa la fila para volver a leer el resumen y usa **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si se juntan más de tres elementos adicionales ahí arriba, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero el que más necesita tu atención. Pulsa un nombre para abrirlo o **Todo** con el número para abrirlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para la opción que hayas filtrado.

Una tarea de un proyecto muestra el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiar el proyecto o quitar la tarea del proyecto. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. Se mueve con ella aquello que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de origen están allí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que lo pulses. Una tarea que has añadido sin elegir Trabajo ni Personal se mueve automáticamente cuando encuentra su área. Hasta entonces no pertenece a Trabajo ni a Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón del trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la has puesto. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca desde dónde responde. La respuesta siempre se envía en la conversación de origen, también después de moverla, a menos que elijas otra opción.

Si una tarea es Personal, pero su correo llegó a tu dirección del trabajo, seguirá respondiendo desde esa dirección y nunca aparecerá en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te las muestra de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente, con Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El botón indica cuánto tiempo llevará al ritmo que elijas, como «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que escribas y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** con tus palabras. Al pulsar Intro, pasas a la siguiente mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final de la sesión, marcado como **Nuevo borrador**.

Si debajo del cuadro se sugiere un cambio, púlsalo para pedirlo directamente.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** permite contestarla. Las tareas que aún se están preparando se añaden cuando estén listas. Al final se cuentan las tareas enviadas o cerradas y las que siguen en preparación.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes cuando haya 40 pendientes o cuando el mensaje más antiguo de una persona lleve 15 minutos esperando. Los boletines, las notificaciones y los recibos se procesan en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, la comprobación indica «Pausada durante la noche. Se pondrá al día a las 06:30». Si por la noche haces clic, escribes, te desplazas por la aplicación, escribes en el chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que pase una hora sin que estés. **Revisar ahora** siempre inicia una comprobación al instante.

**Revisar ahora** lee todas las fuentes al instante. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla y acceder a **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior para ver qué leyó la última comprobación y qué encontró, con **Revisar ahora**. Ahí también se indica cuándo se inicia una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes que ha leído, como «Comprobados 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo informa de esa comprobación: las tareas que ya estaban en la lista siguen igual. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su servicio: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva que ha generado o por qué no hacía falta ninguna, como «Solo en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo dio un motivo impreciso, el hilo no muestra ningún motivo. Pulsa uno para leerlo junto con los mensajes de alrededor.

Se muestran los primeros 10. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus respuestas para tener contexto y detectar promesas, pero no las cuenta como correo nuevo. Nunca lee ni muestra los correos que te envía tu Machine, como el resumen de la mañana o un aviso de reparación. El correo sobre facturación, tu prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica dónde se envía un mensaje de chat. Si es un grupo, lo indica primero, con el nombre y el número de integrantes, como «Grupo de WhatsApp · Equipo · 5 personas». Un hilo de Slack en un canal muestra el canal en **Dónde**. Un chat privado muestra a la persona.

Si una tarea está vinculada a una conversación de [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Al marcar como hecha la última tarea abierta, la conversación también se marca como hecha. Si vuelves a abrir o dejas de posponer la tarea, la conversación vuelve a aparecer.

**Pedir cambios** indica qué hay que cambiar: cómo hacerlo o, cuando haya un borrador listo, qué cambiar en él. Si dejas el texto a medias, lo encontrarás al volver. **Cancelar** lo descarta.

Después de pulsar **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. Lo que has pedido aparece debajo de **Aplicando el cambio…**, en el cuadro donde lo escribiste. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, el borrador anterior se conserva y aparece un motivo breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir cambios.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece junto a los demás botones cuando caben en una sola línea. En el móvil, está a la vista en las tareas listas sin borrador o en las que te hacen una pregunta. En los demás casos, aparece en la parte superior de **…**. La tarea desaparece de la lista al instante y el mensaje muestra **Deshacer**. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otra parte, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: los correos o mensajes de chat que hayas enviado a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas del área de Trabajo o Personal correspondiente. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, explícaselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, por ejemplo, cuánto se ha pospuesto. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md) o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer periódicamente](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como recibir un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo ha vuelto y aparece como nueva. El chat continúa donde lo dejaste, aunque hayan pasado varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas con pago automático, como una domiciliación o una tarjeta guardada, no se convierten en tareas. Cuando un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine revisa tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se preparara el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se ha trasladado a otro local o se ha cancelado una reserva, The Machine actualiza tus tareas automáticamente. Las tareas que sigan siendo necesarias se adaptan al nuevo plan. Las que ya no requieran ninguna acción pasan a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» con el motivo, y **Deshacer** las recupera durante un día.

En tus primeras tareas, aparece una sugerencia breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. La sugerencia desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te dice quién lleva más tiempo esperando una respuesta tuya. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica a quién afecta, la organización si corresponde, pero no solo porque alguien trabaje allí, el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en el Graph.

Los nombres y las organizaciones muestran su foto o logotipo si aparece en el Graph y, si no, sus iniciales. Si un logotipo no se distingue a ese tamaño, por ejemplo, si es blanco sobre un fondo transparente o un logotipo horizontal con el nombre, también se muestran las iniciales.

A veces, una línea discreta indica qué información se desconoce, como «Último contacto hace 12 días por correo. No ha habido nada más». Aparece cuando el último mensaje es antiguo o no ha recibido respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en lugar de hacer suposiciones.

Si se menciona un canal que no está conectado, pulsa Conectar junto a él para abrir la conexión.

El título indica lo que hay que hacer y solo cambia si cambia la tarea. Una tarea hecha conserva el título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Púlsala para abrir esa conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder directamente, con el cuadro para escribir, o un correo como hilo con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otra parte, como la sugerencia de un compañero en Slack, una línea lo indica, como «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye al borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, en orden cronológico: primero los mensajes anteriores al que trata la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la aplicación.

Los mensajes relacionados con la tarea se marcan como «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, identificado por una flecha hacia atrás en el menú **⋮**, cierra la conversación y muestra la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para obtener información sobre títulos largos de conversaciones, nombres de remitentes y tablas anchas.

Los mensajes se abren igual desde la búsqueda, el Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la aplicación Gmail si la tienes instalada.

**Detalles** de un correo muestra solo la información que no aparece en el encabezado, como las direcciones completas en Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia aplicación está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área. Pulsa cualquiera para cambiarlo. También muestra tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea hecha se mantiene resumida. El mensaje de origen aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza el último mensaje que les has enviado, aquel cuya respuesta esperas: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea**, debajo de **Buscar** en un ordenador, **+** en un móvil o `N`, crea una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según a quién se refiere y de qué trata. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, encontrarás el texto y las opciones la próxima vez. Los archivos no se guardan. **Descartar** los quita del mensaje.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado muestra de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan con la tarea y The Machine los lee cuando trabaja en ella. Los archivos por sí solos bastan: puede completar la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
