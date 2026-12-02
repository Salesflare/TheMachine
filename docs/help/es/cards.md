---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4471cfb0ee7f553f
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, por muchos mensajes que incluya.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, un último paso que confirmaste, como enviar un formulario o resolver un problema, se ha completado mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día, y también te llega al móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo pone en marcha), **Te necesita** (primero necesita que tomes una decisión o respondas; cuando el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecha hace 5 minutos». Las tareas que parecen terminadas ya aparecen marcadas como **Parece hecha**.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Una respuesta que solo promete hacer el trabajo, como «Lo enviaré antes del martes», deja la tarea abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a ella. Busca una tarea por su título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, lo más reciente aparece primero. Una tarea conserva su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. Los demás grupos abiertos muestran primero lo vencido o lo que vence mañana o antes, y luego el resto, de lo más reciente a lo más antiguo. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 se ha fusionado», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que ya está terminada, se cierra sola al cabo de un día y puedes tocar **Deshacer**. Si no, espera a que la marques como **Marcar como hecho**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo respondiendo en Gmail o Slack, también se cierra sola. Una respuesta que diga que se ha adjuntado un archivo cuando no es así no la cierra.

Cuando un mensaje viene de una dirección que solo parece pertenecer a alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo dice claramente: «Esta persona no es Sam Lee». La persona aparece con su dirección real, nunca con el nombre que ha usado. Tu Machine consulta ese mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Se queda en **Esperando a otros**, plegada encima de Vuelve más tarde, hasta que un nuevo mensaje la devuelve a la lista. Lo mismo ocurre después de que tú hagas una pregunta: vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde hoy o a la mañana siguiente si la fecha ya ha pasado. También indica de quién sigue pendiente.

Si una tarea depende de un resultado que entrega otra persona, como un contrato firmado, **Detalles** lo muestra como **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado. Entonces se cierra sola y muestra el resultado, con **Deshacer**. Si no llega nada cuando toca hacer un seguimiento, vuelve con **Escribe un recordatorio breve** en su chat. Para cambiar qué cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo que se acordó en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, no se tuvo en cuenta tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si el resultado va a aparecer en una página web pública mencionada en los mensajes, como un artículo donde aparecerá tu nombre, tu Machine consulta esa página cuando toca hacer un seguimiento. Si aparece ahí y no estaba cuando la tarea pasó a estar pendiente, lo comprueba del mismo modo antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla la mañana siguiente. De lo contrario, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea que lleva una semana sin novedades pasa de Para ti a **Más antiguos**, para que lo nuevo aparezca primero después de unos días sin entrar. No hay novedades si no llega ningún mensaje nuevo ni haces nada con la tarea, como escribir en el chat, editarla o posponerla. Mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si algo cambia, vuelven a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, pasa plegada a Vuelve más tarde y deja de contar en el número del icono de la aplicación y en el resumen de la mañana. Abrirla, escribir en el chat, editarla, posponerla o recibir un mensaje nuevo hace que vuelva.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada abierto puede generar una tarea con un siguiente paso concreto, como máximo tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece una línea que lo explica y el botón **Revisar ahora**.

Los filtros **Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. En el móvil y el ordenador se muestra el mismo filtro. Si tienes Trabajo o Personal seleccionado, **Mostrar todo** vuelve a mostrar todas. Las alertas sobre tu Machine, como que una parte se reinicie continuamente, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también te permite cambiar directamente al otro filtro: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, estará disponible en todos tus dispositivos hasta el próximo resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el filtro que hayas elegido.

Una tarea de un proyecto muestra su nombre debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiar el proyecto o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También se trasladan los permisos para leer y enviar mensajes. **Deshacer**, en la nota, la devuelve a su área anterior.

Cuando una tarea necesita tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve y continúa por sí sola. De lo contrario, aparece **Mover a Trabajo** y no se mueve hasta que lo toques. Una tarea que añadas sin elegir Trabajo o Personal se mueve sola cuando encuentra su sitio. Mientras tanto, no aparece en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa, y una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o colocado tú siempre se queda donde la pusiste. Trabajo o Personal decide dónde aparece la tarea y con quién se comparte, pero nunca dónde responde: las respuestas siempre se envían en la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo, y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti las recorre de una en una, en el orden de la lista, y muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En un ordenador, Enter envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el repaso. El encabezado indica cuánto se tarda a tu ritmo, como «unos 2 min».

Al final, cuenta lo que se ha enviado o cerrado y lo que aún se está preparando.

Las tareas que te hacen una pregunta no se incluyen en el repaso: necesitan tu respuesta, no que toques un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, a cualquier hora. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se revisan con la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se revisan juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, la sección de comprobaciones indica «Pausadas por la noche; se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la aplicación, escribes en el chat o tocas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin usarla. **Revisar ahora** siempre inicia una comprobación de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Allí solo aparece una línea breve mientras se hace una comprobación o si ha fallado o se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en cada fuente que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva se queda en espera hasta un mejor momento, como el resumen de la mañana, indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estaba en copia; un compañero está respondiendo» o «La reunión ya está fijada para el jueves». Si la comprobación solo dio un motivo poco claro, no aparece ningún motivo en el hilo. Tócalo para leerlo y ver lo que se dijo alrededor.

Se muestran los 10 primeros; toca debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. En Android, una notificación sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos de tu Machine, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. El correo sobre la facturación, la prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo** o **Revisar y enviar**, y **Posponer** a su lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando haya un borrador listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador, aparece junto a los demás botones cuando caben en una línea. En el móvil, está a la vista en una tarea lista sin borrador o que te hace una pregunta; en los demás casos, está arriba en **…**. La tarea desaparece de la lista al instante y aparece **Deshacer** en el mensaje. Desliza el mensaje para quitarlo o arrástralo con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de tocar **Marcar como hecho**, tu Machine vincula lo que hayas hecho en otro sitio con la tarea: tu propio correo o mensaje de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en su **Chat**. La respuesta solo indica qué ha cambiado, como la pausa y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, indica por qué: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo, o pídelo en su chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve por sí sola cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. Entonces indica cuándo volvió y aparece como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluya. Las facturas que se pagan automáticamente, como un recibo domiciliado o una tarjeta guardada, no. Cuando un correo posterior confirme que se ha pagado, como el mensaje del emisor que confirma haber recibido el pago, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo importa hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola cuando llega esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con quienes participan, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo porque se lo pidieron y dijo que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para mandar el borrador tal cual.

Cuando un mensaje nuevo cambia el plan, como si una fiesta cambia de local o se cancela una reserva, The Machine actualiza las tareas por su cuenta. Si sigue siendo necesaria, la tarea se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta», su chat indica «Actualizado:» y el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y sobre cómo no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque esa persona trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Si Graph tiene una foto o un logotipo de una persona o una organización, lo muestra; si no, muestra sus iniciales. Si un logotipo no se distingue bien a ese tamaño, por ejemplo porque es blanco sobre un fondo transparente o es un logotipo horizontal con el nombre, también aparecen las iniciales.

A veces aparece una línea discreta que indica qué no se sabe, como «Último contacto hace 12 días por correo; sin novedades desde entonces». Aparece cuando el último contacto es antiguo o no tiene respuesta, e indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en vez de hacer suposiciones.

Si aparece el nombre de un canal que no está conectado, toca Conectar a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea hecha conserva su título y debajo indica cómo terminó, como «Hecha: Sam la firmó el martes».

Encima del borrador, una línea tenue indica el mensaje del que procede, con el logotipo del servicio. Tócala para leer el hilo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que ha dicho alguien en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en Sam en #ops». Tócala para leer ese mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) se muestra como una sola conversación, de más antiguo a más reciente: los mensajes anteriores al de la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la aplicación. El mensaje de la tarea aparece marcado como «Esta tarea» y se muestra directamente. **Mostrar mensajes anteriores** añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, marcados como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail** abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la aplicación Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

En una respuesta de un hilo de Slack también se muestra lo que se dijo antes de que empezara el hilo. El enlace de una tarea a su propio mensaje también lo abre aquí, con **Abrir en Slack** abajo.

**Detalles** muestra el nombre, el proyecto y el área (toca uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea hecha ocupa menos espacio; el mensaje del que procede aparece en **Detalles**.

Una tarea que indique «Esperando a» incluye un enlace a tu último mensaje para esa persona, el que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) añade una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna donde corresponde según de quién y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, se conservan el texto y las opciones para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o por remitente. Cada resultado indica de dónde viene, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, toca la cámara para sacar una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Toca × para quitar un archivo.

Los archivos se guardan con la tarea y The Machine los lee cuando trabaja en ella. Puedes añadir solo archivos: rellenará la tarea a partir de un PDF o un archivo de texto. Las fotos se muestran como imágenes pequeñas; tócalas para verlas a tamaño completo.
