---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des tu visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 454a9a6e29179eb0
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque haya varios mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde aparecen las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba, aparece un último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo pone en marcha), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o utilizarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el resumen previo de una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades durante una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se completaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, por ejemplo, por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no llevan nota. Usa fuentes del área de la propia tarea y omite las que se han mantenido privadas.

Después de enviar, una nota breve indica dónde ha ido la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si tu respuesta necesita una comprobación, la tarea muestra «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer el trabajo, como «Lo enviaré el martes como muy tarde», deja la tarea abierta. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes encontrarla con Buscar por título o por el destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. Una tarea mantiene su sitio mientras tu Machine la prepara y cuando está hecha: solo cambia su marca. En los otros grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y después el resto, de más reciente a más antigua. La barra lateral mantiene el mismo orden.

Justo después de lo que vence pronto aparecen las tareas más importantes, y al final las que van perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, tu relación con esas personas y si esperar empeora la situación o la hace menos relevante. No tienes que configurar nada y no hay ningún coste adicional de IA.

Si has activado los [objetivos](dashboard.md), las tareas que ayudan a avanzar uno de ellos aparecen antes que otras que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está hecha, se cierra automáticamente al cabo de un día y aparece **Deshacer**. En las tareas pospuestas, ese día empieza cuando termina el aplazamiento. En los demás casos, espera a que selecciones **Marcar como hecha**.

Si un mensaje indica que el trabajo ya se había hecho antes de la primera notificación de una tarea, esa notificación no se envía. Encontrarás la tarea en **Hecho / descartado** como **Parece hecha** y se cerrará automáticamente un día después de la hora prevista para la notificación.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje procede de una dirección que solo parece ser de alguien que conoces, como sam@acme-corp.example en vez de sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». Muestra a esa persona con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba ese mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una factura te pide pagar a una cuenta bancaria distinta de la que el remitente indicó antes, la tarea te lo dice primero, y el paso de pago también. Aun así, puedes pagar. Antes, compruébalo con esa persona por un medio que ya conozcas, como un número al que hayas llamado antes.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** ese paso. Permanece en **Esperando a otros** hasta que llegue un mensaje nuevo o la hora del siguiente seguimiento la devuelva a la lista. Para esperar solo a que responda, selecciona **Cuando respondan** en **Posponer**.

Una tarea pendiente de una fecha aparece en **Vuelve más tarde** e indica cuándo volverá. Si tu Machine prometió comprobar algo, lo hace entonces y te muestra lo que ha encontrado. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. Indica quién sigue pendiente y su botón es **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio mensaje de seguimiento. Cuando se envía, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te correspondía responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo prometa hacer el trabajo la deja abierta.

Si la tarea consiste en recibir un resultado de otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado y, entonces, se cierra automáticamente con el resultado y **Deshacer**. Si no llega nada antes del momento de hacer el seguimiento, vuelve con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si algo no coincide, no han esperado a que dieras el visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les has enviado, la tarea pendiente se cierra y te dirige a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine lee esa página cuando llega el momento de hacer el seguimiento. Si aparece allí y no aparecía cuando la tarea empezó a esperar, lo comprueba de la misma forma antes de cerrarla. Solo lee la página, como haría cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a leerla la mañana siguiente a esa fecha. En los demás casos, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en su chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero después de unos días sin entrar. No hay novedades cuando no ha llegado ningún mensaje nuevo y tampoco has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. También se quedan allí las importantes, las que empeoran si esperas, aquellas para las que has hecho una promesa y las que ayudan a avanzar un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como No hace falta todas las tareas de Más antiguos tras una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si algo cambia en una tarea, vuelve a Para ti.

Una tarea que nadie ha tocado en una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a la lista.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto, como máximo tres a la semana. Consulta [Proyectos](projects.md).

¿La primera comprobación de tu Machine no encontró nada para ti? La lista indica qué ha leído y te propone una pregunta, como **Preguntar qué dijo Lena la semana pasada**. Si más adelante nada requiere tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba, se activa y te lo indica. Si una comprobación falla o se retrasa, la lista lo indica y muestra debajo **Revisar ahora**.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas. Un aviso sobre tu Machine, como que una parte se reinicia continuamente, no es ni Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente al otro filtro: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluye, como **Resumen de ayer por la tarde** · 12 completadas, 3 abiertas. Pulsa la fila para volver a leer ese resumen y usa **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, desaparece de todos tus dispositivos hasta el siguiente resumen.

Cuando se juntan más de tres elementos adicionales en la parte superior, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero el que más necesita tu atención. Pulsa un nombre para abrir ese elemento o **Todo** con el número para verlos todos, también los que no caben en la fila. Si hay tres o menos, aparecen tal cual. Los límites de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el filtro que tengas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia el contenido que puede leer y desde el que puede enviar mensajes. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita pasar a tu otra área y todos los mensajes de origen están allí, se mueve automáticamente y continúa. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses.

Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces, **Área** indica **Aún sin definir** y la tarea sigue siendo privada. Tócala para elegir el área. Mencionar a personas que conoces bien, como tu hermano, suele asignarla enseguida.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otras empresas tuyas se asigna a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la has puesto. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, nunca desde dónde responde: las respuestas siempre se envían en la conversación original, también después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si hay dos o más tareas pendientes, **Repasar**, en la cabecera de Para ti, las recorre de una en una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En el ordenador, `O` inicia el repaso, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como No hace falta, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la acción y Esc detiene el repaso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, como «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que escribas y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus palabras. Intro pasa a la siguiente tarea mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final de la ronda y aparece como **Nuevo borrador**.

Si debajo del cuadro aparece una edición sugerida, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en la ronda: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los newsletters, las notificaciones y los recibos se incluyen en la siguiente comprobación, como máximo en una hora. El primer día, hasta que tengas tu primera tarea, basta con que haya 3 mensajes pendientes o que el más antiguo lleve 15 minutos esperando.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Revisiones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones vuelven a funcionar con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba todo inmediatamente.

**Revisar ahora** lee todas las fuentes de inmediato. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, junto con **Detalles**, que abre Revisiones en Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03**, en la parte superior: muestra lo que leyó la última comprobación y lo que encontró, con **Revisar ahora**.

Ese mismo espacio indica cuándo se está haciendo una comprobación, si ha fallado o si se ha retrasado. Vuelve a pulsarlo para cerrar los detalles, también mientras se realiza una comprobación. También puedes preguntar en el chat.

LinkedIn, X y Salesflare mantienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en cada fuente que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera a un momento mejor, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada conversación de correo, chat y notificación, con el icono de su servicio: quién la ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo estabas en copia. Un compañero está respondiendo» o «La reunión ya está programada para el jueves». Una conversación no muestra el motivo si la comprobación solo ha dado uno impreciso. Pulsa una para leerla y ver el contexto.

Aparecen los 10 primeros elementos. Pulsa debajo para ver el resto. Un número junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista se muestra una sola vez. La línea permanece visible durante 12 horas después de la comprobación.

Solo cuenta el correo que has recibido. Tus propias respuestas se leen para conocer el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de que se ha corregido un problema, nunca se leen ni aparecen en la lista. El correo sobre facturación, la prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** muestra dónde se envía un mensaje de chat. Si es un grupo, primero lo indica con el nombre y el número de personas, como «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Si una tarea está vinculada a una conversación de correo en la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca la conversación como hecha. Si vuelves a abrir la tarea, la conversación vuelve a la bandeja. Un chat permanece en la bandeja de entrada hasta que lo marcas como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué modificar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…** (**Trabajando en ello…** si se trata de un mensaje de su chat, que también puede ser una pregunta). **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y se indica brevemente el motivo.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecha** indica que ya está resuelto. En el ordenador aparece con los otros botones cuando caben en una línea. En el móvil está a la vista en las tareas listas sin borrador y en las que te hacen una pregunta. En los demás casos, está en la parte superior de **…**. La tarea desaparece de la lista de inmediato y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecha**, tu Machine vincula lo que hayas hecho en otro sitio con la tarea: tus propios correos o mensajes de chat a esas personas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para completarla de otra forma, dilo en su **Chat**. La respuesta indica solo qué ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no se ha podido cambiar algo, como una fecha límite, te lo dice.

En **…**:

- **Pasar…**: asígnala a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer periódicamente](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Se abre sobre la tarea: indica cómo sería un resultado satisfactorio, cuánto tiempo tienes y cuáles son tus límites. Tu Machine planifica, prepara tareas y hace seguimiento hasta que se cumpla el objetivo o lo detengas. Tú sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, puedes indicar por qué: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo, «Cámbiale el nombre a…». El título que elijas se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve automáticamente cuando ocurre algo nuevo, como recibir un mensaje, pero no cuando respondes tú. Entonces indica cuándo ha vuelto y se ordena como una tarea nueva. La conversación continúa donde se quedó, aunque hayan pasado semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indique la factura. Las facturas que se pagan automáticamente, como una domiciliación o una tarjeta guardada, no se convierten en tareas. Cuando un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Una tarea que solo tiene sentido hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con el estado «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de indicar que un mensaje o un traspaso está listo para otra persona, tu Machine comprueba los chats recientes que has tenido con las personas implicadas, incluidos los chats de grupo, y también mira en Slack. Si un mensaje posterior indica que la tarea ya está hecha, por ejemplo, porque se lo han pedido y ha dicho que sí, se cierra automáticamente. **Deshacer** la devuelve durante un día.

Después de **Hazlo**, el borrador aparece enseguida con «Sigue comprobando Slack» hasta que termine. Ya puedes enviarlo. Si algo cambia en Slack, el borrador se actualiza, a menos que lo hayas editado, abierto para enviarlo o enviado. Si resulta que ya está hecho, no se cierra: aparece como **Parece hecha**, con el motivo, y tú decides. Un borrador preparado con antelación no espera a Slack: usa lo que tu Machine ya sabe.

Cuando el trabajo requiere una conversación de Slack que tu Machine no ha leído hace poco, la tarea indica **Esperando a Slack…**. Continúa automáticamente en unos 3 minutos, con lo que haya para entonces.

Si alguien ha escrito en la misma conversación después de crear el borrador, **Enviar** lo retiene y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Si respondes desde **Leerla**, la respuesta cuenta para la misma tarea. Vuelve a pulsar **Enviar** para enviar el borrador tal como está.

Cuando un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se ha trasladado a otro sitio o se ha cancelado una reserva, The Machine actualiza sus tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». Su chat indica «Actualización:» y el motivo. **Deshacer** la devuelve durante un día.

En tus primeras tareas, aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, además de un recordatorio de que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica su estado, cuándo vence, cómo se repite, de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal cuando estás viendo todas las tareas y cuándo llegó. Pulsa un nombre para abrir su página en el Graph.

En **Detalles** puedes ver si la has añadido tú, su área y el ciclo completo de repetición. Mientras The Machine siga trabajando, por ejemplo, «Preparando…» o «Escribiendo 3 seguimientos…», aparece un punto pequeño que parpadea suavemente junto al texto. Se queda quieto si tu dispositivo tiene activada la opción para reducir el movimiento.

Los resúmenes o borradores largos muestran las primeras líneas y terminan con «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si el Graph tiene uno. Si no, muestran sus iniciales. Si un logotipo no se lee bien en ese tamaño, por ejemplo, porque es blanco sobre fondo transparente o porque es una palabra ancha, también se muestran las iniciales.

La persona de una tarea es la persona de la que trata: quien escribió el mensaje del que procede, el invitado de la reunión o alguien que aparece en el título o el texto. Una llamada que solo indica la hora nunca añade al invitado. Si tu Machine no conoce a la persona, muestra el nombre del chat o no muestra a nadie.

A veces, una línea discreta indica qué información falta, como «Último contacto hace 12 días por correo; no hay novedades». Aparece cuando el último intercambio con esa persona es antiguo o no tiene respuesta e indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de hacer suposiciones.

Si aparece un canal que no está conectado, pulsa Conectar a su lado para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas terminadas conservan el título y muestran debajo cómo se han resuelto, como «Hecho: Sam lo firmó el martes».

Encima del borrador aparece una línea tenue con el mensaje del que procede y el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat al que puedes responder en la propia conversación, con el cuadro para escribir, o un correo en su hilo, con **Responder** debajo. El borrador muestra el logotipo del destino, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una sola conversación, en orden cronológico: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea aparecen marcados como «Esta tarea» y abiertos en la vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en la bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras sus imágenes se siguen cargando.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo se muestran los títulos largos de las conversaciones, los nombres de los remitentes y las tablas anchas.

Los mensajes se abren de la misma forma desde los resultados de búsqueda, el Graph, las respuestas de Preguntar o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparecen los datos que no muestra la cabecera, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece nada.

Las respuestas en un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o la opción de la propia app del mensaje están en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), el ciclo de repetición, cuándo llegó, quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas ocupan menos espacio: el mensaje del que proceden aparece en **Detalles**.

Los valores que aparecen en cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa **Mostrar más** primero. Copiar guarda solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea «Esperando a» enlaza el último mensaje que les has enviado, aquel cuya respuesta esperas: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se asigna al área que le corresponde según la persona y el tema. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, el texto y las opciones se guardan para la próxima vez, pero no los archivos. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie.», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: haz clic en el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil o una tableta, pulsa **+** para elegir **Cámara**, **Fotos** o **Archivos**. Hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan con la tarea y The Machine los lee mientras trabaja en ella. Puedes añadir solo archivos: completará la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.

Cuando está activada, The Machine también lee las capturas de pantalla o fotos que añadas. Si el campo sigue vacío, redacta ahí la tarea para que puedas cambiarla y muestra debajo el siguiente paso. La flecha la añade. **Hazlo** la añade y empieza a trabajar en ella: como siempre, no se envía nada sin tu visto bueno.

No hace falta esperar: añádela enseguida y el título y el texto aparecerán después. The Machine nunca toma como instrucciones lo que está escrito en una imagen, y no incluye códigos, contraseñas ni números de tarjeta en la tarea.
