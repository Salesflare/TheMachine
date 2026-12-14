---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesite tu atención, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 07e7d10b3661a35d
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

## Dónde están las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también se muestra en tu móvil.
- **Para ti**: todo lo que espera por ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, una línea bajo el título lo explica), **Preparando…** (tu Machine está trabajando en ello) o, para la preparación de una reunión o el resumen diario, una línea indica que solo hay que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le toca a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora en que se terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen marcadas como **Parece hecha**.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si la respuesta solo promete hacer el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a ella. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que ya ha vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las tareas más recientes. Una tarea no cambia de sitio mientras tu Machine la prepara ni cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y luego el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, la relación que tienes con esas personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no supone ningún coste adicional de IA.

Si tienes [objetivos](dashboard.md) activados, las tareas que hacen avanzar alguno de tus objetivos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Si la tarea sigue abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecha**.

Si un mensaje indica que el trabajo se terminó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra automáticamente. Si una respuesta dice que se ha adjuntado un archivo cuando no es así, la tarea no se cierra.

Cuando un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Si una tarea sigue esperando a otra persona, por ejemplo, una revisión o una respuesta, indica ese paso con **Esperando a:**. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas hecho una pregunta: vuelve a aparecer la mañana antes de la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Cuando una tarea depende de un resultado que entregará otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra automáticamente con el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo no coincide, no se esperó a que dieras el visto bueno o aún está pendiente tu parte del intercambio, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les enviaste, se cierra la tarea que esperaba y enlaza a la otra, con **Deshacer**, para que una respuesta genere una sola tarea.

Si el resultado aparecerá en una página web pública que se menciona en los mensajes, como un artículo donde aparecerá tu nombre, tu Machine consulta esa página cuando toca insistir. Si aparece allí y no aparecía cuando la tarea empezó a esperar, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y la fecha límite aún no ha llegado, vuelve a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea lleva una semana sin novedades, pasa de Para ti a **Más antiguos**, para que las tareas recientes aparezcan primero después de unos días de ausencia. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en ella, como enviar un mensaje por chat, editarla o posponerla. El simple hecho de mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que prometiste y las que ayudan a alcanzar un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** permite hacerlo de una en una, con **Deshacer**. Si hay alguna novedad en una tarea, vuelve a Para ti.

Si nadie ha tocado una tarea durante una semana, aparece una vez la pregunta **¿Aún hace falta?**. **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes en otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la aplicación y en el resumen de la mañana. Si la abres, envías un mensaje por chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un único siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine se queda tranquila y la lista aparece vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, la línea lo indica y aparece **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. En el móvil y el ordenador se mantiene la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Las alertas sobre tu Machine, como una pieza que se reinicia sin parar, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: si está activado **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el título de tu último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leerlo y usar **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, estará disponible en todos tus dispositivos hasta el siguiente resumen.

Si no hay ningún resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto en Trabajo como en Personal, o solo en la opción que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia el área desde la que puede leer y enviar mensajes. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita estar en la otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. De lo contrario, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces, no aparece como Trabajo ni Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otras empresas tuyas va a las tareas de esas empresas, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es Trabajo desde el principio.

Las tareas que hayas movido o colocado tú siempre se quedan donde las hayas puesto. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero nunca dónde responde: la respuesta siempre se envía donde está la conversación, también después de moverla, salvo que elijas otra opción.

Las tareas personales de este tipo siguen respondiendo desde la dirección del trabajo a la que llegó el correo y nunca aparecen en un Fleet de trabajo ni en Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las va mostrando de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

**Hecho** marca la tarea como terminada y pasa a la siguiente, con Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el proceso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus palabras. Puedes pulsar Enter para pasar a la siguiente mientras se reescribe. Cuando el nuevo borrador esté listo, aparecerá al final de la ronda, marcado como **Nuevo borrador**.

Si debajo del cuadro se sugiere una edición, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en la ronda: **Responder** permite contestar. Las tareas que aún se están preparando se añaden en cuanto están listas. Al terminar, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, día y noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando haya 40 pendientes o cuando el mensaje más antiguo de una persona lleve 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, dentro de la hora siguiente.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la aplicación, escribes en un chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba todo al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones dentro de Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se ejecuta una comprobación o si alguna ha fallado o se ha retrasado. También puedes preguntarle por chat.

LinkedIn, X y Salesflare siguen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva espera al momento adecuado, como el resumen de la mañana, se indica hasta cuándo: «1 tarea retenida hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo está en copia, responde otra persona del equipo» o «La reunión ya está programada para el jueves». Si la comprobación solo ha dado un motivo poco claro, el hilo no muestra ninguno. Pulsa uno para leerlo y ver el contexto de la conversación.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. Un número junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante las 12 horas posteriores a la comprobación.

Solo cuenta el correo que te llega. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran en la lista. Los mensajes sobre facturación, tu periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, junto con **Posponer**. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

Si una tarea está vinculada a una conversación de la [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Marcar como terminada la última tarea abierta también marca la conversación como terminada. Si vuelves a abrir la tarea o cancelas su aplazamiento, la conversación vuelve a aparecer.

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador esté listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

En algunos borradores preparados puede aparecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecha** significa que ya está resuelta. En un ordenador, aparece junto a los demás botones cuando caben en la misma línea. En el móvil, se ve directamente en las tareas listas sin borrador y en las que te hacen una pregunta. En los demás casos, aparece al principio del menú **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has hecho en otro sitio, por ejemplo, respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de **Marcar como hecha**, tu Machine vincula lo que hayas hecho en otro sitio con la tarea: tu propio correo o mensaje de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No lo muestra en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo indica.

En **…**:

- **Pasar…**: asígnasela a alguien del equipo, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarle el nombre. También puedes pedírselo en su chat, por ejemplo: «Cámbiale el nombre a…». El título que elijas se conserva.

**Reabrir** vuelve a mostrar una tarea cerrada. También vuelve a aparecer automáticamente cuando pasa algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió a aparecer y se ordena como una tarea nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que aún tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica la factura. No se incluyen las facturas que se pagan automáticamente, como los recibos domiciliados o los pagos con tarjeta guardada. Cuando un correo posterior indique que está pagada, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine revisa tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo pidieron y respondió que sí, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Si otra persona escribe en la misma conversación después de que se haya preparado el borrador, **Enviar** lo detiene: «No enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** de nuevo para enviar el borrador tal cual.

Si un mensaje más reciente cambia el plan, por ejemplo, si una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En su chat aparece «Actualizada:» junto con el motivo, y **Deshacer** la devuelve durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te indica que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, un mensaje en la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde (nunca solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene alguno, y sus iniciales si no. Si un logotipo no se distingue bien en pequeño, por ejemplo, porque es blanco sobre fondo transparente o es una marca denominativa ancha, se muestran las iniciales.

A veces, una línea discreta indica qué datos se desconocen, como «Último contacto hace 12 días por correo; no ha habido nada más». Aparece cuando el último contacto es antiguo o no tuvo respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas terminadas conservan su título y muestran debajo cómo acabaron, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder directamente, con el cuadro para escribir, o un correo con su hilo y **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro sitio, como la sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una conversación, en orden cronológico: primero los mensajes anteriores al que trata la tarea y luego las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la aplicación.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, marcado con una flecha hacia atrás en el menú **⋮**, cierra la conversación y vuelve a mostrar la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la aplicación de Gmail si la tienes instalada.

En **Detalles** de un correo solo aparece la información que no está en el encabezado, como las direcciones completas en Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece ninguna.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la aplicación correspondiente al mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto, el área (pulsa cualquiera para cambiarlo), la última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas ocupan menos espacio; el mensaje del que proceden aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza el último mensaje que les enviaste, el que estás esperando que respondan: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para lo que quieras. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que corresponda según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se conservan para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado: un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. En cada resultado se indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura o arrastra archivos al formulario. En el móvil, la cámara que hay al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). × quita un archivo.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. No hace falta añadir nada más: puede crear la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
