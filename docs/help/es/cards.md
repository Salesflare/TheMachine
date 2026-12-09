---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Descubre qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 847134ee9ae0ee93
---
Tu Machine lee todo lo nuevo y solo crea una tarea cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

## Dónde están las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba del todo, un último paso que confirmaste, como enviar un formulario o resolver un problema, se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisamos en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita que decidas o respondas; si el trabajo no puede continuar o usarse sin algo que solo tienes tú, como un precio, un dato o una decisión, aparece una línea bajo el título que lo explica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de un resumen para una reunión o el resumen diario, una línea que indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no tienen nada nuevo desde hace una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, empezando por la más reciente, con la hora a la que se completaron, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen marcadas como **Parece hecha**.

Después de enviar algo, una nota breve indica adónde ha ido la tarea, por ejemplo: «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Vuelve más tarde hasta el lunes». Si una respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. Busca tareas por título o por destinatario, también en Vuelve más tarde y Hecho.

En **Para ti**, primero aparecen las tareas vencidas o que vencen mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, primero aparecen las más recientes. La tarea mantiene su sitio mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los otros grupos abiertos, primero aparecen las vencidas o que vencen mañana o antes, y después el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que ya está terminada, como «PR #3451 fusionada», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si el mensaje las muestra, se cierran solas al cabo de un día y aparece **Deshacer**. Si no, esperan a que pulses **Marcar como hecho**.

Una tarea que ya hayas resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra sola. Una respuesta que diga que se ha adjuntado un archivo cuando no es así no la cierra.

Si un mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La persona aparece con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Si una tarea sigue pendiente de otra persona, como una revisión o una respuesta, indica **Esperando a:** y el paso pendiente. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que llega un mensaje nuevo y vuelve a aparecer. Lo mismo pasa después de que devuelvas una pregunta: la tarea vuelve a aparecer la mañana anterior a la fecha límite, el mismo día si la fecha límite es más tarde, o a la mañana siguiente si ya ha pasado. También indica de quién sigue pendiente.

Si la tarea consiste en esperar un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje muestre el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada cuando toque hacer el seguimiento, vuelve a aparecer con **Escribe un recordatorio breve** en el chat. Para cambiar lo que cuenta como terminado, díselo en el chat.

Antes de cerrarla, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coincide e indica qué ha comprobado. Si hay alguna diferencia, no han esperado a que dieras el visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer y explica el motivo.

Si la respuesta ya aparece en otra tarea, por ejemplo, en una respuesta que les enviaste, la tarea pendiente se cierra y te lleva a la otra. Aparece **Deshacer**, para que una respuesta resuelva una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerás, tu Machine consulta la página cuando llega el momento de hacer el seguimiento. Si aparece el resultado y no estaba ahí cuando la tarea empezó a esperar, lo comprueba de la misma manera antes de cerrar la tarea. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, vuelve a consultar la página a la mañana siguiente. Si no, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea no tiene nada nuevo en una semana, pasa de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. No hay nada nuevo si no hay mensajes nuevos ni actividad tuya en la tarea, como un mensaje en el chat, una edición o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** lo hace de una en una. Aparece **Deshacer**. Si hay novedades en una tarea, vuelve a Para ti.

Si nadie toca una tarea durante una semana, aparece una vez la pregunta **¿Aún hace falta?**. **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes en otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Si la abres, escribes en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga tareas abiertas puede recibir una tarea con un siguiente paso concreto, como máximo tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si una comprobación falla o se retrasa, lo indica en la línea y aparece **Revisar ahora** debajo.

Los botones **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Un aviso sobre tu Machine, como que una pieza no deja de reiniciarse, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el nombre de tu último resumen de la mañana o de la tarde y lo que incluye, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leer el resumen y pulsa **Copiar** para pegarlo donde quieras. Cuando lo abras o pulses su **×**, aparecerá en todos tus dispositivos hasta el siguiente resumen.

Si no hay ningún resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la opción que hayas filtrado.

Las tareas de un proyecto muestran el nombre del proyecto debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia de área aquello que puede leer y enviar. **Deshacer**, en la nota, la devuelve a su área anterior.

Si una tarea necesita tu otra área para continuar y todos los mensajes relacionados están ahí, se mueve automáticamente y sigue adelante. Si no, aparece **Mover a Trabajo** y no se mueve nada hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra su sitio. Hasta entonces, no aparece como Trabajo ni Personal y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita leer otros mensajes de tu otra área, te lo pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los correos de otra de tus empresas van a las tareas de esa empresa. Una tarea sobre tu vida personal, como un mensaje de tu familia a tu dirección de trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero nunca dónde responde: la respuesta siempre se envía donde está la conversación, incluso después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección de trabajo a la que llegó el correo. Nunca aparece en un Fleet de trabajo ni en el Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar**, en el encabezado de Para ti, te las muestra de una en una y en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Posponer** y **Omitir**. En un ordenador, Intro envía lo que aparece en pantalla, `S` pospone, `→` omite y Esc detiene el proceso. El encabezado indica cuánto se tarda a tu ritmo, por ejemplo, «unos 2 min».

Al final, cuenta lo que se ha enviado o cerrado y lo que sigue preparándose.

Las tareas que te hacen una pregunta no se incluyen: necesitan tu respuesta, no que pulses un botón.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes nuevos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Las comprobaciones se pausan por la noche, de 00:00 a 06:30. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30, para que tus tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausado por la noche. Se pondrá al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o tocas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, aparece arriba en el ordenador. Ahí solo se muestra una línea breve mientras se está haciendo una comprobación o si ha fallado o se ha retrasado. También puedes pedirlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de las tareas con lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «Comprobados 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera al momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea retenida hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, junto al icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta ninguna, como «Solo en copia, responde otra persona del equipo» o «La reunión ya está programada para el jueves». Si la comprobación solo encontró un motivo impreciso, no se muestra ningún motivo para el hilo. Tócalo para leerlo y ver qué se dijo antes y después.

Se muestran los primeros 10. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Las notificaciones de Android de mensajes que ya aparecen en la lista solo se muestran una vez. La línea permanece durante 12 horas después de la comprobación.

Solo cuenta el correo que recibes. Tus respuestas se leen para tener contexto y detectar promesas, pero no cuentan como correo nuevo. Tu Machine nunca lee ni muestra los correos que te envía, como el resumen de la mañana o un aviso de reparación. El correo sobre la facturación, el periodo de prueba o una invitación se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, con **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué hay que cambiar: cómo hacerlo o, cuando haya un borrador listo, qué modificar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

**Marcar como hecho** indica que ya está resuelta. En un ordenador, aparece con los otros botones cuando caben en la misma línea. En el móvil, se ve en una tarea lista que no tiene borrador o que te hace una pregunta; en los demás casos, está al principio de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se conserva.

¿Lo has resuelto en otro sitio, como respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de pulsar **Marcar como hecho**, tu Machine relaciona lo que has hecho en otro sitio con la tarea: tus correos o mensajes de chat a las personas correspondientes, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, díselo en el **Chat** de la tarea. La respuesta solo indica qué ha cambiado, por ejemplo, si se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha límite, te lo dice.

En **…**:

- **Pasar…**: asígnasela a alguien del equipo, a [Claude Code o Codex](hand-to-agent.md), o [pide una revisión](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo: «Cámbiale el nombre a…». Tu título se conserva.

**Reabrir** vuelve a abrir una tarea cerrada. También vuelve a aparecer automáticamente si pasa algo nuevo, como un mensaje nuevo de esa persona, pero no si eres tú quien responde. Entonces indica cuándo volvió a aparecer y se ordena como una tarea nueva. El chat continúa donde se quedó, aunque hayan pasado varias semanas.

Una factura que tengas que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que indica la factura. No se crean tareas para facturas con pagos automáticos, como una domiciliación o una tarjeta guardada. Si un correo posterior indica que se ha pagado, por ejemplo, si quien lo envió confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo sea pertinente hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente cuando pasa esa hora. Se mueve a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de indicar que un mensaje o un traspaso para otra persona está listo, tu Machine comprueba tus chats recientes con quienes participan, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque alguien lo pidió y la otra persona aceptó, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si alguien escribe en la misma conversación después de que se haya creado el borrador, **Enviar** lo retiene: «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra el mensaje con **Leerla** y **Rehacer para este mensaje**. Pulsa **Enviar** otra vez para enviar el borrador tal cual.

Si un mensaje más reciente cambia el plan, por ejemplo, porque la fiesta se ha trasladado a otro sitio o se ha cancelado una reserva, The Machine actualiza las tareas por su cuenta. Si una tarea sigue siendo pertinente, se adapta al nuevo plan. Si ya no hay nada que hacer, se mueve a **Hecho / descartado** como «No hace falta», su chat indica «Actualizado:» y explica el motivo, y **Deshacer** la recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, la parte superior de Tareas te da la bienvenida y te dice quién lleva más tiempo esperando una respuesta tuya. Esa respuesta se prepara primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién se trata, la organización si corresponde (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en el Graph.

Los nombres y las organizaciones muestran una foto o un logotipo si aparece en el Graph. Si no, muestran sus iniciales. Si un logotipo no se distingue bien en tamaño pequeño, por ejemplo, porque es blanco sobre fondo transparente o porque es una marca denominativa alargada, también se muestran las iniciales.

A veces aparece una línea discreta que indica lo que se desconoce, como «Último contacto hace 12 días por correo; nada desde entonces». Se muestra cuando ha pasado mucho tiempo desde el último contacto o aún no se ha respondido. También indica los canales que no están conectados, como WhatsApp. Tu Machine dice lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, **Conectar**, a su lado, abre esa conexión.

El título indica qué hay que hacer y solo cambia si eso cambia. Una tarea terminada conserva el título y muestra debajo cómo terminó, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede y muestra el logotipo del servicio. Tócala para leer el hilo. El borrador muestra el logotipo del destino para que veas enseguida si es una respuesta de Slack o un correo.

Si el borrador se basa en algo que alguien ha dicho en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye el borrador.

Los chats de Slack, WhatsApp, Telegram, Intercom y otros servicios se muestran como una sola conversación, empezando por los mensajes más antiguos: primero los mensajes anteriores al que originó la tarea y después las respuestas. En WhatsApp, Telegram y Signal, tus mensajes aparecen a la derecha, como en la app. El mensaje relacionado con la tarea lleva la marca «Esta tarea» y se muestra abierto. **Mostrar mensajes anteriores** añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo.

Los mensajes también se abren de la misma manera desde la búsqueda, el Graph, las respuestas de Ask o la última comprobación, con la marca «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail** abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparece lo que no muestra su encabezado, como las direcciones completas de las personas en copia o en copia oculta, o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece nada.

Las respuestas de un hilo de Slack también muestran lo que se dijo antes de que empezara el hilo. El enlace de una tarea a su propio mensaje también lo abre aquí, con **Abrir en Slack** en la parte inferior.

**Detalles** muestra el nombre, el proyecto y el área, que puedes tocar para cambiarlos, la última nota y el resultado de un agente de programación. El título abre el chat. Una tarea terminada se muestra de forma resumida; el mensaje que la originó aparece en **Detalles**.

Una tarea que indica «Esperando a» enlaza al último mensaje que enviaste a esa persona, el que estás esperando que responda: «Correo para Pat · mar».

## Crear una tarea

**Nueva tarea**, debajo de **Buscar** en el ordenador, el botón **+** en el móvil o `N`, crea una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda según la persona y el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si la cierras antes de añadirla, el texto y las opciones se conservarán para la próxima vez; los archivos no. **Descartar**, en el mensaje, los elimina.

- **Vence**: escribe un día o una hora, por ejemplo, «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas». También puedes usar tu idioma. El icono del calendario ofrece opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula a las personas o empresas relacionadas, hasta 5.
- Icono de mensaje: adjunta el mensaje relacionado, como un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o por quien lo haya enviado. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, puedes hacer una foto con la cámara que aparece al lado. Puedes añadir hasta 5 archivos, igual que en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. También puedes usar solo archivos: completa la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
