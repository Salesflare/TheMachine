---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesite tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 118b39b7c0a34f3d
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que gestiona tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba del todo, muestra un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, durante un día como máximo. También recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una presentación para una reunión o el resumen diario, una línea que indica que solo tienes que leerla, sin hacer nada (**Hecho** la quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con el momento en que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen estar terminadas se marcan como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión de tu Machine, como por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no llevan nota. Usa fuentes de la misma área que la tarea y omite las que se mantienen privadas.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si la respuesta solo promete que se hará el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se mantiene abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por su destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, lo más reciente aparece primero. La tarea conserva su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o las que vencen mañana o antes, y después las más recientes. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo decide según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, la cercanía con esas personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no supone ningún coste adicional de IA.

Si tienes activados los [objetivos](dashboard.md), las tareas que contribuyen a uno de ellos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras la tarea siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra sola al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se completó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo requiere responder se cierra sola cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que adjunta un archivo cuando no hay ninguno no la cierra.

Cuando un mensaje viene de una dirección que solo parece pertenecer a alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a la persona con su dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, de una revisión o una respuesta, indica **Esperando a:** y el paso que falta. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive.

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana antes de la fecha límite, en la fecha límite si es más tarde hoy, o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Si la tarea consiste en esperar a que otra persona entregue un resultado, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra sola con el resultado y **Deshacer**. Si no llega nada cuando toca hacer un seguimiento, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que has enviado. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, han omitido tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si la respuesta ya aparece en otra tarea, como una respuesta que estabas esperando, se cierra la tarea que esperaba y te lleva a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo donde se te nombra, tu Machine consulta esa página cuando llega el momento de hacer seguimiento. Si aparece el resultado y no aparecía cuando la tarea empezó a esperar, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha pasado la fecha límite, la consulta otra vez a la mañana siguiente. De lo contrario, la tarea vuelve como antes, con «Comprobado» o «No se pudo abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas unos días después. No hay novedades si no ha llegado ningún mensaje nuevo y no has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a alcanzar un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de que lo confirmes, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Cualquier novedad en una tarea la devuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la aplicación y en el resumen de la mañana. Abrirla, enviar un mensaje en el chat, editarla, posponerla o recibir un mensaje nuevo la devuelve a la lista.

Una vez a la semana, un proyecto que se haya quedado sin actividad y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en la línea, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. En el móvil y el ordenador se aplica la misma selección. Cuando está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como que un componente no para de reiniciarse, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre de tu último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si se juntan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero lo que más necesita tu atención. Pulsa un nombre para abrirlo o **Todo** con su número para verlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen sin agrupar. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue abierto, en Trabajo y Personal o solo en el área que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Púlsalo para abrirlo. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia qué puede leer y desde dónde puede enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita la otra área para avanzar y todos los mensajes relacionados están allí, se mueve a esa área y continúa automáticamente. Si no, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Si has añadido una tarea sin elegir Trabajo o Personal, se mueve automáticamente cuando encuentra el área correspondiente. Hasta entonces, no aparece como Trabajo ni Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes relacionados con ella. Si necesita leer otros mensajes de la otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de un familiar enviado a tu dirección de trabajo, se marca como Personal desde el principio.

El trabajo que te llega a una cuenta personal, como el de un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) de trabajo, se marca como Trabajo desde el principio.

Una tarea que hayas movido o colocado tú se queda donde la pongas. Trabajo o Personal decide dónde aparece y con quién se comparte, nunca dónde responde: la respuesta siempre va al lugar de la conversación, aunque la muevas, salvo que elijas otra opción.

Las tareas Personales siguen respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparecen en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista. Muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` la inicia, Enter envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como innecesaria, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la última acción y Esc detiene la revisión. Cada botón muestra su tecla. El botón indica cuánto se tarda a tu ritmo, como «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** muestra un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Entonces aparece **Reescribiendo…** con tus indicaciones, y puedes pulsar Enter para continuar mientras se reescribe. Cuando está listo el nuevo borrador, vuelve al final de la revisión, marcado como **Nuevo borrador**.

Si aparece una sugerencia de cambio debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en la revisión: **Responder** sirve para dar tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, antes de una hora.

Por la noche, de 00:00 a 06:30, se pausan las comprobaciones: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «Pausadas por la noche; se reanudarán a las 06:30». Si por la noche haces clic, escribes o te desplazas por la aplicación, escribes en el chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no hay tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si hay tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: muestra lo que leyó la última comprobación y qué encontró, con **Revisar ahora**. En ese mismo lugar también se indica cuándo se ejecuta una comprobación, si ha fallado o si va con retraso. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en cada fuente consultada, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento más adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente, quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estabas en copia; un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo ha dado un motivo poco claro, el hilo no muestra ninguno. Pulsa uno para leerlo junto con los mensajes de alrededor.

Se muestran los 10 primeros y, al pulsar debajo, el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran. Los correos sobre la facturación, el periodo de prueba o una invitación sí se leen con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer una tarea](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde va el mensaje de chat. Si es un grupo, se indica primero con el nombre y el número de miembros, como «Grupo de WhatsApp · Equipo · 5 personas». Si se trata de un hilo de Slack en un canal, el canal aparece bajo **Dónde**. En un chat privado se muestra la persona.

Si una tarea está vinculada a una conversación de [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Al marcar como hecha la última tarea abierta, también se marca como hecha la conversación. Al reabrir la tarea o dejar de posponerla, la conversación vuelve a aparecer.

**Pedir cambios** te pregunta qué quieres cambiar: cómo hacerlo o, cuando hay un borrador listo, qué quieres cambiar de él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

Después de pulsar **Guardar cambios**, la tarea se queda donde está y conserva a la vista el borrador actual, atenuado y abierto tal como lo has dejado. Tus indicaciones aparecen en **Aplicando el cambio…**, en el mismo lugar donde las has escrito. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se mantiene el borrador anterior junto con una explicación breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o conserva el primero. En [Hazlo](do-it.md) encontrarás cómo usar el segundo borrador o pedir un cambio.

**Marcar como hecho** indica que ya está resuelta. En el ordenador, aparece con los demás botones cuando caben en una línea. En el móvil, se ve en las tareas listas sin borrador o en las que te preguntan algo; en los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro medio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula lo que has hecho por otro medio con la tarea: un correo o mensaje de chat tuyo a las personas correspondientes, o una reunión a la que has asistido con ellas, en las cuentas de Trabajo o Personal asociadas. No aparece en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para resolverla de otra manera, díselo en su **Chat**. La respuesta indica solo qué ha cambiado, como el aplazamiento y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md) o [pide una revisión](ask-to-review.md).
- **Repetir…**: la tarea [vuelve con una frecuencia determinada](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo, o pídelo en el chat de la tarea, por ejemplo, «Cámbiale el nombre a…». Tu título se conserva.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve automáticamente cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. Entonces muestra cuándo ha vuelto y aparece como nueva en la lista. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, sea del país que sea, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en la factura. Las facturas que se pagan automáticamente, como un cargo domiciliado o una tarjeta guardada, no. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo tiene sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola después de esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de mostrar como listo un mensaje o un traspaso para otra persona, tu Machine revisa los chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, que se lo han pedido y han dicho que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo deja en espera: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se ha trasladado a otro local o se ha cancelado una reserva, The Machine actualiza las tareas automáticamente. Si una tarea sigue siendo necesaria, se ajusta al nuevo plan. Si ya no hay nada que hacer, pasa a **Hecho / descartado** como «No hace falta». En el chat indica «Actualizado:» y explica por qué. **Deshacer** la recupera durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando una respuesta tuya. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién se trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si lo hay en Graph; de lo contrario, muestran sus iniciales. Si un logotipo no se ve bien a ese tamaño, por ejemplo, porque es blanco sobre un fondo transparente o porque es un logotipo alargado con el nombre, se muestran las iniciales.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo; sin novedades desde entonces». Aparece cuando hace mucho que no hay noticias de esa persona o cuando no ha respondido, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en lugar de adivinar.

Si menciona un canal que no está conectado, pulsa Conectar a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas completadas conservan el título, con una explicación de cómo terminaron debajo, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, junto con el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder directamente, con el cuadro para escribir; un correo como hilo, con **Responder** debajo. El borrador muestra el logotipo del lugar al que se envía para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en algo que otra persona ha dicho en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye al borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) muestra una conversación completa, desde el mensaje más antiguo: primero los mensajes anteriores al que trata la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la aplicación.

Los mensajes de la tarea aparecen marcados como «Esta tarea» y abiertos en la vista, tanto en el chat como en el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, con una flecha hacia atrás en el menú **⋮**, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto `<mailto:…>` sin formato.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de las conversaciones, los nombres de los remitentes y las tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, y aparecen marcados como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la aplicación de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o la aplicación del mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas aparecen resumidas; el mensaje de origen está en **Detalles**.

Una tarea «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área correspondiente según de quién y de qué se trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de crear la tarea, el texto y las opciones se conservan para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas.
- Icono de mensaje: adjunta el mensaje relacionado: un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde viene, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado sirve para hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. También puedes añadir solo archivos: la tarea se completa a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas; púlsalas para verlas a tamaño completo.
