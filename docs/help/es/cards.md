---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesite tu atención, lista para que des el visto bueno. Esto es lo que significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 36b1e29d5b3c28a5
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque haya varios mensajes.

Un chat al que ya has respondido, una conversación de soporte que lleva tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba del todo, aparece el último paso que confirmaste, como un formulario o una incidencia, si se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo durante un día. También recibirás una notificación en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si no se puede continuar o usar el resultado sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de las notas para reuniones o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que llevan una semana sin novedades (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otros te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas finalizadas, de la más reciente a la más antigua, con la hora a la que se completaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen marcadas como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que tomó tu Machine, como el motivo por el que eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué aprendió tu Machine. Los pasos habituales no incluyen ninguna nota. Usa fuentes de la sección de la tarea y excluye las que se hayan marcado como privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, por ejemplo: «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lun.». Si hace falta comprobar tu respuesta, la tarea indica «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo prometa hacer el trabajo, como «Te lo envío el martes», mantiene la tarea abierta. La notificación de envío explica el motivo. **Abrir** te lleva a la tarea. Puedes buscarla por título o por el destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo que ya ha vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, las más recientes aparecen primero. Una tarea mantiene su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes y, después, el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

Justo después de lo que vence pronto, aparecen las tareas más importantes; las que van perdiendo sentido se quedan al final. Tu Machine lo decide según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, lo cercana que es tu relación con esas personas y si esperar puede empeorar la situación o hacer que pierda relevancia. No tienes que configurar nada y no hay costes adicionales de IA.

Si tienes [objetivos](dashboard.md) activados, una tarea que ayude a avanzar uno de ellos aparece antes que otras que no vencen pronto. Debajo se indica **Ayuda a:** y el objetivo correspondiente.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que ya está hecho, la tarea se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se terminó antes de la primera notificación programada, la tarea se cierra con **Deshacer** y se cancela la notificación.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que enviaste, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierran.

Si el mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a esa persona con su propia dirección, nunca con el nombre que usó. Tu Machine comprueba el mensaje con la persona cuya dirección ya tienes, nunca con quien lo escribió.

Una tarea que todavía depende de otra persona, por ejemplo, una revisión o una respuesta, indica **Esperando a:** y el paso correspondiente. Se queda en **Esperando a otros** hasta que llegue un mensaje nuevo o la hora del siguiente seguimiento. Si solo quieres esperar a que responda, pide que no te lo recuerde en el chat de la tarea.

Una tarea pendiente de una fecha aparece en **Vuelve más tarde** e indica cuándo volverá. Si tu Machine prometió comprobar algo, lo hará entonces y te mostrará el resultado. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas hecho una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. Indica a quién sigue esperando y muestra el botón **Escribe un mensaje para recordar**, que crea un borrador breve para que lo revises y envíes. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te tocaba responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo prometa hacer el trabajo la mantiene abierta.

Si una tarea consiste en obtener un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra como **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que se ha obtenido el resultado. Entonces se cierra automáticamente, muestra el resultado y aparece **Deshacer**. Si no llega a tiempo de hacer el seguimiento, vuelve con **Escribe un mensaje para recordar**. Para cambiar lo que se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden, y te indica qué ha comprobado. Si hay alguna diferencia, no dieron el visto bueno o aún está pendiente tu parte del intercambio, la tarea vuelve y explica el motivo.

Si la respuesta de la otra persona ya está en otra tarea, por ejemplo, una respuesta que le enviaste, se cierra la tarea pendiente y te lleva a esa otra tarea con **Deshacer**. Así, una sola respuesta genera una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine consultará esa página cuando llegue la hora de hacer el seguimiento. Si aparece ahí y no aparecía cuando la tarea empezó a esperar, lo comprobará del mismo modo antes de cerrarla. Solo leerá la página, como cualquier visitante, y nunca enviará nada.

Si el resultado no aparece en la página y la fecha límite aún no ha pasado, tu Machine volverá a consultarla a la mañana siguiente. De lo contrario, la tarea vuelve como antes, con el mensaje «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea que lleva una semana sin novedades pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no hay mensajes nuevos ni acciones tuyas, como enviar un mensaje por chat, editar o posponer la tarea. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si se espera, las que implican una promesa tuya y las que ayudan a avanzar un objetivo, salvo que estén perdiendo sentido. **Descartar todo** marca como No hace falta todas las tareas de Más antiguos después de una sola confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si algo cambia, la tarea vuelve a Para ti.

Una tarea que nadie ha tocado durante una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Al abrirla, enviar un mensaje por chat, editarla, posponerla o recibir un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto, hasta un máximo de tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y deja la lista vacía. Si está comprobando algo, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece en la línea, con **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como que un componente se reinicia continuamente, no es de Trabajo ni de Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica el último resumen de la mañana o de la tarde y lo que cuenta, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leer el resumen, con **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Cuando se acumulan ahí más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se pliegan en una fila con sus nombres, primero lo que más necesita tu atención. Pulsa un nombre para abrir ese elemento o **Todo** y su número para abrirlos todos, incluidos los que no caben en la fila. Si hay tres o menos, se muestran tal cual. Los avisos de límites de uso, **Te necesita** y otros avisos nunca se pliegan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto en Trabajo como en Personal, o solo en la opción que hayas filtrado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrirlo. En **Detalles**, **Proyecto** permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

En **Detalles**, **Área** mueve una tarea a la otra área. También cambia lo que puede leer y enviar. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita la otra área para continuar y todos los mensajes de origen están allí, se mueve automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Si creas una tarea sin elegir Trabajo o Personal, se moverá automáticamente cuando encuentre el área que le corresponde. Hasta entonces, no aparece en Trabajo ni en Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de la otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas van a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia enviado a tu dirección de trabajo, es Personal desde el principio.

El trabajo que recibes en una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la hayas puesto. Trabajo o Personal determina dónde aparece la tarea y con quién se comparte, nunca adónde responde: la respuesta siempre se envía donde está la conversación, también después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite revisarlas una a una, en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente. Puedes deshacerlo. En el ordenador, `O` inicia el repaso, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` marca la tarea como hecha, `S` la pospone, `N` la marca como No hace falta, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la última acción y Esc detiene el repaso. Cada botón muestra su tecla. El botón indica cuánto se tarda a tu ritmo, por ejemplo, «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto con tus indicaciones. Intro te permite seguir mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del repaso con la marca **Nuevo borrador**.

Si aparece una sugerencia de cambio debajo del cuadro, púlsala para solicitar ese cambio directamente.

Las tareas que te hacen una pregunta también se incluyen en el repaso: **Responder** permite contestarla. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes cuando haya 40 pendientes o cuando el más antiguo de una persona lleve 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, entre las 00:00 y las 06:30, las comprobaciones se pausan: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin usarla. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones dentro de Conexiones. Si tienes tareas abiertas, pulsa **Comprobado 10:03** en la parte superior: verás qué leyó en la última comprobación y qué resultados hubo, con **Revisar ahora**.

En ese mismo lugar también se indica cuándo se está haciendo una comprobación, si ha fallado o si se ha retrasado. Vuelve a pulsarlo para cerrar los detalles, incluso mientras se realiza una comprobación. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que encontró en todas las fuentes que leyó, por ejemplo, «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya están en tu lista siguen pendientes. Si una tarea nueva se guarda para un momento más adecuado, como el resumen de la mañana, se indica hasta cuándo: «1 tarea guardada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo escribió, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estabas en copia, otra persona del equipo está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo impreciso, el hilo no muestra ninguno. Pulsa uno para leerlo y ver lo que se dijo a su alrededor.

Se muestran los primeros 10. Pulsa debajo para ver el resto. El número que aparece junto a un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya aparece en la lista solo se muestra una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que The Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. Los correos sobre la facturación, el periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, lo indica primero con su nombre y el número de personas, por ejemplo, «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack de un canal, aparece el canal debajo de **Dónde**. En un chat privado, aparece la persona.

Si una tarea está vinculada a una conversación de correo en la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca la conversación como hecha. Si vuelves a abrir la tarea, la conversación vuelve a aparecer. Los chats se quedan en la Bandeja de entrada hasta que marques el chat como hecho. Posponer una tarea nunca pospone su conversación.

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, lo encontrarás cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde estaba y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y tus indicaciones aparecen debajo de **Aplicando el cambio…** (**Trabajando en ello…** si se trata de un mensaje de su chat, que también podría ser una pregunta). **Enviar** vuelve a aparecer con el borrador nuevo, que sustituye al anterior. Si no se puede aplicar el cambio, se mantiene el borrador anterior y aparece una explicación breve.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o quédate con el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o solicitar un cambio.

**Marcar como hecho** indica que ya está resuelto. En el ordenador, aparece junto a los demás botones si caben en una línea. En el móvil, está a la vista en las tareas listas que no tienen borrador o que te hacen una pregunta. En los demás casos, aparece en la parte superior de **…**. La tarea sale de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo hiciste en otro sitio, por ejemplo, respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula lo que hiciste en otro sitio con la tarea: tus propios correos o mensajes de chat a esas personas, o una reunión a la que asististe con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Si quieres que se haga de otra manera, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no se ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md) o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve periódicamente](recurring.md).
- **Encárgate de esto**: delega el resultado completo, no solo este paso. Se abre encima de la tarea: explica qué se considera un buen resultado, cuánto tiempo hay y cuáles son tus límites. Tu Machine planifica, prepara tareas y hace seguimiento hasta conseguirlo o hasta que lo detengas. Tú sigues aprobando cada envío. Consulta [Objetivos](dashboard.md).
- **No hace falta**: la tarea desaparece. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre** en **Detalles** para cambiarle el nombre. También puedes pedirlo en el chat, por ejemplo, «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve automáticamente cuando ocurre algo nuevo, como recibir un mensaje nuevo de esa persona, pero no cuando respondes tú. En ese caso, indica cuándo volvió y aparece ordenada como nueva. El chat continúa donde se quedó, aunque hayan pasado varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en la factura. Las facturas que se pagan automáticamente, como las de domiciliación bancaria o las que tienen una tarjeta guardada, no se convierten en tareas. Cuando un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la devuelve durante un día.

Una tarea que solo tenga sentido hasta una hora concreta, como confirmar algo antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la devuelve durante un día.

Antes de que un mensaje o un traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y hace que Slack los lea. Si un mensaje posterior indica que la tarea ya está hecha, por ejemplo, porque se lo pidieron y la otra persona dijo que sí, se cierra automáticamente. **Deshacer** la devuelve durante un día.

Después de pulsar **Hazlo**, el borrador aparece al momento, con el mensaje «Comprobando Slack» hasta que termine la comprobación. Ya puedes enviarlo. Si algo cambia en Slack, el borrador se actualiza, salvo que lo hayas editado, abierto para enviarlo o enviado. Si resulta que la tarea ya está hecha, no se cierra: aparece como **Parece hecha**, con el motivo, y tú decides qué hacer. Si el borrador se preparó antes, espera a que Slack termine la comprobación.

Si otra persona ha escrito en la misma conversación después de que se preparara el borrador, **Enviar** lo retiene y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Vuelve a pulsar **Enviar** para enviar el borrador tal cual.

Cuando un mensaje más reciente cambia los planes, por ejemplo, si una fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza las tareas automáticamente. Las que siguen siendo necesarias se adaptan a los nuevos planes. Las que ya no requieren ninguna acción pasan a **Hecho / descartado** como «No hace falta». Su chat indica «Actualizado:» y el motivo. **Deshacer** las devuelve durante un día.

En tus primeras tareas aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas el botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida e indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica en qué estado está, cuándo vence, si se repite, de quién trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, Personal cuando se muestran todas las tareas y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

En **Detalles** aparecen si la añadiste tú, su área y el intervalo completo de repetición. Mientras The Machine sigue trabajando en ella, por ejemplo, si indica «Preparando…» o «Escribiendo 3 mensajes de seguimiento…», aparece un punto pequeño que parpadea suavemente junto al texto. Se queda quieto si el dispositivo tiene activada la opción para reducir el movimiento.

Los resúmenes y borradores largos muestran las primeras líneas y terminan en «…». **Mostrar más** abre el resto.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. De lo contrario, muestran sus iniciales. Los logotipos que no se verían bien a ese tamaño, como uno blanco sobre fondo transparente o una marca ancha, también muestran la inicial.

La persona de una tarea es aquella de la que trata: quien escribió el mensaje de origen, la persona invitada a la reunión o alguien que se menciona en el título o el texto. Una llamada que solo indica una hora nunca incluye a la persona invitada. Si tu Machine no conoce a esa persona, muestra el nombre del chat o no muestra a nadie.

A veces, aparece una línea discreta que indica lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido nada desde entonces». Aparece cuando hace tiempo que no hay noticias de esa persona o la última respuesta está pendiente, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa Conectar al lado para abrir esa conexión.

El título indica lo que hay que hacer y solo cambia cuando cambia la tarea. Las tareas hechas mantienen el título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat que puedes responder como conversación, con el cuadro de texto, o un correo abierto como hilo, con **Responder** debajo. El borrador muestra el logotipo del destino para que veas al momento si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que dijo alguien en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, de los mensajes más antiguos a los más recientes: primero los mensajes anteriores al que dio lugar a la tarea y, después, las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, igual que en la app.

Los mensajes relacionados con la tarea se marcan como «Esta tarea» y aparecen abiertos, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade los mensajes más antiguos. En un correo, el resto del hilo aparece plegado arriba y abajo. **Volver a la tarea**, con una flecha hacia atrás en el menú **⋮**, cierra la conversación y vuelve a mostrar la tarea.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o suelta archivos en la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Se marcan como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app Gmail si la tienes instalada.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas en Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no se muestra.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o la app del mensaje aparece en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), si se repite, cuándo llegó y quién la añadió, tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas ocupan poco espacio; el mensaje de origen aparece en **Detalles**.

Los valores que aparecen en sus propios cuadros de código incluyen el botón **Copiar**. Si la tarea está plegada, pulsa primero **Mostrar más**. Copiar añade solo el valor al portapapeles, incluidos los saltos de línea.

Una tarea que indica «Esperando a» enlaza con el último mensaje que le enviaste a esa persona y cuya respuesta estás esperando: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en el ordenador, **+** en el móvil o `N`) crea una tarea sobre cualquier asunto. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que le corresponde según quién y qué sean el tema. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, la próxima vez encontrarás el texto y las opciones tal como los dejaste. Los archivos no se guardan. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie.», «3 nov», «14:00» o «en 2 horas». También puedes escribirlo en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo envió y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o suelta archivos en el formulario. En el móvil, la cámara que aparece al lado sirve para hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. Puedes añadir solo archivos: la tarea se completa a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
