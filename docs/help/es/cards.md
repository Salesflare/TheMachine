---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 351a064abe034536
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo requiere tu atención. Una tarea por asunto, sin importar cuántos mensajes incluya.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparece en tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (necesita primero que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, una línea bajo el título lo explica), **Preparando…** (tu Machine está trabajando en ello) o, para un informe de reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen novedades desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas se marcan como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como por qué eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos normales no llevan nota. Usa fuentes del área de la tarea y omite las que sean privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si la respuesta solo promete que se hará el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha dejado abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparece lo más reciente. La tarea mantiene su sitio mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final, las que están perdiendo relevancia. Tu Machine lo decide según lo que ya sabe: la importancia, una promesa que hayas hecho, una fecha límite de esta semana, lo cerca que estás de esas personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no supone ningún coste adicional de IA.

Si activas los [objetivos](dashboard.md), una tarea que haga avanzar uno de ellos aparece antes que otras tareas que no venzan pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras la tarea siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que ya está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se completó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Cuando un mensaje viene de una dirección que solo parece pertenecer a alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a esa persona por su propia dirección, nunca por el nombre que haya usado. Tu Machine lo comprueba con la persona cuya dirección ya tienes, nunca con quien ha escrito el mensaje.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso correspondiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hagas una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde hoy, o a la mañana siguiente cuando ya haya pasado, e indica a quién sigue esperando.

Si la tarea depende de un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra como **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado; entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque hacer seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine compara el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo no coincide, no han esperado a tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y lo explica.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta que les has enviado, se cierra la tarea pendiente y te lleva a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en sus mensajes, como un artículo en el que aparecerás, tu Machine consulta esa página cuando llega el momento de hacer seguimiento. Si aparece ahí y no aparecía cuando la tarea empezó a esperar, lo comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero después de unos días de ausencia. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje de chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a alcanzar un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una sola confirmación, igual que **No hace falta** lo hace con cada una, con **Deshacer**. Si una tarea recibe novedades, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que lleve tiempo sin actividad y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando no hay nada que necesite tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba, se activa y te lo indica. Si ha habido un error o se ha retrasado una comprobación, la línea lo indica y muestra **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. En el móvil y el ordenador se mantiene la misma selección. Cuando está seleccionado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como una pieza que se reinicia sin parar, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra vista: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluía, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leerlo, con **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, en Trabajo y Personal o solo en el área que hayas seleccionado.

Una tarea de un proyecto muestra el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita usar tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve por sí sola y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que añadas sin elegir Trabajo o Personal se mueve por sí sola cuando encuentra el área que le corresponde. Hasta entonces, no aparece en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otras empresas tuyas se asigna a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca adónde responde: la respuesta siempre se envía en la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre una por una, en el orden de la lista, con cada borrador completo y las opciones **Enviar**, **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho marca la tarea como terminada y pasa a la siguiente, con Deshacer. En un ordenador, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el proceso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus palabras, y Enter te permite continuar mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final del recorrido con la marca **Nuevo borrador**.

Si debajo del cuadro se sugiere un cambio, púlsalo para pedirlo al momento.

Las tareas que te hacen una pregunta también aparecen en el recorrido: **Responder** permite contestar. Las tareas que todavía se están preparando se añaden cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que aún se están preparando.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. La comprobación se activa cuando se acumulan 40 mensajes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, dentro de la hora siguiente.

Por la noche, desde las 00:00 hasta las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no hay tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si hay tareas abiertas, aparece en la parte superior en un ordenador. Allí solo se muestra una línea breve mientras se realiza una comprobación o si ha fallado o se ha retrasado. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre las tareas para indicar lo que ha encontrado en todas las fuentes que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento más adecuado, como el resumen de la mañana, se indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo estaba en copia, responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo ha dado un motivo impreciso, no se muestra ningún motivo junto al hilo. Púlsalo para leerlo y ver lo que se ha dicho alrededor.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que te han enviado. Tus propias respuestas se leen para aportar contexto y registrar promesas, pero no cuentan como correo nuevo. Los correos que te envía The Machine, como el resumen de la mañana o un aviso de una solución, nunca se leen ni aparecen en la lista. Los mensajes sobre la facturación, la prueba o una invitación se leen como siempre.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde va un mensaje de chat. Si es un grupo, primero lo indica con su nombre y tamaño, como «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack de un canal, debajo de **Dónde** aparece el canal. En un chat privado aparece la persona.

Si una tarea está vinculada a una conversación de [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Marcar como hecha la última tarea abierta marca la conversación como hecha. Si vuelves a abrir la tarea o cancelas su aplazamiento, la conversación vuelve a aparecer.

**Pedir cambios** permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador está listo, qué cambiar en él. Si dejas el texto a medias, estará ahí cuando vuelvas; **Cancelar** lo descarta.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir un cambio.

**Marcar como hecho** indica que ya está resuelto. En un ordenador aparece con los demás botones cuando caben en una sola línea. En un móvil, está a la vista en las tareas listas que no tienen borrador o que te hacen una pregunta; en los demás casos, aparece en la parte superior del menú **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se guarda.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack, o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: el correo o mensaje de chat que hayas enviado a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No lo muestra en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** lo quita.

Para que se haga de otra manera, díselo en su **Chat**. La respuesta solo indica lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no ha podido cambiar algo, como la fecha límite, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: quita la tarea. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarle el nombre. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente si ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y se ordena como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada, no. Cuando un correo posterior indique que ya se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la devuelve a la lista durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con la etiqueta «Ya no hace falta». **Deshacer** la devuelve a la lista durante un día.

Antes de indicar que un mensaje o un traspaso están listos, tu Machine comprueba los chats recientes con las personas implicadas, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, si alguien se lo ha pedido y han respondido que sí, la tarea se cierra automáticamente. **Deshacer** la devuelve a la lista durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo retiene y muestra «No enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, como una fiesta que se traslada a otro sitio o una reserva que se cancela, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo relevante, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con la etiqueta «No hace falta»; su chat indica «Actualizado:» y el motivo, y **Deshacer** la devuelve a la lista durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y se indica que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si tiene relación con ella (no solo porque alguien trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran una foto o un logotipo si Graph tiene alguno; de lo contrario, muestran las iniciales. Si un logotipo no se distingue bien en pequeño, por ejemplo, si es blanco sobre un fondo claro o tiene un nombre muy ancho, también se muestran las iniciales.

A veces, una línea discreta indica lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido nada desde entonces». Aparece cuando el último contacto es antiguo o no ha recibido respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine explica lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, **Conectar**, junto a él, abre esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Una tarea terminada conserva su título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder como tal, con el cuadro de texto, o un correo como hilo con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador depende de lo que haya dicho alguien en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, como «Basado en el mensaje de Sam en #ops». Púlsala para leer ese mensaje. Deja de mostrarse cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) se muestra como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que dio lugar a la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, igual que en la app.

Los mensajes relacionados con la tarea se marcan como «Esta tarea» y se muestran abiertos, tanto en el chat como en el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y con una flecha hacia atrás, cierra la conversación y muestra la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Pulsa ahí para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto `<mailto:…>` sin formato.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, y se marcan como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o abrir el mensaje en su propia app, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), la última nota y el resultado de un agente de programación. El título abre el chat. Una tarea hecha se mantiene breve; el mensaje del que procede aparece en **Detalles**.

Una tarea con la etiqueta «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea sobre cualquier cosa. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que le corresponde según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se conservarán la próxima vez; los archivos no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario ofrece accesos rápidos y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas u organizaciones relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se guardan con la tarea y The Machine los lee cuando trabaja en ella. Los archivos bastan por sí solos: puede crear la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas; púlsalas para verlas a tamaño completo.
