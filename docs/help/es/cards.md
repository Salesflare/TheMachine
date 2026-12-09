---
title: Tareas
area: cards
summary: Una tarea por cada asunto que requiere tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2ddc97b38d5ebec8
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo requiere tu atención. Una tarea por asunto, aunque haya varios mensajes.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba del todo, muestra el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día, y también te llega al móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; cuando el trabajo no puede continuar ni usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de la información para una reunión o del resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo elimina).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya llevan la marca **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica adónde fue la tarea, como «Enviado. Se movió a Hecho» o «Enviado. Se movió a Más tarde hasta el lun.». Si una respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha dejado abierta». **Abrir** te lleva a ella. Puedes buscar una tarea por su título o por la persona a quien se envió, también en Más tarde y Hecho.

En **Para ti**, primero aparecen las tareas vencidas o que vencen mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, aparecen primero las más recientes. Una tarea mantiene su sitio mientras tu Machine la prepara y cuando termina: solo cambia su marca. En los demás grupos de tareas abiertas, primero aparecen las vencidas o las que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 combinado», pero todavía no se ha cerrado. **Reabrir** la devuelve a tu lista, y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está terminada, se cierra sola al cabo de un día y aparece **Deshacer**. En los demás casos, espera a que selecciones **Marcar como hecho**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo respondiendo en Gmail o Slack, también se cierra sola. Una respuesta que diga que se ha adjuntado un archivo cuando no es así no la cierra.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba ese mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hayas hecho una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en esa fecha si es más tarde hoy o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Cuando una tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje indique que ya está el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada cuando toca insistir, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden e indica qué ha comprobado. Si algo no coincide, se saltaron tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y lo explica.

Si la respuesta ya aparece en otra tarea, como una respuesta que les enviaste, se cierra la tarea que estaba esperando y enlaza con la otra. Aparece **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine consulta la página cuando llega el momento de insistir. Si aparece el resultado y no estaba cuando la tarea empezó a esperar, lo comprueba de la misma manera antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y todavía no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. En los demás casos, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea que lleva una semana sin novedades pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. **Descartar todo** marca como no necesarias todas las tareas de Más antiguos con una sola confirmación, igual que **No hace falta** permite hacerlo de una en una. Aparece **Deshacer**. Si algo nuevo ocurre en una tarea, vuelve a Para ti.

Si nadie ha tocado una tarea durante una semana, aparece una sola vez la pregunta **¿Aún hace falta?**. **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, pasa plegada a Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, escribes un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se ha quedado parado y no tiene nada pendiente puede generar una tarea con un siguiente paso concreto, como máximo tres veces por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece una línea que lo explica, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como que un componente se reinicie continuamente, no es de Trabajo ni Personal, así que solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: si está activado **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluía, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo. Puedes usar **Copiar** para pegarlo donde quieras. Cuando lo abres o tocas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el filtro que tengas seleccionado.

Una tarea de un proyecto muestra el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También se trasladan las fuentes que puede leer y desde las que puede enviar mensajes. **Deshacer**, en la nota, la devuelve a su sitio.

Si una tarea necesita tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve sola y continúa. En caso contrario, aparece **Mover a Trabajo** y no se mueve hasta que lo toques. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve sola cuando encuentra dónde corresponde. Hasta entonces, no aparece en Trabajo ni Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otra de tus empresas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú se queda donde la hayas puesto. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca adónde responde: siempre responde donde está la conversación, incluso después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre una por una, en el orden de la lista. Muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho la marca como terminada y pasa a la siguiente. Puedes deshacerlo. En un ordenador, Enter envía lo que aparece en pantalla, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el proceso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

Al terminar, muestra cuántas se enviaron o cerraron y cuántas siguen preparándose.

Las tareas que te hacen una pregunta no se incluyen en ninguno de los dos grupos: necesitan tu respuesta, no un toque.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. La comprobación de lo recibido se inicia cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, desde las 00:00 hasta las 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se revisan juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o desplazas la pantalla en la app, escribes en el chat o tocas una tarea, las comprobaciones se reanudan como siempre hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba las fuentes al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, toca la línea de tu Machine para verla y acceder a **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, en el ordenador aparece arriba del todo. Solo aparece una línea breve mientras se hace una comprobación o cuando alguna falla o se retrasa. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que encontró en todas las fuentes que leyó, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva espera a un momento más oportuno, como el resumen de la mañana, la línea indica hasta cuándo: «1 tarea guardada hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente: quién escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crearla, como «Solo estaba en copia; responde otra persona del equipo» o «La reunión ya está programada para el jueves». Si la comprobación solo dio un motivo vago, no aparece ninguno en el hilo. Toca uno para leerlo, junto con el contexto de la conversación.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que te llega. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Nunca se leen ni se muestran los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación. Los correos sobre la facturación, el periodo de prueba o una invitación sí se leen como siempre.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, y **Posponer** a su lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** te permite indicar qué quieres cambiar: cómo hacerlo o, cuando haya un borrador listo, qué cambiar en él. Si empiezas a escribir y lo dejas a medias, el texto seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador aparece junto a los demás botones cuando caben en una línea. En un móvil se ve en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, aparece arriba en **…**. La tarea desaparece de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje para apartarlo o arrástralo fuera con el ratón para cerrarlo antes. El cambio se guarda.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack, o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hiciste en otro sitio con la tarea: tu propio correo o mensaje de chat a las personas correspondientes, o una reunión a la que asististe con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimiento](knowledge-export.md). **Deshacer** o **Reabrir** elimina ese vínculo.

Para que se haga de otra manera, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, como que se ha pospuesto y hasta cuándo. Si no se pudo cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a alguien de tu equipo, a [Claude Code o Codex](hand-to-agent.md), o [pide una revisión](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat de la tarea, por ejemplo: «Cámbiale el nombre a…». Tu título se conserva.

**Reabrir** devuelve una tarea cerrada. También vuelve a aparecer sola cuando sucede algo nuevo, como recibir un mensaje de esa persona, pero no cuando tú respondes. Entonces indica cuándo volvió y aparece ordenada como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluya. No se crean tareas para las facturas que se pagan automáticamente, como un recibo domiciliado o un cargo a una tarjeta guardada. Cuando un correo posterior indica que se ha pagado, como una confirmación del remitente, la tarea se cierra sola. Puedes recuperarla con **Deshacer** durante un día.

Una tarea que solo tenía sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola después de esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». Puedes recuperarla con **Deshacer** durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con quienes participan, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo porque se lo pidieron y respondió que sí, la tarea se cierra sola. Puedes recuperarla con **Deshacer** durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo deja en espera y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal cual.

Cuando un mensaje más reciente cambia el plan, como si una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue haciendo falta, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». En su chat aparece «Actualizado:» con el motivo, y puedes recuperarla con **Deshacer** durante un día.

En tus primeras tareas aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y sobre cómo no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, en la parte superior de Tareas aparece un saludo y el nombre de la persona que lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización cuando corresponda (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, muestran sus iniciales. Si un logotipo no se distingue en pequeño, por ejemplo por ser blanco sobre un fondo transparente o por ser un logotipo apaisado, también se muestran las iniciales.

A veces aparece una línea discreta con información que se desconoce, como «Último contacto por correo hace 12 días; no ha habido nada más». Se muestra cuando el último contacto con esa persona es antiguo o no tiene respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de hacer suposiciones.

Si se menciona un canal que no está conectado, **Conectar**, junto a él, abre esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva su título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Tócala para leer el hilo. El borrador muestra el logotipo del lugar al que se enviará, para que sepas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona dijo en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una conversación, de los mensajes más antiguos a los más recientes: primero los mensajes anteriores al que trata la tarea y, después, las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app. El mensaje de la tarea lleva la marca «Esta tarea» y se abre directamente. **Mostrar mensajes anteriores** añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo.

En los correos de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Los mensajes se abren de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, y llevan la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

**Detalles** de un correo solo muestra la información que no aparece en su encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta sección.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. El enlace de una tarea a su propio mensaje también lo abre aquí, con **Abrir en Slack** en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (toca cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. Toca el título para abrir el chat. Las tareas terminadas ocupan poco espacio; el mensaje del que proceden aparece en **Detalles**.

Una tarea que indique «Esperando a» enlaza con el último mensaje que les enviaste, el que está pendiente de respuesta: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área que corresponda según quién y qué sea el asunto. También encuentra el correo al que hace seguimiento, aunque sea antiguo.

Si cierras la tarea antes de añadirla, el texto y las opciones se conservan para la próxima vez, pero no los archivos. **Descartar**, en el mensaje, los elimina.

- **Vence**: escribe una fecha o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «en 2 horas». También puedes escribirlo en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o por remitente. Cada resultado indica de dónde viene, quién lo envió y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado te permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se guardan con la tarea y The Machine los lee cuando trabaja en ella. Puedes adjuntar solo archivos: completa la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
