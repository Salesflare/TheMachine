---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b3ea8b4f8d0c03
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo durante un día. También te llega un aviso al móvil.
- **Para ti**: todo lo que espera algo de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo pone en marcha), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tienes tú, como un precio, un dato o una decisión, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen marcadas como **Parece hecha**.

Después de enviar, aparece una nota breve que indica qué ha pasado con la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si la respuesta solo promete hacer el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por su título o por la persona a la que se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, aparecen primero las más recientes. Una tarea no cambia de sitio mientras tu Machine la prepara ni cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparece lo vencido o lo que vence mañana o antes, y después el resto, de más reciente a más antiguo. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que se ha completado, la tarea se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que la marques con **Marcar como hecho**.

Si un mensaje indica que el trabajo se completó antes del primer aviso previsto, la tarea se cierra y aparece **Deshacer**. El aviso se cancela.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue esperando a otra persona, por ejemplo, una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas respondido con una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde hoy o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Si una tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no la cierra: permanece en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada antes de que toque insistir, vuelve a aparecer con **Escribe un recordatorio breve** en el chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden, e indica qué ha comprobado. Si hay alguna diferencia, no te han pedido el visto bueno o aún queda pendiente tu parte de un intercambio, la tarea vuelve a aparecer y explica por qué.

Si la respuesta de la otra persona ya aparece en otra tarea, por ejemplo, porque le has respondido, se cierra la tarea que estaba esperando y enlaza con la otra. Aparece **Deshacer**, para que una respuesta genere una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerás, tu Machine consulta esa página cuando llega el momento de insistir. Si ya aparece el resultado y no aparecía cuando la tarea empezó a esperar, lo comprueba del mismo modo antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. Si no, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una sola confirmación, igual que **No hace falta** lo hace de una en una. Aparece **Deshacer**. Si algo cambia en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine se queda en reposo y la lista está vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, la línea lo indica y aparece **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a la lista completa. Un aviso sobre tu Machine, como que un componente no deja de reiniciarse, no es de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra vista: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y qué incluye, como **Resumen de ayer por la tarde** · 12 hechos, 3 abiertos. Tócala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, estará disponible en todos tus dispositivos hasta el próximo resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la categoría que hayas elegido.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambian los mensajes que puede leer y desde los que puede enviar. **Deshacer**, en la nota, la devuelve a su sitio.

Si una tarea necesita pasar a tu otra área para continuar y todos los mensajes relacionados están allí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que lo toques. Una tarea que hayas creado sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra dónde corresponde. Hasta entonces, no pertenece a Trabajo ni a Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita leer otros mensajes de tu otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde se responde: la respuesta siempre va al lugar donde está la conversación, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti permite revisarlas una por una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

**Hecho** la marca como terminada y pasa a la siguiente. Aparece Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` permite pedir cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto con tus indicaciones. Puedes pulsar Intro para continuar mientras se prepara la nueva versión. Cuando el borrador esté listo, vuelve al final del repaso con la marca **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** permite enviar tu respuesta. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Los revisa cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, avisos y recibos se incluyen en la siguiente revisión, en menos de una hora.

Por la noche, desde las 00:00 hasta las 06:30, las revisiones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se revisan juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, la sección Revisiones indica «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea, las revisiones vuelven a funcionar con normalidad hasta que lleves una hora sin usarla. **Revisar ahora** siempre inicia una revisión de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes ninguna tarea abierta, toca la línea de tu Machine para verla junto con **Detalles**, que abre Revisiones en Conexiones. Si hay tareas abiertas, aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se ejecuta una revisión o si alguna ha fallado o se ha retrasado. También puedes preguntarle por el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última revisión

Después de una revisión que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes que ha leído, como «Revisados 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa revisión: las tareas que ya estaban en tu lista siguen pendientes igual que antes. Si una tarea nueva espera un momento más adecuado, como el resumen de la mañana, la línea indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y aviso con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estaba en copia; responde un compañero» o «La reunión ya está programada para el jueves». Si la revisión solo ha encontrado un motivo impreciso, el hilo no muestra ningún motivo. Toca uno para leerlo y ver qué se dijo en ese contexto.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Un aviso de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece visible durante 12 horas desde la revisión.

Solo cuenta los correos que te han enviado. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Nunca se leen ni se muestran los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación. El correo sobre la facturación, el periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

Si una tarea está vinculada a una conversación de la [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Marcar como terminada la última tarea abierta también marca la conversación como terminada. Si vuelves a abrir la tarea o dejas de posponerla, la conversación vuelve a aparecer.

**Pedir cambios** permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador esté listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo borra.

**Marcar como hecho** indica que ya está resuelta. En el ordenador, aparece junto al resto de los botones cuando caben en una línea. En el móvil, se ve en las tareas listas que no tienen borrador o que te hacen una pregunta. En las demás, está arriba, dentro de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el aviso. Desliza el aviso o arrástralo con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has hecho en otro sitio, como al responder en Gmail o Slack o al asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula con la tarea lo que hayas hecho en otro sitio: tus propios correos o mensajes de chat a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No lo muestra en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres resolverlo de otra manera, díselo en el **Chat** de la tarea. La respuesta solo menciona los cambios realizados, como una acción pospuesta y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnala a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve a aparecer automáticamente si ocurre algo nuevo, como recibir un mensaje de esa persona, pero no si respondes tú. En ese caso, indica cuándo volvió y aparece como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Las facturas que tengas que pagar tú, de cualquier país, se convierten en tareas con el importe, la fecha de vencimiento y los datos de pago que incluya la factura. Las facturas que se pagan automáticamente, por ejemplo, mediante domiciliación bancaria o con una tarjeta guardada, no. Cuando un correo posterior indique que se ha pagado, como la confirmación del remitente de que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo es relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para alguien aparezca como listo, tu Machine comprueba los chats recientes que hayas tenido con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y han dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se haya creado el borrador, **Enviar** lo deja en espera: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo relevante, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con el estado «No hace falta». En el chat aparece «Actualizado:» con el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un breve consejo sobre las acciones principales: **Pedir cambios** y **No hace falta**, y sobre cómo no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas que te indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización cuando corresponda, el proyecto, Trabajo o Personal y cuándo llegó. No menciona la organización solo porque alguien trabaje allí. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, aparecen sus iniciales. Si un logotipo no se distingue bien en ese tamaño, por ejemplo, si es blanco sobre un fondo transparente o es un logotipo apaisado con el nombre, también se muestran las iniciales.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo; no ha habido nada desde entonces». Aparece si hace mucho que no hay noticias de esa persona o si nadie ha respondido. También indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, **Conectar**, junto a él, abre esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Las tareas terminadas mantienen su título y muestran debajo cómo acabaron, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder desde el propio chat, con el cuadro de texto, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de alguien en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, como «Basado en el mensaje de Sam en #ops». Tócala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) muestran una conversación completa, de más antigua a más reciente: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y se abren en la vista, en un chat y en un hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, dentro del menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En un correo o una conversación de WhatsApp, puedes usar el clip, pegar una captura de pantalla en la respuesta o soltar archivos en la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en la Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes antiguos que se citan se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan sus imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren igual desde la búsqueda, Graph, las respuestas de Ask o la última revisión. Aparecen marcados como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en su encabezado, como las direcciones completas en Cc, Bcc o una dirección de respuesta distinta. Si no hay nada que añadir, no aparece esta sección.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o abrir el mensaje en su propia app, está en el menú **⋮**.

**Detalles** muestra su nombre, proyecto y área, que puedes tocar para cambiarlos, tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea terminada se muestra de forma resumida; el mensaje del que procede aparece en **Detalles**.

Una tarea con «Esperando a» enlaza el último mensaje que les enviaste y la respuesta que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea**, debajo de **Buscar** en el ordenador, **+** en el móvil o `N`, crea una tarea para lo que necesites. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área que corresponda según quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se conservarán para la próxima vez; los archivos, no. **Descartar** en el aviso los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «en 2 horas», también en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o suelta archivos en el formulario. En el móvil, la cámara que aparece al lado te permite hacer una foto. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se guardan con la tarea y The Machine los lee mientras trabaja en ella. Puedes crearla solo con archivos: completará la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
