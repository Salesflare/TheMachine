---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiere tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 759b7f8b1a211129
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo requiere tu atención. Una tarea por asunto, aunque incluya varios mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba aparece el último paso que confirmaste, como un formulario o una incidencia que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una nota para una reunión o el resumen diario, una línea que indica que solo tienes que leerla, sin hacer nada (**Hecho** la quita).
- **Más antiguos**: plegadas, las tareas que no tienen nada nuevo desde hace una semana (más abajo).
- **Esperando a otros**: plegadas, las tareas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes [programados para más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas llevan la marca **Parece hecha**.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si una respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a ella. La búsqueda encuentra tareas por su título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. La tarea mantiene su posición mientras tu Machine la prepara y cuando termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las vencidas o las que vencen mañana o antes, y luego el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 fusionada», pero todavía no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si el mensaje indica que está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecha**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que se adjunta un archivo cuando no hay ninguno no la cierra.

Si un mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a la persona con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica ese paso con **Esperando a:**. Aparece en **Esperando a otros**, plegada sobre Vuelve más tarde, hasta que un mensaje nuevo la vuelva a mostrar. Lo mismo ocurre después de que hayas respondido con una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde hoy, o a la mañana siguiente cuando ya haya pasado, e indica de quién sigue pendiente.

Si la tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no la cierra: permanece en **Esperando a otros** hasta que un mensaje muestre el resultado. Entonces se cierra automáticamente con el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve a aparecer con **Escribe un recordatorio breve** en el chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y lo explica.

Si la respuesta ya aparece en otra tarea, por ejemplo, una respuesta a otra persona, se cierra la tarea pendiente y señala la otra, con **Deshacer**, para que una sola respuesta resuelva una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo donde aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de insistir. Si ya aparece allí, y no aparecía cuando la tarea empezó a esperar, la comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla la mañana después de esa fecha. En caso contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea no tiene nada nuevo durante una semana, pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero cuando vuelvas unos días después. No hay nada nuevo si no llega ningún mensaje ni haces nada en ella, como escribir en el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos con una sola confirmación, igual que **No hace falta** lo hace una por una, con **Deshacer**. Si hay algo nuevo en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde, y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, como máximo tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y muestra la lista vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en una línea, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está seleccionado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como una pieza que no para de reiniciarse, no es de Trabajo ni de Personal, así que solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluía, como **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Pulsa la fila para volver a leerlo, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, de Trabajo y Personal o solo del filtro seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También se mueve lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita estar en la otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. En caso contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo ni Personal se mueve automáticamente cuando encuentra el área adecuada. Hasta entonces, no aparece como Trabajo ni Personal y es privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas van a las tareas de esa empresa, y una tarea sobre tu vida personal, como un familiar que escribe a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, nunca adónde responde: la respuesta siempre va donde está la conversación, también después de mover la tarea, a menos que elijas otra opción.

Aun así, una tarea Personal responde desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, las recorre una por una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente, con Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el recorrido. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

**Pedir cambios** muestra un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** con tus instrucciones. Puedes pulsar Intro para continuar mientras se reescribe. Cuando el nuevo borrador esté listo, vuelve a aparecer al final del recorrido, con la marca **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en el recorrido: **Responder** permite contestar. Las tareas que aún se están preparando se incorporan en cuanto están listas. Al final, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Conexiones, la opción de comprobación indica «Pausada por la noche; se pone al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no hay tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si hay tareas abiertas, aparece arriba en el ordenador. Allí solo aparece una línea breve mientras se realiza una comprobación o si alguna ha fallado o se ha retrasado. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre las tareas con lo que ha encontrado en todas las fuentes que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo indica el resultado de esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva espera al mejor momento, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo en copia, un compañero está respondiendo» o «La reunión ya está fijada para el jueves». Si la comprobación solo ha encontrado un motivo impreciso, no se muestra ningún motivo para el hilo. Pulsa uno para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros; pulsa debajo para ver el resto. El número que aparece junto a un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece visible durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. El correo sobre la facturación, el periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

**Marcar como hecha** indica que ya está resuelta. En un ordenador, aparece con los otros botones cuando caben en una línea. En el móvil, se ve en una tarea lista que no tiene borrador o que te hace una pregunta; en los demás casos está al principio de **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has resuelto en otro sitio, por ejemplo, respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de pulsar **Marcar como hecha**, tu Machine vincula lo que has hecho en otro sitio con la tarea: tus propios correos o mensajes de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** elimina esa vinculación.

Para resolverla de otra manera, díselo en su **Chat**. La respuesta solo indica lo que ha cambiado, como que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve con una frecuencia determinada](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo, «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** recupera una tarea cerrada. También vuelve a aparecer automáticamente cuando pasa algo nuevo, como recibir un mensaje de esa persona, pero no si respondes tú. La tarea indica cuándo ha vuelto y aparece en la lista según su nueva fecha. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como las domiciliadas o las que se cargan a una tarjeta guardada, no. Si más adelante un correo indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea necesaria hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con la indicación «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba los chats recientes con las personas implicadas, también los grupales, y espera a que Slack los lea. Si un mensaje posterior indica que ya está resuelto, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje nuevo cambia los planes, como una fiesta que se traslada a otro sitio o una reserva que se cancela, The Machine actualiza sus tareas automáticamente. Si una tarea sigue haciendo falta, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con la indicación «No hace falta». En el chat aparece «Actualizado:» y el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te dice quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con un título. La línea de debajo indica de quién trata, la organización si corresponde (nunca solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en el Graph.

Los nombres y las organizaciones muestran su foto o logotipo si el Graph tiene uno; si no, aparecen sus iniciales. Si un logotipo no se distingue a ese tamaño, por ejemplo, porque es blanco sobre un fondo transparente o tiene un nombre demasiado largo, también se muestran las iniciales.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo; no ha habido nada desde entonces». Aparece cuando el último contacto es antiguo o no ha tenido respuesta, y señala los canales que no están conectados, como WhatsApp. Tu Machine te dice qué no sabe en vez de adivinar.

Si se menciona un canal que no está conectado, **Conectar**, junto a él, abre esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva el título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede, con el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat que puedes responder desde el propio chat, con el cuadro para escribir, o un correo como hilo con **Responder** debajo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la opinión de alguien en otro sitio, como la sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en el mensaje de Sam en #ops». Púlsala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de más antiguo a más reciente: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea llevan la marca «Esta tarea» y se abren en una vista de chat o de hilo de correo. **Mostrar mensajes anteriores**, o desplazarte hacia arriba, añade mensajes más antiguos. En un correo, el resto del hilo se pliega arriba y abajo. **Volver a la tarea**, en el menú **⋮**, la cierra y vuelve a mostrar la tarea.

En los correos de texto sin formato, los mensajes antiguos citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Los mensajes se abren del mismo modo desde la búsqueda, el Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo muestra solo la información que no aparece en su encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que mostrar, no aparece nada.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea terminada se mantiene resumida; el mensaje del que procede está en **Detalles**.

Una tarea «Esperando a» enlaza el último mensaje que les enviaste, el que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna donde corresponde, según quién sea y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, la próxima vez aparecerán el texto y las opciones que hayas elegido; los archivos no. **Descartar**, en el mensaje, los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica su origen, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que hay al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se guardan con la tarea y The Machine los lee mientras trabaja en ella. También puedes añadir solo archivos: la tarea se completa con la información de un PDF o un archivo de texto. Las fotos aparecen en pequeño; púlsalas para verlas a tamaño completo.
