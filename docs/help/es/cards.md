---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 175705e6ca77ddb6
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque incluya muchos mensajes.

## Dónde están las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba del todo, muestra un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también aparece en tu móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo ejecuta), **Te necesita** (antes necesita que decidas o respondas; si el trabajo no puede continuar o no se puede usar sin algo que solo tú tienes, como un precio, un dato o una decisión, una línea bajo el título lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de una reunión o del resumen diario, indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas finalizadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas llevan la marca **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, como por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no llevan nota. Usa fuentes de la misma área de la tarea y omite las que se mantienen privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Si la respuesta solo promete que se hará el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. Busca tareas por título o por destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. Una tarea mantiene su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparece lo vencido o lo que vence mañana o antes, y después el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto, aparecen las tareas más importantes. Al final van las que pierden relevancia. Tu Machine lo determina según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, lo cerca que estás de las personas y si esperar empeora la situación o hace que la tarea pierda relevancia. No tienes que configurar nada y no supone ningún coste adicional de IA.

Con los [objetivos](dashboard.md) activados, una tarea que ayude a avanzar uno de tus objetivos aparece antes que las demás que no vencen pronto. Debajo indica **Ayuda a:** y el objetivo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo ha terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que ya está hecha, se cierra sola al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se hizo antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra sola. Si una respuesta dice que se adjunta un archivo, pero no hay ninguno, la tarea no se cierra.

Si un mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «No es Sam Lee». Muestra a esa persona con su dirección real, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, de una revisión o una respuesta, indica **Esperando a:** ese paso. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas hecho una pregunta: vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Si la tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ha llegado el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada antes de la hora de hacer el seguimiento, vuelve con **Escribe un recordatorio breve** en su chat. Para cambiar lo que cuenta como hecho, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo es distinto, no han esperado a que dieras el visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y lo explica.

Si la respuesta ya está en otra tarea, por ejemplo, una respuesta a un mensaje que enviaste, se cierra la tarea pendiente y te lleva a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo que te incluirá, tu Machine consulta esa página cuando toca hacer el seguimiento. Si aparece el resultado y no aparecía cuando la tarea quedó pendiente, lo comprueba de la misma manera antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y la fecha límite aún no ha llegado, vuelve a consultarla a la mañana siguiente. Si no, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea no tiene novedades en una semana, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo y no has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Con solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede recibir una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba, se activa y te lo indica. Si una comprobación ha fallado o lleva retraso, aparece una línea que lo explica, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. Tu móvil y tu ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a la vista completa. Una alerta sobre tu propia Machine, como una parte que se reinicia continuamente, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite pasar directamente a la otra vista: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y cuántas tareas incluía, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue abierto, para Trabajo y Personal o solo para la vista que hayas seleccionado.

Una tarea de un proyecto muestra el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia lo que puede leer y desde dónde puede enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de los que procede están allí, se mueve sola y continúa. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve sola cuando descubre dónde corresponde. Hasta entonces, no pertenece a Trabajo ni a Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otra de tus empresas va a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como el de un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) de trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca adónde responde: la respuesta siempre se envía a la conversación original, también después de moverla, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te las muestra una a una, en el orden de la lista, con el borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como completada y pasa a la siguiente, con Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `→` la omite y Esc detiene el proceso. El encabezado indica cuánto se tarda a tu ritmo, como «unos 2 min».

**Pedir cambios** muestra un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** y tus palabras. Enter pasa a la siguiente mientras se reescribe. Cuando el borrador nuevo está listo, vuelve al final del repaso con la marca **Nuevo borrador**.

Si aparece una edición sugerida debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen durante el repaso: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuentan las que se han enviado o cerrado y las que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, dentro de una hora.

Por la noche, desde las 00:00 hasta las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche; se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en un chat o pulsas una tarea, las comprobaciones se ejecutan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba las fuentes al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba del todo en un ordenador. Una línea breve solo aparece mientras se ejecuta una comprobación o si ha fallado o lleva retraso. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes consultadas, como «Se han comprobado 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en la lista siguen igual. Si una tarea nueva espera al mejor momento, como el resumen de la mañana, indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo en copia, responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo poco claro, el hilo no indica ninguno. Pulsa uno para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que te envía The Machine, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran. El correo sobre la facturación, la prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

Si una tarea está vinculada a una conversación de la [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Marcar como hecha la última tarea abierta también marca la conversación como hecha. Reabrir o dejar de posponer la tarea hace que vuelva la conversación.

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador está listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

Un borrador preparado puede incluir **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** significa que ya está resuelta. En un ordenador aparece junto a los demás botones cuando caben en una línea. En un móvil está a la vista si la tarea está lista y no tiene borrador, o si te hace una pregunta. Si no, aparece en la parte superior de **…**. La tarea sale de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack, o en una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula con la tarea lo que hayas hecho fuera: el correo o mensaje de chat que hayas enviado a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No lo muestra en la tarea. Forma parte de tu [exportación de conocimiento](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres que se haga de otra manera, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, como el aplazamiento y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve con cierta frecuencia](recurring.md).
- **No hace falta**: la quita. Si quieres, indica por qué: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat de la tarea, por ejemplo: «Cámbiale el nombre a…». Tu título se conserva.

**Reabrir** devuelve una tarea cerrada. También vuelve sola cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. Entonces indica cuándo ha vuelto y aparece como nueva en la lista. El chat continúa donde lo dejaste, incluso después de varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluya. No ocurre con las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada. Si un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la devuelve durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola al llegar esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba los chats recientes que has tenido con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya se ha hecho, por ejemplo, si se lo han pedido y ha dicho que sí, la tarea se cierra sola. **Deshacer** la devuelve durante un día.

Si alguien ha escrito en la misma conversación después de que se preparara el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal cual.

Si un mensaje nuevo cambia el plan, por ejemplo, si una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas. Las que aún tengan sentido siguen el nuevo plan. Las que ya no tengan nada pendiente pasan a **Hecho / descartado** como «No hace falta». Su chat indica «Actualizado:» y explica el motivo. **Deshacer** las devuelve durante un día.

En tus primeras tareas aparece una sugerencia breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. La sugerencia desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Primero se prepara esa respuesta para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde, el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, muestran sus iniciales. Si un logotipo no se entiende a ese tamaño, por ejemplo, si es blanco sobre fondo transparente o un logotipo alargado con el nombre completo, también se muestran las iniciales.

A veces aparece una línea discreta que indica qué no se sabe, como «Último contacto hace 12 días por correo; no ha habido nada desde entonces». Aparece si el último contacto es antiguo o no tiene respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en lugar de adivinar.

Si menciona un canal que no está conectado, pulsa Conectar a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea hecha conserva su título e indica debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede y muestra el logotipo del servicio. Púlsala para abrir esa conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder desde el propio chat, con el cuadro para escribir; un correo se abre como hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que ha dicho alguien en otro sitio, como la sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Púlsala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una conversación, de más antiguo a más reciente: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, igual que en la app.

Los mensajes relacionados con la tarea llevan la marca «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. El resto del hilo de correo aparece plegado encima y debajo del mensaje. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores que cita se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber más sobre los títulos largos de conversación, los nombres de remitente y las tablas anchas.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Llevan la marca «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android se abre en la app Gmail si la tienes.

**Detalles** de un correo solo muestra la información que no aparece en su encabezado, como las direcciones completas en Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la app del mensaje, está en el menú **⋮**.

**Detalles** muestra su nombre, proyecto y área (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea hecha se muestra de forma resumida; el mensaje del que procede está en **Detalles**.

Una tarea con «Esperando a» enlaza tu último mensaje a esa persona, cuya respuesta esperas: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para cualquier cosa. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que corresponda según de quién y de qué trate. También encuentra el correo del que hace seguimiento, aunque sea antiguo.

Si cierras el mensaje antes de añadir la tarea, tu texto y tus selecciones estarán ahí la próxima vez. Los archivos no se conservan. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 de nov.», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram u otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado te permite hacer una foto. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. También puedes adjuntar solo archivos: rellena la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
