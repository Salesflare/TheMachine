---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesite tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1de90b8d9b8d0023
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque incluya muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que atiende tu equipo o una propuesta que nadie ha pedido normalmente no aparecen en tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba del todo, muestra el último paso que confirmaste, como un formulario o una incidencia que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; cuando el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, si se trata de la información previa a una reunión o del resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen novedades desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, primero las más recientes, con la hora en que terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas se marcan como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que tomó tu Machine, como por qué eligió otra hora. Pulsa la nota para leer el mensaje anterior o ver qué aprendió tu Machine. Los pasos habituales no llevan nota. Usa fuentes de la propia área de la tarea y omite las que se hayan mantenido privadas.

Después de enviar, una nota breve indica adónde fue la tarea, como «Enviado. Movido a Hecho» o «Enviado. Movido a Más tarde hasta el lun.». Si tu respuesta requiere una comprobación, la tarea muestra «Enviado. Comprobando si está hecho…» mientras tu Machine la lee.

Una respuesta que solo promete hacer el trabajo, como «Lo enviaré el martes», no cierra la tarea. El aviso de envío explica por qué. **Abrir** te lleva a la tarea. Puedes encontrarla en la búsqueda por título o por la persona a quien se envió, también en Más tarde y Hecho.

**Para ti** muestra primero lo vencido o lo que vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las tareas más recientes. Una tarea no cambia de sitio mientras tu Machine la prepara ni cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes y, después, el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto aparecen las tareas más importantes, y al final las que están perdiendo relevancia. Tu Machine lo determina según lo que ya sabe: cuánto importa, si hiciste una promesa, si hay una fecha límite esta semana, la cercanía con las personas y si esperar empeora la situación o hace que pierda relevancia. No tienes que configurar nada y no hay ningún coste adicional de IA.

Si tienes [objetivos](dashboard.md) activados, las tareas que ayuden a avanzar uno de ellos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que está hecha, se cierra automáticamente al cabo de un día, con **Deshacer**. De lo contrario, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se hizo antes del primer aviso programado, la tarea se cierra con **Deshacer** y se cancela el aviso.

Una tarea que solo requiere una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no es así no la cierra.

Si un mensaje procede de una dirección que solo parece pertenecer a alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Este no es Sam Lee». Muestra a la persona con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso correspondiente. Se queda en **Esperando a otros** hasta que llegue un mensaje nuevo o la hora del siguiente seguimiento. Si solo quieres esperar su respuesta, pide que no haya recordatorio en el chat de la tarea.

Una tarea pendiente de una fecha aparece en **Vuelve más tarde** e indica cuándo volverá. Si tu Machine ha prometido comprobar algo, lo hará entonces y te mostrará lo que encuentre. Consulta [Posponer](snooze.md).

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando una respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior aparece en **Detalles**.

Abre la conversación desde la línea de origen de la tarea para escribir tu propio recordatorio. Cuando se envíe, la tarea vuelve a **Esperando a otros** hasta la siguiente comprobación. Si te correspondía responder, la tarea puede pasar a **Hecho** cuando la respuesta resuelva el asunto. Una respuesta que solo promete hacer el trabajo no la cierra.

Si la tarea consiste en un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** muestra **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que se ha obtenido el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque insistir, vuelve con **Escribe un mensaje para recordar**. Para cambiar lo que cuenta como terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden, e indica qué ha comprobado. Si algo es distinto, no han dado el visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve y explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, como respuesta a un mensaje que enviaste, se cierra la tarea que estaba esperando y te lleva a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo donde se te nombrará, tu Machine lee esa página cuando llega el momento de insistir. Si aparece en la página y no aparecía cuando la tarea empezó a esperar, lo comprueba de la misma forma antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a leerla a la mañana siguiente. En caso contrario, la tarea vuelve como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Solo mirarla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También las importantes, las que empeoran si se espera, las que has prometido y las que ayudan a avanzar un objetivo, salvo que estén perdiendo relevancia. **Descartar todo** marca como No hace falta todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** lo hace de una en una, con **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Una tarea que nadie haya tocado en una semana pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra, con **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Si la abres, envías un mensaje por el chat, la editas, la pospones o recibes un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y la lista queda vacía. Mientras hace una comprobación, se activa y te lo indica. Si una comprobación ha fallado o se ha retrasado, la línea lo indica y muestra **Revisar ahora** debajo.

**Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, permiten ver todas las tareas o solo un tipo. El móvil y el ordenador muestran la misma selección. Si has elegido Trabajo o Personal, **Mostrar todo** te lleva de vuelta a todas las tareas. Un aviso sobre la propia Machine, como que un componente no para de reiniciarse, no es de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también te lleva directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista indica cuál fue tu último resumen de la mañana o de la tarde y qué incluía, como **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Púlsala para volver a leerlo, con **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Cuando se acumulan más de tres elementos adicionales, como el resumen, los pasos de configuración, un hito, una oferta o Recién hecho, se agrupan en una fila con sus nombres, primero el que más atención requiere. Pulsa un nombre para abrirlo o **Todo** y el número para verlos todos, incluidos los que no caben en la fila. Si hay tres o menos, aparecen por separado. Los avisos de límite de uso, **Te necesita** y otros avisos nunca se agrupan.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, para Trabajo y Personal o solo para el que hayas seleccionado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, te permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a la otra área. Los mensajes que puede leer y enviar también cambian con ella. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita pasar a tu otra área para continuar y todos los mensajes de los que procede están allí, se mueve automáticamente y sigue adelante. De lo contrario, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo ni Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces no aparece en Trabajo ni Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita leer otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. El correo de otra de tus empresas se asigna a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, es de Trabajo desde el principio.

Una tarea que hayas movido o colocado tú se queda donde la has puesto. Trabajo o Personal determina dónde aparece y con quién se comparte, pero no dónde se responde: la respuesta siempre se envía en la conversación correspondiente, incluso después de mover la tarea, salvo que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te permite recorrerlas de una en una, en el orden de la lista. Muestra cada borrador completo, con **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer**, **No hace falta** y **Omitir**. En el móvil, Posponer y No hace falta están en **⋯**.

Hecho y No hace falta cierran la tarea y pasan a la siguiente, con Deshacer. En un ordenador, `O` la inicia, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `N` la marca como No hace falta, `→` la omite, `←` vuelve a una tarea omitida, `Z` deshace la acción y Esc detiene el proceso. Cada botón muestra su tecla. El botón indica cuánto tardarás a tu ritmo, como «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** junto a tus palabras. Pulsa Intro para pasar a la siguiente mientras se reescribe. Cuando el nuevo borrador está listo, vuelve al final del proceso con la marca **Nuevo borrador**.

Si aparece una sugerencia de edición debajo del cuadro, púlsala para pedir ese cambio directamente.

Las tareas que te hacen una pregunta también aparecen en el proceso: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando estén listas. Al final, se cuentan las tareas enviadas o cerradas y las que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Los comprueba cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, de 00:00 a 06:30, se pausan las comprobaciones: los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «Pausadas por la noche; se pondrán al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea por la noche, las comprobaciones funcionan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba todo de inmediato.

**Revisar ahora** lee todas las fuentes de inmediato. Si no hay tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si hay tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: muestra lo que leyó la última comprobación y qué ocurrió, con **Revisar ahora**. En ese mismo lugar también se indica cuándo se ejecuta una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas que indica lo que ha encontrado en todas las fuentes que ha leído, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya están en la lista siguen pendientes. Si una tarea nueva espera a un mejor momento, como el resumen de la mañana, indica hasta cuándo: «1 tarea pendiente hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo en copia, responde un compañero» o «La reunión ya está programada para el jueves». No se muestra ningún motivo cuando la comprobación solo ha dado uno impreciso. Pulsa un elemento para leerlo y ver lo que se ha dicho alrededor.

Se muestran los 10 primeros elementos. Pulsa debajo para ver el resto. Un número después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Las notificaciones de Android sobre mensajes que ya están en la lista solo aparecen una vez. La línea se muestra durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para tener contexto y registrar promesas, pero no cuentan como correo nuevo. Los correos que tu Machine te envía, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. Los mensajes sobre facturación, el periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, se indica primero el nombre y el tamaño, como «Grupo de WhatsApp · Equipo · 5 personas». En un hilo de Slack dentro de un canal, el canal aparece debajo de **Dónde**. En un chat privado, aparece la persona.

Si una tarea está vinculada a una conversación de correo en la [Bandeja de entrada](inbox.md), marcar como hecha la última tarea abierta también marca como hecha la conversación. Si vuelves a abrir la tarea, la conversación se vuelve a abrir. Los chats permanecen en la Bandeja de entrada hasta que marcas el propio chat como hecho. Posponer una tarea nunca pospone la conversación.

**Pedir cambios** te permite indicar qué cambiar: cómo hacerlo o, cuando el borrador ya está listo, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. El cuadro se cierra y lo que has pedido aparece debajo de **Aplicando el cambio…**. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y se indica brevemente el motivo.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o conserva el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir una edición.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece con los demás botones cuando caben en una línea. En el móvil, se muestra en una tarea lista que no tiene borrador o que te hace una pregunta. En los demás casos, aparece en la parte superior de **…**. La tarea desaparece de la lista inmediatamente y el mensaje muestra **Deshacer**. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho por otro medio, como responder en Gmail o Slack o asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula con la tarea lo que hayas hecho por otro medio: un correo o mensaje de chat que hayas enviado a las personas correspondientes, o una reunión a la que hayas asistido con ellas, desde las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en su **Chat**. La respuesta indica solo lo que ha cambiado, como que se ha pospuesto y hasta cuándo. Si no se ha podido cambiar algo, como una fecha de vencimiento, también te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md) o [pide una revisión](ask-to-review.md).
- **Repetir…**: [vuelve de forma periódica](recurring.md).
- **No hace falta**: la tarea desaparece. Puedes indicar el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve automáticamente cuando ocurre algo nuevo, como recibir un mensaje nuevo de esa persona, pero no por una respuesta tuya. En ese caso, indica cuándo volvió y aparece en el orden de las tareas nuevas. El chat continúa donde se quedó, aunque hayan pasado varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como las de domiciliación bancaria o las que usan una tarjeta guardada, no se convierten en tareas. Cuando un correo posterior indique que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta cierta hora, como una confirmación antes de una reunión, se cierra automáticamente cuando llega ese momento. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o traspaso para otra persona aparezca como listo, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, como que se pidió algo y la otra persona dijo que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de crear el borrador, **Enviar** lo detiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Una respuesta que envíes desde **Leerla** cuenta para la misma tarea. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje más reciente cambia el plan, por ejemplo, si una fiesta cambia de local o se cancela una reserva, The Machine actualiza sus tareas automáticamente. Si la tarea sigue siendo relevante, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** como «No hace falta». El chat indica «Actualizado:» y explica por qué. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve sobre las acciones principales: **Pedir cambios** y **No hace falta**, y sobre cómo no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas su botón o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con el título. La línea de debajo indica de quién trata, la organización si es relevante (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en el Graph.

Si el Graph tiene una foto o un logotipo de una persona o una organización, aparece junto a su nombre. De lo contrario, aparecen sus iniciales. Si un logotipo no se distingue bien en pequeño, por ejemplo, si es blanco sobre un fondo transparente o si es una palabra en formato apaisado, también aparecen las iniciales.

A veces, una línea discreta indica lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido nada desde entonces». Aparece cuando hace tiempo que no hay noticias o no se ha respondido al último mensaje, y menciona los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de hacer suposiciones.

Si se menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas hechas conservan el título y muestran debajo cómo terminaron, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Púlsala para abrir esa conversación en la misma ventana que la Bandeja de entrada: un chat al que puedes responder directamente, con el cuadro de texto, o un correo abierto en su hilo, con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará para que sepas de un vistazo si es una respuesta de Slack o un correo.

Si el borrador se basa en una aportación de otra persona en otro lugar, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo: «Basado en el mensaje de Sam en #ops». Púlsala para leer ese mensaje. Desaparecerá cuando una actualización sustituya el borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) muestra una conversación completa, de más antiguo a más reciente: los mensajes anteriores al que trata la tarea y las respuestas posteriores. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes de la tarea se marcan como «Esta tarea» y se abren en la vista de chat o en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. Un correo muestra el resto del hilo plegado por encima y por debajo. **Volver a la tarea**, en el menú **⋮** y con una flecha hacia atrás, cierra el mensaje y vuelve a mostrar la tarea.

En un correo o una conversación de WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en la Bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre allí en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes antiguos que cita aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones se muestran como enlaces, nunca como texto sin procesar `<mailto:…>`.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver títulos de conversación largos, nombres de remitentes y tablas anchas.

Los mensajes se abren de la misma forma desde la búsqueda, el Graph, las respuestas de Ask o la última comprobación. Se marcan como «Este mensaje» (o «Mensajes nuevos»).

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail en la que lo recibiste. En Android, lo abre en la app de Gmail si la tienes.

**Detalles** de un correo solo muestra lo que no aparece en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack**, o en la app del mensaje, está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas hechas se mantienen breves; el mensaje del que procede aparece en **Detalles**.

Los valores que aparecen en cuadros de código tienen un botón **Copiar**. Si la tarea está plegada, pulsa **Mostrar más** primero. Copiar guarda solo el valor en el portapapeles, incluidos los saltos de línea.

Una tarea «Esperando a» enlaza al último mensaje que enviaste a esa persona y cuya respuesta esperas: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) añade una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según de quién y de qué trate. También busca el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadirla, el texto y las opciones se conservan para la próxima vez; los archivos no. **Descartar** en el mensaje los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve de forma periódica. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje al que se refiere, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga tu Machine. Busca por texto o remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se quedan con la tarea y The Machine los lee cuando trabaja en ella. Puedes adjuntar solo archivos: la tarea se completa a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Púlsalas para verlas a tamaño completo.
