---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a2eab6dd955c0f8f
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, una acción final que confirmaste, como enviar un formulario o resolver un problema, se ha completado mientras no estabas. Se queda hasta que pulses **Entendido**, como máximo durante un día, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo ejecuta), **Te necesita** (primero necesita que tomes una decisión o respondas; cuando el trabajo no puede continuar o usarse sin algo que solo tú puedes aportar, como un precio, un dato o una elección, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es un informe para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen nada nuevo desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas que no han recibido respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecha hace 5 minutos». Las tareas que parecen estar ya terminadas llevan la marca **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica dónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si la respuesta solo promete que se hará el trabajo, como «Te lo enviaré el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. Una tarea conserva su sitio mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los otros grupos abiertos, primero aparecen las tareas vencidas o las que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 fusionada», pero todavía no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si la marca aparece en un mensaje, la tarea se cierra automáticamente después de un día, con **Deshacer**. En los demás casos, espera a que pulses **Marcar como hecha**.

Las tareas que ya has resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierran automáticamente. Una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Cuando un mensaje proviene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Se muestra a esa persona con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Si una tarea sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si la fecha ya ha pasado. También indica de quién sigue esperando una respuesta.

Si la tarea depende de que otra persona entregue un resultado, como un contrato firmado, en **Detalles** aparece como **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje indique que se ha conseguido el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega a tiempo de hacer un seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en el chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide y te indica qué ha comprobado. Si algo es distinto, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y te indica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta que les has enviado, se cierra la tarea pendiente y enlaza a la otra, con **Deshacer**, para que una respuesta solo genere una tarea.

Si el resultado debe aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de hacer el seguimiento. Si aparece ahí y no estaba cuando la tarea pasó a estar pendiente, se comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y todavía no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. En los demás casos, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea no tiene nada nuevo durante una semana, pasa de Para ti a **Más antiguos**, para que las más recientes aparezcan primero cuando vuelvas después de unos días. Que no haya nada nuevo significa que no hay mensajes nuevos ni actividad tuya, como un mensaje en el chat, una edición o posponerla. Con solo verla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** permite hacerlo de una en una, con **Deshacer**. Si ocurre algo nuevo en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se ha quedado parado y no tiene tareas abiertas puede recibir una tarea con un siguiente paso concreto, como máximo tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación ha fallado o va con retraso, lo indica en la línea y muestra **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. En el móvil y en el ordenador se aplica la misma selección. Cuando está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Las alertas sobre tu Machine, como una parte que se reinicia continuamente, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y qué incluía, como **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Pulsa la fila para volver a leer el resumen y **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal o solo de la categoría que hayas elegido.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. En **Detalles**, **Proyecto** permite cambiar el proyecto o quitar la tarea de él. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

En **Detalles**, **Área** mueve una tarea a la otra categoría. También cambia de categoría lo que puede leer y enviar. **Deshacer** en la nota la devuelve a su categoría anterior.

Si una tarea necesita acceder a la otra categoría para continuar y todos los mensajes relacionados están allí, se mueve y sigue adelante automáticamente. En caso contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Las tareas que añadas sin elegir Trabajo o Personal se mueven automáticamente cuando se determina a qué categoría pertenecen. Hasta entonces, no aparecen en ninguna de las dos y se mantienen privadas.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita leer otros mensajes de la otra categoría, lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de tus otras empresas se asigna a las tareas de la empresa correspondiente. Las tareas sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, son Personales desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) de trabajo, se considera Trabajo desde el principio.

Las tareas que hayas movido o asignado tú siempre se quedan donde las pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero no dónde se responde: la respuesta siempre se envía al lugar de la conversación, incluso después de moverla, a menos que elijas otra forma.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho marca la tarea como terminada y pasa a la siguiente, con Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** muestra un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** con tus indicaciones. Puedes pulsar Enter para continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final del repaso con la marca **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** permite dar tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que todavía se están preparando.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes inmediatamente. Si no hay tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si hay tareas abiertas, aparece arriba en el ordenador. Solo se muestra una línea breve mientras se ejecuta una comprobación o si ha fallado o va con retraso. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes que ha leído, como «Se han revisado 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo informa de esa comprobación: las tareas que ya estaban en la lista siguen pendientes. Si una tarea nueva espera a un momento más adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estaba en copia. Responde un compañero» o «La reunión ya está programada para el jueves». No se indica ningún motivo si la comprobación solo ha obtenido uno poco concreto. Pulsa un elemento para leerlo y ver qué se dijo en la conversación.

Se muestran los 10 primeros resultados. Pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para dar contexto y registrar promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran en la lista. Los correos sobre facturación, tu periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué se puede cambiar: cómo hacerlo o, cuando ya hay un borrador, qué modificar. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecha** indica que ya está resuelta. En un ordenador, aparece junto a los otros botones cuando caben en una línea. En el móvil, se ve en las tareas preparadas sin borrador y en las que te hacen una pregunta. En los demás casos, está arriba, dentro de **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro lado, como respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de **Marcar como hecha**, tu Machine vincula a la tarea lo que hayas hecho por otro lado: tu propio correo o mensaje de chat dirigido a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Se incluye en tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para hacerlo de otra manera, díselo en el **Chat** de la tarea. La respuesta indica solo lo que ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no se ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre** en **Detalles** para cambiarlo, o pídelo en el chat de la tarea, por ejemplo: «Cámbiale el nombre a…». El título que pongas se mantiene.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de la otra persona, pero no cuando respondes tú. La tarea indica cuándo ha vuelto y aparece entre las más recientes. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que figuran en la factura. No ocurre con las facturas que se pagan automáticamente, como un cargo directo o una tarjeta guardada. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Las tareas que solo son necesarias hasta una hora determinada, como confirmar algo antes de una reunión, se cierran automáticamente cuando llega esa hora. Pasan a **Hecho / descartado** como «Ya no hace falta». **Deshacer** las recupera durante un día.

Antes de marcar como preparada una respuesta o una tarea para otra persona, tu Machine comprueba los chats recientes que tienes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que la tarea ya está hecha, por ejemplo, porque alguien la pidió y recibió un sí, se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se preparara el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje más reciente cambia el plan, por ejemplo, si una fiesta se traslada a otro lugar o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» con el motivo y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién se trata, la organización si corresponde (no solo porque esa persona trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si aparece en Graph, y sus iniciales en caso contrario. Si un logotipo no se puede leer bien en ese tamaño, por ejemplo, si es blanco sobre fondo transparente o un logotipo alargado, también se muestran las iniciales.

A veces aparece una línea discreta que indica qué no se sabe, como «Último contacto hace 12 días por correo. Sin novedades desde entonces». Aparece si el último contacto es antiguo o no ha recibido respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa **Conectar** junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia cuando eso cambia. Las tareas terminadas conservan su título y muestran debajo cómo se han completado, como «Hecha: Sam la firmó el martes».

Encima del borrador, una línea discreta indica de qué mensaje procede, junto al logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: los chats se abren como conversaciones a las que puedes responder, con el cuadro para escribir, y los correos, como un hilo con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de más antiguo a más reciente: primero los mensajes anteriores al que trata la tarea y después las respuestas. En WhatsApp, Telegram y Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y aparecen resaltados en la vista, el chat y el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, marcado con una flecha hacia atrás en el menú **⋮**, cierra la conversación y muestra la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada** en el menú **⋮** la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes antiguos que cita aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto `<mailto:…>` sin formato.

Puedes leer y desplazarte por un correo mientras se cargan sus imágenes.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

En **Detalles** de un correo solo aparece la información que no está en el encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta sección.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de iniciar el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está disponible en el menú **⋮**.

En **Detalles** aparecen el nombre, el proyecto, la categoría (pulsa cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas aparecen de forma resumida. El mensaje original está en **Detalles**.

Las tareas que esperan una respuesta enlazan tu último mensaje a la otra persona con el mensaje que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) sirve para añadir una tarea sobre cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna a la categoría que corresponda según quién sea y de qué trate. También encuentra el correo al que da seguimiento, incluso si es antiguo.

Si cierras la tarea antes de añadirla, el texto y las opciones se conservan para la próxima vez, pero no los archivos. Pulsa **Descartar** en el mensaje para eliminarlos.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu propio idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas con la tarea, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica su origen, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, puedes hacer una foto con la cámara que aparece al lado. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan con la tarea y The Machine los lee cuando trabaja en ella. Puedes añadir solo archivos: completa la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Pulsa una para verla a tamaño completo.
