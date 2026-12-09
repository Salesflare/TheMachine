---
title: Tareas
area: cards
summary: Una tarea por cada asunto que te necesita, lista para que des tu visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6c862ce72a8fddad
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo te necesita. Una tarea por asunto, aunque abarque varios mensajes.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba aparece el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda hasta que toques **Entendido**, como máximo un día, y también te avisa en el móvil.
- **Para ti**: todo lo que está esperando por ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (antes hace falta que decidas o respondas; cuando el trabajo no puede seguir o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una preparación para una reunión o el resumen diario, una línea que indica que solo hay que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: contiene tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: contiene tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas finalizadas, de la más reciente a la más antigua, con la hora de finalización, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen haber terminado ya llevan la marca **Parece hecha**.

Después de enviar, aparece una nota breve que indica adónde ha ido la tarea, por ejemplo, «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Una respuesta que solo promete hacer el trabajo, como «Lo enviaré el martes», deja abierta la tarea: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a ella. La búsqueda encuentra tareas por título o por destinatario, también en Más tarde y Hecho.

En **Para ti** aparecen primero las tareas vencidas o que vencen mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, de más reciente a más antigua. La tarea mantiene su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos aparecen primero las vencidas o las que vencen mañana o antes, y después el resto, de más reciente a más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya se ha hecho, por ejemplo, «PR #3451 fusionada», pero todavía no está cerrada. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si el mensaje indica que ya se ha hecho, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que uses **Marcar como hecho**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Cuando un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a la persona con su dirección, nunca con el nombre que ha usado. Tu Machine lo comprueba con la persona de la dirección que ya tienes, nunca con quien ha escrito el mensaje.

Una tarea que sigue esperando a otra persona, por ejemplo, una revisión o una respuesta, indica el paso con **Esperando a:**. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas respondido con una pregunta: vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Cuando la tarea depende de un resultado que entregará otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje muestre el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque hacer un seguimiento, vuelve con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrarla, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les has enviado, se cierra la tarea que estaba esperando y te dirige a la otra, con **Deshacer**. Así, una respuesta solo genera una tarea.

Cuando el resultado vaya a aparecer en una página web pública mencionada en los mensajes, como un artículo en el que aparecerás, tu Machine lee la página cuando toca hacer el seguimiento. Si aparece el resultado y no aparecía cuando la tarea empezó a esperar, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a leerla a la mañana siguiente. En caso contrario, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea lleva una semana sin novedades, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** hace con cada una por separado, con **Deshacer**. Si llega algo nuevo a una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Al abrirla, escribir en el chat, editarla, posponerla o recibir un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, como máximo tres veces por semana. Consulta [Proyectos](projects.md).

Cuando nada te necesita, tu Machine descansa y la lista queda vacía. Mientras comprueba, se activa y te lo indica. Si una comprobación falla o se retrasa, la línea lo explica y muestra **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo un tipo. En el móvil y el ordenador aparece la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a la lista completa. Una alerta sobre tu Machine, como una pieza que no deja de reiniciarse, no es de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y qué tareas cuenta, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo. Con **Copiar** puedes pegarlo donde quieras. Cuando lo abras o toques su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue abierto, tanto en Trabajo como en Personal, o solo en la opción que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia de área lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita tu otra área para avanzar y todos los mensajes de los que procede están allí, se mueve automáticamente y continúa. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo toques. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces no aparece ni en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón del trabajo que hayas etiquetado como Personal cuenta como Personal. El correo de otra empresa tuya va a las tareas de esa empresa, y una tarea sobre tu vida personal, como un familiar que escribe a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: la respuesta siempre va al lugar de la conversación, también después de moverla, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección del trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, las recorre de una en una y en el orden de la lista. Muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En el ordenador, Intro envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

Al terminar, indica cuántas tareas se han enviado o cerrado y cuántas siguen preparándose.

Las tareas que te hacen una pregunta no se incluyen en el repaso: necesitan una respuesta, no que toques un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Los comprueba cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Las comprobaciones se pausan por la noche, de 00:00 a 06:30. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si por la noche haces clic, escribes, te desplazas por la app, escribes en el chat o tocas una tarea, las comprobaciones vuelven a funcionar con normalidad hasta que lleves una hora sin usarla. **Revisar ahora** siempre inicia una comprobación al instante.

**Revisar ahora** lee todas las fuentes al instante. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si hay tareas abiertas, aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se ejecuta una comprobación o cuando una ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare mantienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre las tareas que indica qué ha encontrado en todas las fuentes que ha leído, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva queda pendiente hasta un momento más conveniente, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras y la nueva tarea o el motivo por el que no hacía falta ninguna, como «Solo está en copia, responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo ha dado un motivo impreciso, el hilo no muestra ninguno. Toca uno para leerlo junto con los mensajes que lo rodean.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tu Machine lee tus respuestas para entender el contexto y las promesas, pero no las cuenta como correo nuevo. Los correos que te envía tu Machine, como el resumen de la mañana o un aviso de una solución, nunca se leen ni aparecen en la lista. El correo sobre la facturación, tu periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** te pregunta qué quieres cambiar: cómo hacerlo o, cuando haya un borrador listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelto. En el ordenador aparece junto a los demás botones cuando caben en una línea. En el móvil se ve en las tareas listas que no tienen borrador o que te hacen una pregunta. En los demás casos está al principio de **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine relaciona lo que has hecho fuera con la tarea: tus propios correos o mensajes de chat a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra forma, díselo en su **Chat**. La respuesta solo indica qué ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [volverá con cierta frecuencia](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, elige el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en su chat, por ejemplo, «Cámbiale el nombre a…». El título que escribas se mantiene.

**Reabrir** devuelve una tarea cerrada. También puede volver automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. En ese caso indica cuándo volvió y se ordena como una tarea nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que todavía tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada, no se convierten en tareas. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo importe hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con el motivo «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya se ha hecho, por ejemplo, porque se lo han pedido y ha dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Si un mensaje nuevo cambia el plan, por ejemplo, porque una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue haciendo falta, se ajusta al plan nuevo. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con el motivo «No hace falta». En su chat aparece «Actualizado:» y el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y con el aviso de que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde, pero no solo porque alguien trabaje allí, el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si hay uno en Graph; si no, aparecen sus iniciales. Si el logotipo no se lee bien en ese tamaño, por ejemplo, si es blanco sobre un fondo transparente o tiene un nombre ancho, también aparecen las iniciales.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo. No hay nada más reciente». Aparece cuando el último contacto es antiguo o sigue sin respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, **Conectar**, junto a él, abre esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Una tarea completada conserva su título y muestra debajo cómo terminó, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Tócala para leer el hilo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona ha dicho en otro sitio, como la sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Tócala para leer ese mensaje. La línea desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que origina la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app. El mensaje de la tarea lleva la marca «Esta tarea» y aparece a la vista. **Mostrar mensajes anteriores** añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android se abre en la app de Gmail, si la tienes.

En **Detalles** de un correo solo aparece la información que no está en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada que añadir, no aparece ninguna.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. El enlace de una tarea a su propio mensaje también lo abre aquí, con **Abrir en Slack** en su menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (toca uno para cambiarlo), tu última nota y el resultado de un agente de programación. Al tocar el título se abre el chat. Una tarea completada se muestra de forma resumida; el mensaje del que procede está en **Detalles**.

Una tarea que indica que está esperando a alguien enlaza al último mensaje que le enviaste, el que está pendiente de respuesta: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, con **+** en el móvil o con `N`) añade una tarea para lo que necesites. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área que corresponda según de quién o de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se conservarán para la próxima vez; los archivos, no. **Descartar**, en el mensaje, los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes hacerlo en tu propio idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta cinco personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje al que se refiere, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram u otro que tenga tu Machine. Busca por texto o por remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). × quita un archivo.

Los archivos se quedan en la tarea y The Machine los lee mientras trabaja en ella. No hace falta nada más: puede completar la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen en pequeño. Tócalas para verlas a tamaño completo.
