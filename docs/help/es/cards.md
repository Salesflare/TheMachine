---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 45c17ccf8e8c68d6
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, por muchos mensajes que incluya.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba, aparece el último paso que confirmaste, como enviar un formulario o resolver un problema mientras no estabas. Se queda hasta que pulses **Entendido**, como máximo un día, y también recibirás un aviso en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si es una reunión o el resumen diario, una línea que indica que solo tienes que leerlo y no hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: plegadas, las tareas sin novedades desde hace una semana (más abajo).
- **Esperando a otros**: plegadas, las tareas cuyo siguiente paso le toca a otra persona (más abajo).
- **Vuelve más tarde**: las tareas pospuestas, los mensajes que [se envían más tarde](send-later.md) y las que no tienen respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora en que se terminaron, como «Hecha hace 5 minutos». Las tareas que parecen terminadas ya aparecen como **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica adónde fue la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Si la respuesta solo promete hacer el trabajo, como «Te lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se ha dejado abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por la persona a quien se enviaron, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, lo más reciente aparece primero. La tarea conserva su posición mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y luego el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que está terminada, como «PR #3451 integrado», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si aparece un mensaje, se cierra automáticamente al cabo de un día y muestra **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo respondiendo en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si el remitente usa una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su dirección real, nunca con el nombre que ha usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Una tarea que aún espera a otra persona, como una revisión o una respuesta, indica **Esperando a** y el paso pendiente. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que hagas una pregunta: vuelve la mañana anterior a la fecha límite, cuando llegue la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica a quién sigue esperando.

Si la tarea depende de un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje muestre el resultado. Entonces se cierra automáticamente y aparece el resultado junto con **Deshacer**. Si no llega nada cuando toque hacer seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y lo explica.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo que incluirá tu nombre, tu Machine consulta esa página cuando llega el momento de hacer seguimiento. Si aparece allí y no aparecía cuando la tarea empezó a esperar, también lo comprueba antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo y tú tampoco has hecho nada en la tarea, como escribir en el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si una tarea recibe novedades, vuelve a Para ti.

Una tarea que nadie haya tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, pasa plegada a Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Abrirla, escribir en el chat, editarla, posponerla o recibir un mensaje nuevo hace que vuelva a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto, como máximo tres veces por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, aparece una línea que lo explica, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrarlo todo. Las alertas sobre tu Machine, como que un componente se reinicia continuamente, no son ni de Trabajo ni de Personal: solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que contabiliza, como **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Púlsala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, estará en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha terminado hoy y lo que sigue abierto, tanto de Trabajo como de Personal, o solo del filtro que hayas elegido.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrirlo. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia desde dónde puede leer y enviar mensajes. **Deshacer**, en la nota, la devuelve a su sitio.

Si una tarea necesita estar en tu otra área para continuar y todos los mensajes de origen están allí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra dónde corresponde. Hasta entonces no aparece como Trabajo ni Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llegue a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, nunca dónde responde: la respuesta siempre se envía en la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, las recorre una por una en el orden de la lista. Muestra cada borrador completo y permite usar **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En un ordenador, Intro envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el proceso. El encabezado indica cuánto tardarás a tu ritmo, como «unos 2 min».

Al terminar, cuenta lo que se ha enviado o cerrado y lo que sigue preparándose.

Las tareas que te hacen una pregunta no se incluyen en ninguno de los dos grupos: necesitan tu respuesta, no que pulses un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se revisan todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche; se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones se reanudan como de costumbre hasta que lleves una hora sin usarla. **Revisar ahora** siempre inicia una comprobación inmediatamente.

**Revisar ahora** lee todas las fuentes inmediatamente. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Allí solo se muestra una línea breve mientras se realiza una comprobación o si ha fallado o se ha retrasado. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas que indica lo que ha encontrado en cada fuente consultada, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en la lista siguen pendientes. Si una tarea nueva espera a un momento más adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Pulsa la línea para ver cada conversación de correo, chat y notificación con el icono de su servicio: quién escribió, el asunto o las primeras palabras y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estás en copia; responde un compañero» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo impreciso, no se muestra ningún motivo en la conversación. Pulsa una para leerla y ver el contexto.

Se muestran las 10 primeras. Pulsa debajo para ver el resto. El número que aparece tras un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece visible durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para tener contexto y registrar promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni se muestran. El correo sobre facturación, el periodo de prueba o una invitación se lee como de costumbre.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, junto a **Posponer**. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** permite indicar qué hay que cambiar: cómo hacerlo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas; **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador aparece junto a los otros botones cuando caben en una línea. En un móvil está a la vista en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, está al principio de **…**. La tarea sale de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo hiciste en otro sitio, como al responder en Gmail o Slack o al asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula a la tarea lo que hiciste en otro sitio: tu propio correo o mensaje de chat a esas personas, o una reunión a la que asististe con ellas, en las cuentas de Trabajo o Personal de la tarea. No se muestra en la tarea. Se incluye en tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para resolverla de otra forma, díselo en su **Chat**. La respuesta indica solo qué ha cambiado, como que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dirá.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pídele a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, elige el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se conserva.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no cuando respondes tú. La tarea indica cuándo volvió y se ordena como nueva. La conversación continúa donde se quedó, incluso si han pasado semanas.

Una factura que tengas que pagar tú, sea del país que sea, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que incluye. Las facturas que se pagan automáticamente, como las domiciliaciones o las tarjetas guardadas, no. Si un correo posterior confirma el pago, por ejemplo porque el remitente confirma que lo ha recibido, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Una tarea que solo importa hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de marcar como lista un mensaje o un traspaso para otra persona, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior muestra que ya está resuelto, por ejemplo porque se lo pidieron y dijo que sí, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Si otra persona escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en la conversación». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para mandar el borrador tal como está.

Si un mensaje nuevo cambia el plan, por ejemplo porque una fiesta cambia de local o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Las que siguen siendo necesarias se adaptan al nuevo plan. Las que ya no requieren ninguna acción pasan a **Hecho / descartado** como «No hace falta». Su chat indica «Actualizado:» y el motivo. **Deshacer** las devuelve durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón correspondiente o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién se trata, la organización si corresponde, el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, muestran sus iniciales. Si un logotipo no se entiende bien en tamaño pequeño, como uno blanco sobre fondo transparente o un nombre ancho, también aparece la inicial.

A veces aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido novedades». Se muestra si el último contacto es antiguo o sigue sin respuesta y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de adivinar.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas terminadas conservan el título y muestran debajo cómo se resolvieron, como «Hecha: Sam la firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Púlsala para leer la conversación. El borrador muestra el logotipo del servicio al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que otra persona ha dicho en otro sitio, como la sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Deja de aparecer cuando una actualización sustituye ese borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) se muestra como una sola conversación, de los mensajes más antiguos a los más recientes: los mensajes anteriores al que originó la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, igual que en la app. El mensaje relacionado con la tarea se marca como «Esta tarea» y aparece seleccionado. **Mostrar mensajes anteriores** añade mensajes más antiguos. En los correos, el resto de la conversación aparece plegado encima y debajo.

Un mensaje se abre del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, y aparece marcado como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail** abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

**Detalles** de un correo muestra solo la información que no aparece en el encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que mostrar, no aparece.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. El enlace de una tarea a su propio mensaje también lo abre aquí, con **Abrir en Slack** en la parte inferior.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas se muestran de forma resumida; el mensaje de origen aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza con tu último mensaje a esa persona, el que estás esperando: «Correo a Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, la tarea se asigna donde corresponde según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras la tarea antes de añadirla, el texto y las opciones se conservan para la próxima vez; los archivos no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas». También puedes usar tu idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas u organizaciones relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. Los archivos por sí solos bastan: completa la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas; púlsalas para verlas a tamaño completo.
