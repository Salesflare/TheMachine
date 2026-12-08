---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiere tu atención, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6f74043e9d608e5b
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo requiere tu atención. Una tarea por asunto, por muchos mensajes que incluya.

## Dónde están las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba, verás el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día. También recibirás un aviso en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de una reunión informativa o del resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades durante una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora en que se completaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen estar terminadas ya aparecen como **Parece hecha**.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Una respuesta que solo promete hacer el trabajo, como «Te lo envío el martes», deja la tarea abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por la persona a quien se enviaron, también en Más tarde y Hecho.

En **Para ti**, primero aparecen las tareas vencidas o que vencen mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. En cada grupo, primero aparecen las más recientes. La tarea mantiene su sitio mientras tu Machine la prepara y cuando está terminada: solo cambia su marca. En los demás grupos abiertos, primero aparecen las vencidas o las que vencen mañana o antes; el resto se ordena de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 fusionada», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando aparece un mensaje que indica que está terminada, se cierra automáticamente al cabo de un día y muestra **Deshacer**. Si no, espera a que toques **Marcar como hecha**.

Una tarea que ya hayas gestionado por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que siga pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, por encima de Vuelve más tarde, hasta que un mensaje nuevo la devuelva a la lista. Lo mismo ocurre después de que respondas a una pregunta: vuelve a aparecer la mañana anterior a su fecha límite, el mismo día de la fecha límite si es más tarde, o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Cuando la tarea depende de un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra como **Hecho cuando**. Enviar tu parte no cierra la tarea: queda en **Esperando a otros** hasta que un mensaje muestre el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque insistir, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo que se acordó en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, y te dice qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y te explica el motivo.

Si la respuesta ya está en otra tarea, por ejemplo, en una respuesta que les enviaste, se cierra la tarea pendiente y se indica dónde está la respuesta, con **Deshacer**, para que una sola respuesta genere una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine lee esa página cuando llega el momento de insistir. Si aparece allí y no aparecía cuando la tarea empezó a esperar, se comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y aún no ha llegado la fecha límite, vuelve a leerla a la mañana siguiente de esa fecha. Si no, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea que no tenga novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades cuando no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Echarle un vistazo no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie haya tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, pasa plegada a Vuelve más tarde, y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje por el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un siguiente paso concreto, como máximo tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, aparece una línea que lo explica y **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si tienes activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como que un componente se reinicia constantemente, no es de Trabajo ni Personal, así que solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica el resumen más reciente de la mañana o de la tarde y lo que cuenta, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, aparecerá en todos tus dispositivos hasta el próximo resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la opción que hayas seleccionado.

Una tarea de un proyecto muestra el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También se mueve lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su sitio.

Si una tarea necesita la otra área para continuar y todos los mensajes de los que procede están allí, se mueve sola y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo toques. Si añades una tarea sin elegir Trabajo ni Personal, se mueve sola cuando encuentra el área que le corresponde. Hasta entonces, no aparece en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otra de tus empresas pasa a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, nunca dónde se responde: la respuesta siempre se envía en la conversación original, también después de moverla, salvo que elijas otra opción.

Una tarea Personal como esta sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas una por una, en el orden de la lista y con cada borrador completo. Puedes usar **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En un ordenador, Intro envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

Al final, indica cuántas tareas se han enviado o cerrado y cuántas siguen preparándose.

Las tareas que te hacen una pregunta no se incluyen en el repaso: necesitan tu respuesta, no que toques un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, como máximo en una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se revisan juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Conexiones, la sección de comprobaciones indica «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea, las comprobaciones se ejecutan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba las fuentes de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, junto con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se realiza una comprobación o si alguna falla o se retrasa. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare mantienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes que ha leído, como «Comprobados 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en la lista siguen igual. Si una tarea nueva queda pendiente hasta un momento más adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo en copia, responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo ha dado un motivo impreciso, el hilo no muestra ninguno. Toca un elemento para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece tras un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Una notificación de Android sobre un mensaje que ya está en la lista solo aparece una vez. La línea se muestra durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus propias respuestas para tener contexto y registrar promesas, pero no las cuenta como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran. El correo sobre facturación, el periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué hay que cambiar: cómo hacerlo o, cuando el borrador esté listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

**Marcar como hecha** indica que ya está resuelta. En un ordenador aparece con los demás botones cuando caben en una línea. En un móvil se muestra en una tarea lista que no tiene borrador o que te hace una pregunta; en los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro lado, por ejemplo, respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de tocar **Marcar como hecha**, tu Machine vincula a la tarea lo que hayas hecho por otro lado: tus correos o mensajes de chat a las personas implicadas, o una reunión con ellas a la que hayas asistido, desde las cuentas de Trabajo o Personal correspondientes. No se muestra en la tarea. Se incluye en tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres que se haga de otra manera, explícalo en su **Chat**. La respuesta solo indica qué ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer siguiendo un ritmo](recurring.md).
- **No hace falta**: desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». Se mantiene el título que elijas.

**Reabrir** recupera una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de la otra persona, pero no cuando respondes tú. En ese caso, indica cuándo volvió a aparecer y se ordena como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, sea del país que sea, se convierte en una tarea que incluye el importe, la fecha de vencimiento y los datos de pago que indica la factura. No ocurre con las facturas que se pagan automáticamente, como las domiciliaciones o las que se cobran a una tarjeta guardada. Cuando un correo posterior indique que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado tu borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para enviar el borrador tal cual.

Cuando un mensaje más reciente cambie el plan, por ejemplo, si una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En su chat aparece «Actualizado:» y el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas, aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y sobre cómo nada se envía hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, en la parte superior de Tareas aparece un saludo y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea debajo indica de quién trata, la organización cuando corresponda (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal, y cuándo llegó. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno, y sus iniciales si no. Si el logotipo no se ve bien en tamaño pequeño, por ejemplo, si es blanco sobre un fondo transparente o tiene un nombre muy ancho, también se muestran las iniciales.

A veces, aparece una línea discreta con información que se desconoce, como «Último contacto por correo hace 12 días; sin novedades desde entonces». Se muestra cuando hace tiempo que no hay noticias suyas o cuando no han respondido, e indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, toca Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva su título y muestra debajo cómo terminó, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Tócala para leer el hilo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que ha dicho alguien en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) se muestran como una conversación, de más antiguo a más reciente: los mensajes anteriores al que originó la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app. El mensaje que originó la tarea lleva la marca «Esta tarea» y se abre en pantalla. **Mostrar mensajes anteriores** añade los mensajes más antiguos. En el caso del correo, el resto del hilo aparece plegado encima y debajo.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail** abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparece la información que no figura en el encabezado, como las direcciones completas en Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece nada.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. El enlace al mensaje original de la tarea también lo abre aquí, con **Abrir en Slack** en la parte inferior.

**Detalles** muestra el nombre, el proyecto y el área (toca cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. Al tocar el título, se abre el chat. Las tareas terminadas se muestran de forma compacta; el mensaje del que proceden está en **Detalles**.

Una tarea que indique «Esperando a» enlaza tu último mensaje a esa persona, la respuesta pendiente: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que le corresponde según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se mantienen para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes hacerlo en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer siguiendo un ritmo. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas a las que se refiere, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que hay al lado sirve para hacer una foto. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). × elimina uno.

Los archivos se guardan con la tarea y The Machine los lee cuando trabaja en ella. No hace falta añadir nada más: puede completar la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas; tócalas para verlas a tamaño completo.
