---
title: Tareas
area: cards
summary: Una tarea por cada cosa que requiere tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2a58ce1b061025be
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, por muchos mensajes que incluya.

## Dónde están las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba del todo, aparece el último paso que confirmaste, como un formulario o una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo durante un día. También recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; cuando el trabajo no puede continuar o usarse sin algo que solo tienes tú, como un precio, un dato o una elección, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de la información para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas finalizadas, de la más reciente a la más antigua, con la hora a la que terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas aparecen marcadas como **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica dónde ha ido a parar la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lunes». Si una respuesta solo promete que se hará el trabajo, como «Lo enviaré el martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. Puedes buscar una tarea por su título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego las tareas de seguimiento de un tablero y, por último, el resto. Dentro de cada grupo, aparecen primero las más recientes. Una tarea conserva su sitio mientras tu Machine la prepara y cuando termina: solo cambia su marca. En los demás grupos abiertos, aparecen primero las tareas vencidas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Si tienes activados los [objetivos](dashboard.md), las tareas que hagan avanzar uno de ellos aparecen antes que las demás que no venzan pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que está terminada, se cierra automáticamente al cabo de un día, con **Deshacer**. Si no, espera a que marques **Marcar como hecho**.

Si un mensaje indica que el trabajo se hizo antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, con una respuesta en Gmail o Slack, también se cierra automáticamente. Si una respuesta dice que se adjunta un archivo y no es así, la tarea no se cierra.

Si un mensaje procede de una dirección que se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine consulta el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que respondas con una pregunta: vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde y cae hoy, o a la mañana siguiente cuando ya haya pasado. También indica de quién sigue dependiendo.

Si una tarea depende de un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no la cierra: queda en **Esperando a otros** hasta que un mensaje indique que el resultado ha llegado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toca insistir, la tarea vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar lo que cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si hay alguna diferencia, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta ya está en otra tarea, como una respuesta a otra persona, se cierra la tarea pendiente y se enlaza con la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado debe aparecer en una página web pública que se menciona en los mensajes, como un artículo que te nombre, tu Machine consulta la página cuando llega el momento de insistir. Si aparece ahí y no aparecía cuando la tarea empezó a estar pendiente, también comprueba ese resultado antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y todavía no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. En caso contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se pudo abrir» y la página en el chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que las tareas recientes aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Abrirla sin más no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. **Descartar todo** marca todas las tareas de Más antiguos como innecesarias después de pedirte confirmación. **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que lleve un tiempo sin actividad y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto. Como máximo, tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y muestra una lista vacía. Mientras comprueba tus fuentes, se activa y te lo indica. Si falla una comprobación o se retrasa, la línea lo explica y muestra **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activada la vista Trabajo o Personal, **Mostrar todo** vuelve a la lista completa. Las alertas sobre tu Machine, como una parte que se reinicia una y otra vez, no son de Trabajo ni Personales y solo aparecen en Todo.

La línea de la parte superior de la lista también te lleva directamente a la otra vista: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, estará disponible en todos tus dispositivos hasta el siguiente resumen.

Si no hay ningún resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la categoría que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Tócalo para abrirlo. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También se mueve lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su lugar.

Si una tarea necesita pasar a tu otra área para continuar y todos los mensajes relacionados están allí, se mueve y continúa automáticamente. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que lo toques. Una tarea que añadas sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra su lugar. Hasta entonces, no pertenece a Trabajo ni a Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otras empresas tuyas van a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un mensaje de un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero nunca dónde responde: la respuesta siempre va a la conversación original, también después de mover la tarea, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas una a una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

**Hecho** la marca como terminada y pasa a la siguiente, con Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que escribas y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus palabras. Puedes pulsar Enter para pasar a la siguiente mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final de la sesión, marcado como **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en la sesión: **Responder** te permite contestar. Las tareas que todavía se están preparando se añaden cuando están listas. Al final, se cuenta lo que se ha enviado o cerrado y lo que sigue preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «Pausadas durante la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea durante la noche, las comprobaciones se reanudan como de costumbre hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba tus fuentes al instante.

**Revisar ahora** lee todas las fuentes al instante. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba del todo en el ordenador. Solo se muestra una línea breve mientras se ejecuta una comprobación o cuando ha fallado o se ha retrasado. También puedes preguntarle por el chat.

LinkedIn, X y Salesflare siguen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, se indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear ninguna, como «Solo estás en copia. Un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo ha encontrado un motivo impreciso, el hilo no muestra ninguno. Toca uno para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros. Toca debajo para ver el resto. Un número junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para tener en cuenta el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que te envía The Machine, como el resumen de la mañana o un aviso de una corrección, nunca se leen ni se muestran en la lista. Los correos sobre facturación, tu periodo de prueba o una invitación se leen como de costumbre.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

Si una tarea está vinculada a una conversación de la [Bandeja de entrada](inbox.md), al posponerla también se pospone la conversación. Al marcar como terminada la última tarea abierta, la conversación también se marca como terminada. Si vuelves a abrir la tarea o dejas de posponerla, la conversación vuelve a aparecer.

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué quieres cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador, aparece junto a los demás botones cuando caben en una línea. En un móvil, se ve en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, está arriba en **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hayas hecho en otro sitio con la tarea: tus propios correos o mensajes de chat a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** la elimina.

Si quieres que se haga de otra manera, díselo en el **Chat** de la tarea. Su respuesta indica solo lo que ha cambiado, como que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer periódicamente](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando sucede algo nuevo, como recibir un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y aparece ordenada como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Las facturas que tienes que pagar tú, de cualquier país, se convierten en tareas con el importe, la fecha de vencimiento y los datos de pago que incluye la factura. Las facturas que se pagan automáticamente, como un recibo domiciliado o un cargo a una tarjeta guardada, no. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo era relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con el mensaje «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque les han preguntado y han dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se creara tu borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza las tareas por su cuenta. Las que sigan siendo necesarias se adaptan al nuevo plan. Las que ya no tengan nada pendiente pasan a **Hecho / descartado** con el mensaje «No hace falta». El chat explica el motivo con «Actualizado:» y **Deshacer** permite recuperarlas durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea debajo indica de quién trata, la organización si corresponde, el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Si Graph tiene una foto o un logotipo, se muestran junto al nombre y la organización. Si no, aparecen sus iniciales. Si un logotipo no se ve bien a ese tamaño, por ejemplo, porque es blanco sobre un fondo transparente o tiene un nombre muy ancho, también se muestran las iniciales.

A veces aparece una línea discreta con información que se desconoce, como «Último contacto hace 12 días por correo. Sin novedades desde entonces». Se muestra cuando el último mensaje de esa persona es antiguo o no ha recibido respuesta. También indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, toca **Conectar** para abrir esa conexión.

El título indica qué hay que hacer y solo cambia cuando cambia la tarea. Una tarea terminada conserva su título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, aparece una línea tenue con el mensaje del que procede y el logotipo del servicio correspondiente. Tócala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat que puedes responder como tal, con el cuadro de texto, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará para que veas al instante si es una respuesta de Slack o un correo.

Si el borrador depende de lo que otra persona haya dicho en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en lo que ha dicho Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea se marcan como «Esta tarea» y se abren en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo del mensaje. **Volver a la tarea**, en el menú **⋮** y con una flecha hacia atrás, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Pulsa para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber más sobre títulos largos de conversaciones, nombres de remitentes y tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en su encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o la app original del mensaje está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea, que puedes tocar para cambiarlos, tu última nota y el resultado de un agente de programación. Al tocar el título, se abre el chat. Las tareas terminadas se muestran de forma resumida; el mensaje del que proceden aparece en **Detalles**.

Una tarea «Esperando a» enlaza el último mensaje que les enviaste, el que está pendiente de respuesta: «Correo a Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para lo que necesites. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna donde corresponde según de quién y de qué trata. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones que hayas elegido seguirán ahí la próxima vez. Los archivos no se conservan. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado muestra su origen, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que hay al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat. Consulta [Añadir archivos](card-chat.md#add-files). Toca × para quitar un archivo.

Los archivos se quedan con la tarea y The Machine los lee mientras trabaja en ella. No hace falta añadir nada más: puede completar la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
