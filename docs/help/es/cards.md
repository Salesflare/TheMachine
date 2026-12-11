---
title: Tareas
area: cards
summary: Una tarea por cada asunto que necesite tu atención, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 16c4c591d1581b94
---
Tu Machine lo lee todo y crea una tarea solo cuando algo requiere tu atención. Una tarea por asunto, por muchos mensajes que incluya.

## Dónde están las tareas

La página **Tareas** las agrupa así:

- **Recién hecho**: arriba, muestra un último paso que confirmaste, como un formulario o una incidencia, y que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también recibirás un aviso en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que tomes una decisión o respondas; si el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una elección, aparece una línea debajo del título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de un resumen de una reunión o del resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otros te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora de finalización, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen marcadas como **Parece hecha**.

Después de enviar, aparece una nota breve que indica adónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Si una respuesta solo promete hacer el trabajo, como «Lo enviaré antes del martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. Puedes buscar una tarea por su título o por la persona a quien se envió, también en Más tarde y Hecho.

En **Para ti**, primero aparecen las tareas vencidas o que vencen mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, de la más reciente a la más antigua. La tarea mantiene su sitio mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas vencidas o que vencen mañana o antes, y después el resto, de la más reciente a la más antigua. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Cuando un mensaje indica que ya está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo se hizo antes del primer aviso programado, la tarea se cierra y aparece **Deshacer**. El aviso se cancela.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, con una respuesta en Gmail o Slack, también se cierra automáticamente. Una respuesta que diga que hay un archivo adjunto cuando no lo hay no la cierra.

Si un mensaje viene de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba estos mensajes con la persona cuya dirección ya tienes, nunca con quien los ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, de una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la reactive. Lo mismo ocurre después de que respondas con una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. También indica quién tiene que responder.

Si la tarea depende de un resultado que tiene que entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje confirme el resultado. Entonces se cierra automáticamente y aparece el resultado y **Deshacer**. Si no llega nada cuando toca hacer seguimiento, la tarea vuelve a aparecer con la opción **Escribe un recordatorio breve** en el chat. Para cambiar qué cuenta como terminado, indícalo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en el hilo, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide, e indica qué ha comprobado. Si algo es distinto, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y explica por qué.

Si la respuesta de la otra persona ya aparece en otra tarea, como una respuesta suya, la tarea pendiente se cierra y enlaza a la otra, con **Deshacer**, para que una respuesta corresponda a una sola tarea.

Si el resultado va a aparecer en una página web pública mencionada en sus mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando toca hacer seguimiento. Si aparece ahí, pero no aparecía cuando la tarea empezó a esperar, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultarla a la mañana siguiente. Si no, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Una tarea sin novedades durante una semana pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades si no ha llegado ningún mensaje nuevo ni has hecho nada en ella, como enviar un mensaje en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que están a punto de enviarse se quedan en Para ti. **Descartar todo** marca todas las tareas de Más antiguos como innecesarias después de una sola confirmación, igual que **No hace falta** las marca de una en una. Aparece **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntar. Si no respondes en otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede generar una tarea con un siguiente paso concreto. Se generan como máximo tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada requiere tu atención, tu Machine descansa y deja la lista vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, aparece una línea que lo explica, con **Revisar ahora** debajo.

Los filtros **Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. En el móvil y el ordenador aparece la misma selección. Si tienes activado Trabajo o Personal, **Mostrar todo** te lleva de vuelta a la lista completa. Los avisos sobre tu Machine, como que un componente se reinicia continuamente, no son ni de Trabajo ni de Personal y solo aparecen en Todo.

La línea de arriba de la lista también te lleva directamente a la otra vista: si estás en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de arriba de la lista muestra el último resumen de la mañana o de la tarde y qué incluye, como **Resumen de ayer por la tarde** · 12 completadas, 3 abiertas. Púlsala para volver a leerlo y usa **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no tienes un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha completado hoy y lo que sigue pendiente, tanto en Trabajo como en Personal, o solo en la categoría que tengas seleccionada.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, te permite cambiarlo o quitarlo. Consulta [las tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, permite mover una tarea a tu otra área. También cambia lo que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área original.

Si una tarea necesita estar en tu otra área para continuar y todos los mensajes relacionados ya están allí, se mueve automáticamente y continúa. Si no, aparece **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que añadas sin elegir Trabajo o Personal se mueve automáticamente cuando se detecta dónde corresponde. Hasta entonces, no aparece en Trabajo ni en Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes relacionados. Si necesita leer otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otras empresas tuyas se asignan a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, se considera Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) sobre el trabajo, se considera Trabajo desde el principio.

Una tarea que hayas movido o asignado tú se queda siempre donde la hayas puesto. Trabajo o Personal determina dónde aparece y con quién se comparte, pero nunca dónde se responde: las respuestas siempre van a la conversación original, incluso después de mover la tarea, a menos que elijas otro método.

Una tarea Personal de este tipo sigue respondiéndose desde la dirección de trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, te permite ir pasando por ellas de una en una, en el orden de la lista. Muestra cada borrador completo y las opciones **Enviar**, **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

**Hecho** la marca como completada y pasa a la siguiente. Aparece Deshacer. En un ordenador, Enter envía lo que hay en pantalla, `C` pide cambios, `D` la marca como completada, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Enter (⌘Enter en un Mac) envía lo que has escrito y Esc vuelve a la tarea. La tarea muestra **Reescribiendo…** junto con tus indicaciones. Puedes pulsar Enter para pasar a la siguiente mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final del repaso, marcado como **Nuevo borrador**.

Las tareas que te hacen una pregunta también se incluyen en el repaso: **Responder** te permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se cuenta lo que se ha enviado o cerrado y lo que sigue preparándose.

## Revisar ahora

Tu Machine consulta cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, de 00:00 a 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30, para que las tareas estén listas antes del resumen de la mañana. En Conexiones, la sección de comprobaciones muestra «En pausa por la noche. Se pondrá al día a las 06:30». Si haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea durante la noche, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre comprueba todo de inmediato.

**Revisar ahora** consulta todas las fuentes de inmediato. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, con **Detalles**, que abre la sección Comprobaciones de Conexiones. Si tienes tareas abiertas, aparece arriba en un ordenador. Solo se muestra una línea breve mientras se está haciendo una comprobación, o si una ha fallado o se ha retrasado. También puedes preguntarle en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes consultadas, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva se deja para más adelante, por ejemplo, para el resumen de la mañana, indica hasta cuándo: «1 tarea pendiente hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación con el icono de su fuente, quién lo ha escrito, el asunto o las primeras palabras y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo estaba en copia; un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si el motivo indicado en la comprobación es demasiado impreciso, no aparece ninguno. Pulsa un elemento para leerlo junto con los mensajes relacionados.

Se muestran los primeros 10 elementos. Pulsa debajo para ver el resto. El número después de un nombre, como (3), indica cuántos mensajes nuevos hay en ese chat. Las notificaciones de Android sobre mensajes que ya aparecen en la lista solo se muestran una vez. La línea aparece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus propias respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que te envía The Machine, como el resumen de la mañana o un aviso de reparación, nunca se leen ni aparecen en la lista. Los correos sobre facturación, tu periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra su siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando haya un borrador listo, qué quieres cambiar en él. Si dejas algo escrito a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador aparece junto a los demás botones si caben en una línea. En el móvil está a la vista en una tarea preparada sin borrador o que te hace una pregunta. En los demás casos, aparece al principio del menú **…**. La tarea sale de la lista enseguida y aparece **Deshacer** en el mensaje. Desliza el mensaje para quitarlo o arrástralo con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has resuelto en otro sitio, por ejemplo, respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: tus correos o mensajes de chat a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal de la tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** elimina esa relación.

Para completar la tarea de otra forma, indícalo en su **Chat**. La respuesta solo menciona lo que ha cambiado, como el aplazamiento y hasta cuándo. Si no ha podido cambiar algo, como una fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con cierta frecuencia](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve a la lista una tarea cerrada. También vuelve a aparecer automáticamente cuando ocurre algo nuevo, como un mensaje nuevo de esa persona, pero no cuando respondes tú. Entonces indica cuándo ha vuelto a aparecer y se ordena como una tarea nueva. El chat sigue donde lo dejaste, aunque hayan pasado semanas.

Una factura que tengas que pagar personalmente, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica. Las facturas que se pagan automáticamente, como un recibo domiciliado o un cargo de una tarjeta guardada, no se convierten en tareas. Si un correo posterior confirma que se ha pagado, por ejemplo, porque quien lo envía confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente después de esa hora. Pasa a **Hecho / descartado** con la indicación «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o una tarea asignada a otra persona aparezca como lista, tu Machine comprueba los chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se les pidió algo y dijeron que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de crear el borrador, **Enviar** lo retiene y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal como está.

Cuando un mensaje nuevo cambie el plan, por ejemplo, porque una fiesta se ha trasladado a otro local o se ha cancelado una reserva, The Machine actualiza las tareas automáticamente. Si una tarea sigue siendo necesaria, se adapta al nuevo plan. Si ya no queda nada por hacer, pasa a **Hecho / descartado** con la indicación «No hace falta». En el chat aparece «Actualizado:» y el motivo. **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un breve consejo con las acciones principales: **Pedir cambios** y **No hace falta**, y un aviso de que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón correspondiente o pulsas ×.

El primer día, aparece un saludo en la parte superior de Tareas y se indica quién lleva más tiempo esperando tu respuesta. Esa respuesta se redacta primero para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica a quién afecta, la organización si corresponde (no solo porque la persona trabaje allí), el proyecto, Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno; si no, aparecen sus iniciales. Si el logotipo no se va a leer bien en ese tamaño, por ejemplo, si es blanco sobre fondo transparente o una marca denominativa ancha, también aparecen las iniciales.

A veces, una línea discreta indica lo que no se sabe, como «Último contacto hace 12 días por correo. No ha habido novedades desde entonces». Aparece cuando el último mensaje con esa persona es antiguo o no se ha respondido, y señala los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en vez de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa **Conectar**, que aparece al lado, para conectarlo.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea completada conserva el título y muestra debajo cómo terminó, como «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la bandeja de entrada: un chat que puedes responder directamente desde el chat, con el cuadro para escribir, o un correo abierto como hilo con **Responder** debajo. El borrador muestra el logotipo del lugar al que se enviará, para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en lo que alguien ha dicho en otro sitio, como una sugerencia de un compañero en Slack, aparece una línea que lo indica, como «Basado en un mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Los chats (Slack, WhatsApp, Telegram, Intercom…) aparecen como una sola conversación, en orden cronológico, desde el mensaje más antiguo: primero los mensajes anteriores al que trata la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y se abren en una vista, tanto en un chat como en un hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, en el menú **⋮**, marcado con una flecha hacia atrás, la cierra y deja la tarea a la vista.

En una conversación de correo o WhatsApp, usa el clip, pega una captura de pantalla en la respuesta o arrastra archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En un correo de texto sin formato, los mensajes anteriores que se citan aparecen plegados detrás de **•••**, como en Gmail. Púlsalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Lee y desplázate por un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para ver cómo se muestran los títulos largos de las conversaciones, los nombres de remitentes y las tablas anchas.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación, marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, lo abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparece lo que no indica el encabezado, como las direcciones completas de Cc, Bcc o una dirección distinta para responder. Si no hay nada que añadir, no aparece.

Una respuesta en un hilo de Slack también muestra lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia app aparece en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (pulsa cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas completadas ocupan poco espacio. El mensaje original aparece en **Detalles**.

Una tarea «Esperando a» incluye un enlace a tu último mensaje a esa persona, el que estás esperando: «Correo a Pat · mar».

## Crear una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) permite añadir una tarea para cualquier cosa. Al crearla, no se envía nada. Si no seleccionas **Trabajo** ni **Personal**, se asigna al área correspondiente según quién sea y de qué trate. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras la tarea antes de añadirla, el texto y las opciones se conservarán para la próxima vez. Los archivos, no. Pulsa **Descartar** en el mensaje para quitarlos.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo vie», «3 nov», «14:00» o «en 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con cierta frecuencia. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta 5 personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o remitente. Cada resultado indica de dónde viene, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, puedes hacer una foto con la cámara que aparece al lado. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar un archivo.

Los archivos se guardan con la tarea y The Machine los lee cuando trabaja en ella. Puedes crear una tarea solo con archivos: completa los datos a partir de un PDF o un archivo de texto. Las fotos aparecen como miniaturas. Púlsalas para verlas a tamaño completo.
