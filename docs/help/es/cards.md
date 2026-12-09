---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: bdd24291e4f8b73e
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque abarque varios mensajes.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba del todo, muestra que el último paso que confirmaste, como enviar un formulario o resolver una incidencia, se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día. También recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, empezando por lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero hace falta que decidas o respondas; si el trabajo no puede seguir adelante o no se puede usar sin algo que solo tú tienes, como un precio, un dato o una elección, una línea bajo el título te lo indica), **Preparando…** (tu Machine está trabajando en ello) o, si es un informe para una reunión o el resumen diario, una línea indica que solo tienes que leerlo y que no hay nada que hacer (**Hecho** lo quita de la lista).
- **Más antiguos**: plegadas, las tareas sin novedades desde hace una semana (más abajo).
- **Esperando a otros**: plegadas, las tareas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y las que no tienen respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecha hace 5 minutos». Las tareas que parecen terminadas llevan la marca **Parece hecha**.

Después de enviar algo, una nota breve indica adónde fue la tarea, por ejemplo: «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Si la respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a ella. La búsqueda encuentra tareas por título o por la persona a quien se enviaron, también en Más tarde y Hecho.

En **Para ti** aparecen primero las tareas vencidas o que vencen mañana o antes, después las preguntas de tu Fleet, luego las acciones pendientes de un tablero y, por último, el resto. Dentro de cada grupo, se ordenan de más reciente a más antigua. Una tarea conserva su lugar mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, aparecen primero las tareas vencidas o que vencen mañana o antes, y luego el resto, de más reciente a más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que está terminada, como «PR #3451 fusionada», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si aparece en un mensaje, se cierra sola al cabo de un día y muestra **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo respondiendo en Gmail o Slack, también se cierra sola. Si una respuesta dice que se ha adjuntado un archivo y no es cierto, la tarea no se cierra.

Si un mensaje procede de una dirección que se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que haya usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo una revisión o una respuesta, indica **Esperando a**: ese paso. Se queda plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que tú hayas hecho una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha vencido. También indica a quién sigue esperando.

Si la tarea depende de un resultado que entregará otra persona, como un contrato firmado, en **Detalles** aparece **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje indique que ya se ha obtenido el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega a tiempo para hacer el seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, indícalo en el chat.

Antes de cerrar la tarea, tu Machine comprueba que el resultado coincida con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo no coincide, no se ha pedido tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y te dice por qué.

Si la respuesta de la otra persona ya está en otra tarea, por ejemplo una respuesta a un mensaje suyo, se cierra la tarea que estaba pendiente y te lleva a la otra. Muestra **Deshacer**, para que una sola respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo que incluirá tu nombre, tu Machine consulta la página cuando llega el momento de hacer el seguimiento. Si aparece y no aparecía cuando la tarea empezó a estar pendiente, lo comprueba de la misma forma antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, tu Machine vuelve a consultarla a la mañana siguiente de esa fecha. En los demás casos, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Si una tarea lleva una semana sin novedades, pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una. Puedes usar **Deshacer**. Si una tarea recibe algo nuevo, vuelve a Para ti.

Si nadie ha tocado una tarea durante una semana, te pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y ya no te lo vuelve a preguntar. Si no respondes en otra semana, se pliega en Vuelve más tarde, y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje por el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que lleve un tiempo inactivo y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba tus fuentes, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, lo indica en una línea y muestra **Revisar ahora** debajo.

Las opciones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma opción. Si está seleccionado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Las alertas sobre tu Machine, como que una parte se reinicia continuamente, no son de Trabajo ni de Personal y solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y qué incluía, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Pulsa la fila para volver a leer el resumen. Puedes usar **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, estará disponible en todos tus dispositivos hasta el próximo resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto para Trabajo como para Personal, o solo para la opción seleccionada.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Pulsa el nombre para abrirlo. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. También cambia desde dónde puede leer y enviar mensajes. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita estar en la otra área para poder continuar y todos los mensajes de los que procede están allí, se mueve sola y sigue adelante. Si no, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que creaste sin elegir Trabajo o Personal se mueve sola cuando encuentra el área a la que pertenece. Hasta entonces, no aparece en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otras empresas tuyas va a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado a un área por tu cuenta siempre se queda donde la pusiste. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, nunca dónde responde: la respuesta siempre se envía en la conversación original, también después de moverla, a menos que elijas otro medio.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, te las muestra de una en una, en el orden de la lista, con el borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En un ordenador, Intro envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

Al final, te indica cuántas tareas se han enviado o cerrado y cuántas siguen preparándose.

Las tareas que te hacen una pregunta quedan fuera de este repaso: necesitan tu respuesta, no que pulses un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Tu Machine comprueba los mensajes recibidos cuando hay 40 en espera o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, entre las 00:00 y las 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausa nocturna. Se pondrá al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en un chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba las fuentes en el momento.

**Revisar ahora** lee todas las fuentes en el momento. Si no tienes tareas pendientes, pulsa la línea de tu Machine para verla y acceder a **Detalles**, que abre Comprobaciones dentro de Conexiones. Si tienes tareas pendientes, la opción aparece arriba del todo en un ordenador. Solo se muestra una línea breve mientras se ejecuta una comprobación o si alguna ha fallado o se ha retrasado. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en cada fuente consultada, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes como antes. Si una tarea nueva se espera hasta un momento más adecuado, como el resumen de la mañana, la línea indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o por qué no hacía falta crear una, como «Solo estabas en copia. Un compañero está respondiendo» o «La reunión ya está fijada para el jueves». No se muestra ningún motivo si la comprobación solo dio uno impreciso. Pulsa un elemento para leerlo y ver los mensajes que lo rodean.

Se muestran los 10 primeros. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Si llega una notificación de Android sobre un mensaje que ya aparece en la lista, solo se muestra una vez. La línea permanece durante 12 horas desde la comprobación.

Solo cuenta el correo que recibes. Tus respuestas se leen para tener contexto y detectar promesas, pero no cuentan como correo nuevo. Los correos que te envía The Machine, como el resumen de la mañana o un aviso de una corrección, nunca se leen ni aparecen en la lista. El correo sobre facturación, tu periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** te pregunta qué quieres cambiar: cómo hacerlo o, cuando el borrador esté listo, qué quieres cambiar del borrador. Si dejas el texto a medias, estará ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador, aparece junto a los demás botones si caben en una sola línea. En el móvil, se ve en una tarea lista sin borrador o en una que te hace una pregunta. En los demás casos está en la parte superior de **…**. La tarea desaparece de la lista al momento y muestra **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera de la pantalla con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo resolviste por otro medio, por ejemplo respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula lo que hiciste por otro medio con la tarea: un correo o mensaje de chat que enviaste a las personas correspondientes, o una reunión a la que asististe con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de datos](knowledge-export.md). **Deshacer** o **Reabrir** elimina el vínculo.

Para resolverla de otra manera, díselo en el **Chat** de la tarea. Su respuesta solo indica qué ha cambiado, por ejemplo que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha límite, te lo dice.

En **…**:

- **Pasar…**: asígnala a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título que elijas se conserva.

**Reabrir** devuelve una tarea cerrada a la lista. También vuelve a aparecer por sí sola cuando ocurre algo nuevo, como recibir un mensaje nuevo de esa persona, pero no si respondes tú. En ese caso, indica cuándo volvió y aparece ordenada como nueva. El chat continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar por tu cuenta, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como las domiciliadas o las que usan una tarjeta registrada, no se convierten en tareas. Si un correo posterior indica que ya se ha pagado, por ejemplo porque el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora concreta, como una confirmación antes de una reunión, se cierra sola cuando llega esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de marcar como lista una tarea que implique enviar un mensaje o pasarla a otra persona, tu Machine comprueba los chats recientes con las personas correspondientes, también los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está resuelta, por ejemplo porque se lo pidieron y respondió que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se preparara el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo porque la fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza sus tareas. Las tareas que siguen siendo necesarias se adaptan al nuevo plan. Las que ya no tienen nada pendiente pasan a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» seguido del motivo, y **Deshacer** las recupera durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y un recordatorio de que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón correspondiente o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Primero se prepara el borrador de esa respuesta, para que esté listo cuando llegues.

Cada tarea empieza con un título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque esa persona trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno, y sus iniciales si no. Si el logotipo no se vería bien en ese tamaño, por ejemplo por ser blanco sobre fondo transparente o una marca denominativa apaisada, también se muestran las iniciales.

A veces, una línea discreta indica qué se desconoce, como «Último contacto hace 12 días por correo; no hay novedades desde entonces». Aparece cuando el último mensaje con esa persona es antiguo o no ha tenido respuesta. También indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa **Conectar** junto al canal para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva su título y muestra debajo cómo terminó, por ejemplo: «Hecha: Sam la firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, junto con el logotipo del servicio. Pulsa la línea para leer el hilo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de alguien en otro lugar, como la sugerencia de un compañero en Slack, una línea lo indica, por ejemplo: «Basado en el mensaje de Sam en #ops». Pulsa la línea para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, de los mensajes más antiguos a los más recientes: muestra los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app. El mensaje relacionado con la tarea lleva la marca «Esta tarea» y se abre en ese punto de la conversación. **Mostrar mensajes anteriores** añade mensajes más antiguos. Los demás mensajes del hilo de un correo se pliegan encima y debajo.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan tras **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes abrir un mensaje de la misma forma desde la búsqueda, Graph, las respuestas de Preguntar o la última comprobación. Lleva la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

**Detalles** de un correo solo muestra la información que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección distinta para responder. Si no hay nada más que añadir, no aparece esta sección.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. El enlace al mensaje original de una tarea también lo abre aquí, con **Abrir en Slack** en su menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Una tarea terminada se mantiene breve. El mensaje del que procede aparece en **Detalles**.

Una tarea que indique que está esperando a alguien enlaza tu último mensaje con esa persona, el que estás esperando: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en el móvil o `N`) permite crear una tarea para cualquier cosa. Al crearla no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área que corresponda según de quién y de qué trate. También encuentra el correo al que da seguimiento, incluso si es antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones estarán ahí la próxima vez. Los archivos no se guardan. Pulsa **Descartar** en el mensaje para eliminarlos.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas». También puedes escribirlo en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas con la tarea, hasta 5.
- Icono del mensaje: adjunta el mensaje relacionado, ya sea un correo, de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, usa la cámara que aparece al lado para hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan con la tarea y The Machine los lee cuando trabaja en ella. Puedes crear una tarea solo con archivos: The Machine la completa a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
