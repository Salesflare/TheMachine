---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4e30b1f0ec21e727
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque haya varios mensajes.

## Dónde aparecen las tareas

La página **Tareas** las organiza así:

- **Recién hecho**: arriba del todo, muestra el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que toques **Entendido**, como máximo un día. También te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o un resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero tienes que decidir algo o responder; cuando el trabajo no puede continuar o usarse sin algo que solo tú tienes, como un precio, un dato o una decisión, debajo del título se indica qué falta), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de un informe para una reunión o del resumen diario, indica que solo tienes que leerlo, sin hacer nada (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades en una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso depende de otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que prometiste y lo que otras personas te prometieron. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, empezando por la más reciente, con la hora de finalización, por ejemplo, «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen como **Parece hecha**.

Después de enviar algo, aparece una nota breve que indica adónde ha ido la tarea, por ejemplo, «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Si la respuesta solo promete hacer el trabajo, como «Te lo envío el martes», la tarea sigue abierta: «Enviado. Sigue abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está atrasado o vence mañana o antes, luego las preguntas de tu Fleet, después los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, lo más reciente aparece primero. La tarea conserva su posición mientras tu Machine la prepara y cuando se completa: solo cambia su marca. En los demás grupos abiertos, primero aparecen las tareas atrasadas o que vencen mañana o antes, y luego el resto, empezando por las más recientes. La barra lateral mantiene el mismo orden.

**Parece hecha** significa que tu Machine ve que está terminada, como «PR #3451 fusionada», pero aún no se ha cerrado. **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si aparece en un mensaje, se cierra sola al cabo de un día y muestra **Deshacer**. En caso contrario, espera a que toques **Marcar como hecha**.

Una tarea que ya has resuelto por tu cuenta, por ejemplo, respondiendo en Gmail o Slack, también se cierra sola. Si una respuesta dice que se adjunta un archivo cuando no es así, la tarea no se cierra.

Si un mensaje procede de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». La muestra con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba estos mensajes con la persona de la dirección que ya tienes, nunca con quien los ha escrito.

Si una tarea sigue pendiente de otra persona, por ejemplo, porque tiene que revisarla o responder, muestra ese paso en **Esperando a:**. Aparece plegada en **Esperando a otros**, encima de Vuelve más tarde, hasta que un mensaje nuevo la recupere. Lo mismo ocurre después de que hayas hecho una pregunta: vuelve a aparecer la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha vencido. También indica quién tiene que responder.

Si la tarea consiste en esperar un resultado de otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no la cierra: se queda en **Esperando a otros** hasta que un mensaje indique que ya tienes el resultado. Entonces se cierra sola y muestra el resultado y **Deshacer**. Si no llega nada para cuando toque reclamarlo, vuelve a aparecer con **Escribe un recordatorio breve** en su chat. Para cambiar qué se considera terminado, díselo en el chat.

Antes de cerrar la tarea, tu Machine comprueba el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que enviaste. Solo la cierra si coinciden e indica qué ha comprobado. Si hay alguna diferencia, se han saltado tu visto bueno o tu parte del intercambio sigue pendiente, la tarea vuelve a aparecer y explica por qué.

Si la respuesta ya aparece en otra tarea, por ejemplo, porque es una respuesta a un mensaje que les enviaste, se cierra la tarea pendiente y te lleva a la otra. También muestra **Deshacer**, para que una respuesta dé lugar a una sola tarea.

Si el resultado va a aparecer en una página web pública que se menciona en los mensajes, como un artículo en el que aparecerá tu nombre, tu Machine consulta esa página cuando llega el momento de reclamarlo. Si el resultado aparece en la página y no aparecía cuando la tarea empezó a estar pendiente, lo comprueba del mismo modo antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si el resultado no aparece en la página y aún no ha llegado la fecha límite, tu Machine vuelve a consultarla a la mañana siguiente. En caso contrario, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Si una tarea no tiene novedades durante una semana, pasa de Para ti a **Más antiguos**, para que las tareas nuevas aparezcan primero cuando vuelvas después de unos días. No hay novedades cuando no se recibe ningún mensaje nuevo y no haces nada en la tarea, como enviar un mensaje por el chat, editarla o posponerla. Con solo abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. **Descartar todo** marca como no necesarias todas las tareas de Más antiguos después de una confirmación, igual que **No hace falta** las marca una a una. Puedes usar **Deshacer**. Si una tarea recibe novedades, vuelve a Para ti.

Si nadie toca una tarea durante una semana, pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y muestra **Deshacer**. **Mantener** la conserva y no vuelve a preguntarlo. Si no respondes durante otra semana, pasa plegada a Vuelve más tarde y deja de contar en el número del icono de la app y en el resumen de la mañana. Al abrirla, enviar un mensaje por el chat, editarla, posponerla o recibir un mensaje nuevo, vuelve a aparecer.

Una vez por semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto, hasta tres por semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba las fuentes, se activa y te lo indica. Si falla una comprobación o se retrasa, la línea lo indica y muestra **Revisar ahora**.

Las opciones **Todo**, **Trabajo** y **Personal**, en la parte superior de la barra lateral, muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma opción. Si está activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Los avisos sobre tu Machine, como una pieza que se reinicia constantemente, no son de Trabajo ni de Personal. Solo aparecen en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, toca **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y las tareas que incluye, por ejemplo, **Resumen de ayer por la tarde** · 12 hechas, 3 abiertas. Tócala para volver a leerlo. Puedes usar **Copiar** para pegarlo donde quieras. Cuando lo abras o toques su **×**, aparecerá en todos tus dispositivos hasta que llegue el siguiente resumen.

Si no hay ningún resumen reciente, se muestra **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal o solo de la opción que hayas elegido.

Las tareas de un proyecto muestran su nombre debajo del título. Tócalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, permite mover una tarea a tu otra área. También cambian con ella las fuentes que puede leer y desde las que puede enviar mensajes. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita estar en tu otra área para continuar y todos los mensajes relacionados ya están allí, se mueve sola y sigue adelante. En caso contrario, muestra **Mover a Trabajo**, y no se mueve hasta que lo toques. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve sola cuando encuentra el área que le corresponde. Hasta entonces no aparece ni como Trabajo ni como Personal, y sigue siendo privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te pregunta con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas marcado como Personal cuenta como Personal. Los mensajes de otras empresas tuyas se asignan a las tareas de esa empresa. Si la tarea trata de tu vida personal, como un familiar que escribe a tu dirección de trabajo, se considera Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente en WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) de trabajo, se considera Trabajo desde el principio.

Una tarea que hayas movido o asignado tú siempre se queda donde la pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero no adónde se envía la respuesta: siempre se responde en la conversación correspondiente, incluso después de moverla, salvo que elijas otra opción.

Las tareas Personales siguen respondiendo desde la dirección de trabajo a la que llegó el correo y nunca aparecen en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos tareas pendientes o más, **Repasar**, en el encabezado de Para ti, te permite revisarlas una por una siguiendo el orden de la lista. Muestra el borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

**Hecho** la marca como terminada y pasa a la siguiente. Puedes usar Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como hecha, `S` la pospone, `→` la omite y Esc detiene el repaso. El encabezado indica cuánto tardarás a tu ritmo, por ejemplo, «unos 2 min».

**Pedir cambios** muestra un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en un Mac) envía lo que has escrito y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** con tus palabras. Puedes pasar a la siguiente mientras se prepara la nueva versión. Cuando el nuevo borrador está listo, vuelve a aparecer al final del repaso con la marca **Nuevo borrador**.

Las tareas que te hacen una pregunta también aparecen en el repaso: **Responder** te permite contestar. Las tareas que todavía se están preparando se añaden cuando están listas. Al final, se cuentan las tareas enviadas o cerradas y las que siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba los mensajes recibidos cuando hay 40 pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en el plazo de una hora.

Por la noche, entre las 00:00 y las 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban todos juntos a las 06:30 para que las tareas estén listas antes del resumen de la mañana. En Conexiones, las comprobaciones indican «En pausa por la noche. Se pondrá al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en un chat o tocas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, toca la línea de tu Machine para verla, con **Detalles**, que abre Comprobaciones en Conexiones. Si tienes tareas abiertas, en el ordenador aparece en la parte superior. La línea breve solo aparece mientras se hace una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea encima de tus tareas con lo que ha encontrado en todas las fuentes consultadas, por ejemplo, «Se han comprobado 13 mensajes a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». Solo se refiere a esa comprobación. Las tareas que ya estaban en tu lista siguen igual. Si una tarea nueva se queda esperando un momento más oportuno, como el resumen de la mañana, indica hasta cuándo: «1 tarea en espera hasta mañana a las 08:30».

Toca la línea para ver cada hilo de correo, chat y notificación, con el icono de su fuente: quién lo ha escrito, el asunto o las primeras palabras, y la tarea nueva o el motivo por el que no hacía falta crear una, como «Solo en copia, un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación solo dio un motivo impreciso, el hilo no muestra ningún motivo. Toca uno para leerlo y ver lo que se dijo a su alrededor.

Se muestran los 10 primeros. Toca debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya está en la lista solo aparece una vez. La línea permanece visible durante 12 horas después de la comprobación.

Solo cuenta el correo que te han enviado. Tus respuestas se leen para tener en cuenta el contexto y las promesas, pero no cuentan como correo nuevo. Los correos que te envía The Machine, como el resumen de la mañana o un aviso de una reparación, nunca se leen ni se muestran en la lista. El correo sobre la facturación, el periodo de prueba o una invitación sí se lee con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, junto a **Posponer**. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

**Pedir cambios** indica qué quieres cambiar: cómo hacerlo o, cuando ya hay un borrador, qué cambiar en él. Si dejas el texto a medias, seguirá ahí cuando vuelvas. **Cancelar** lo borra.

**Marcar como hecha** indica que ya está resuelta. En un ordenador aparece junto a los demás botones cuando caben en una sola línea. En un móvil, está a la vista en las tareas listas que no tienen borrador o que te hacen una pregunta. En los demás casos, aparece en la parte superior del menú **…**. La tarea desaparece de la lista al momento y el mensaje muestra **Deshacer**. Desliza el mensaje o arrástralo fuera con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, por ejemplo, respondiendo en Gmail o Slack o asistiendo a una reunión? Durante un día después de tocar **Marcar como hecha**, tu Machine vincula con la tarea lo que hiciste en otro sitio: el correo o mensaje de chat que enviaste a las personas correspondientes o una reunión a la que asististe con ellas, en las cuentas de Trabajo o Personal de esa tarea. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para hacerlo de otra manera, indícalo en el **Chat** de la tarea. La respuesta menciona solo lo que ha cambiado, por ejemplo, que se ha pospuesto y hasta cuándo. Si no ha podido cambiar algo, como la fecha de vencimiento, te lo dice.

En **…**:

- **Pasar…**: asígnasela a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: [vuelve a aparecer con una frecuencia determinada](recurring.md).
- **No hace falta**: la quita de la lista. Si quieres, elige un motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Toca el título o **Nombre**, en **Detalles**, para cambiarlo. También puedes pedírselo en el chat, por ejemplo, «Cámbiale el nombre a…». Se mantiene el título que elijas.

**Reabrir** recupera una tarea cerrada. También vuelve a aparecer sola si pasa algo nuevo, como recibir un mensaje nuevo de esa persona, pero no si respondes tú. Indica cuándo ha vuelto y se ordena como nueva. La conversación sigue donde se quedó, incluso después de varias semanas.

Una factura que tengas que pagar tú, sea del país que sea, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. Las facturas que se pagan automáticamente, como las domiciliaciones o las que se abonan con una tarjeta guardada, no se convierten en tareas. Cuando un correo posterior indica que se ha pagado, por ejemplo, si el remitente confirma que ha recibido el pago, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Una tarea que solo sea relevante hasta una hora determinada, como una confirmación antes de una reunión, se cierra sola cuando pasa esa hora. Pasa a **Hecho / descartado** con la marca «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de que un mensaje o traspaso para otra persona aparezca como listo, tu Machine comprueba los chats recientes que has tenido con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo pidieron y dijo que sí, la tarea se cierra sola. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo retiene y muestra «No se ha enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para mandar el borrador tal como está.

Si un mensaje nuevo cambia el plan, por ejemplo, porque una fiesta se traslada a otro sitio o se cancela una reserva, The Machine actualiza las tareas correspondientes. Las que siguen siendo necesarias se adaptan al nuevo plan. Las que ya no requieren ninguna acción pasan a **Hecho / descartado** con la marca «No hace falta». El chat indica «Actualización:» y explica el motivo. **Deshacer** las recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**. También te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece para siempre cuando usas el botón correspondiente o pulsas ×.

El primer día, en la parte superior de Tareas te damos la bienvenida y te indicamos quién lleva más tiempo esperando una respuesta tuya. Esa respuesta se prepara primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica a quién se refiere, la organización cuando corresponde (no solo porque alguien trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Toca un nombre para abrir su página en Graph.

Los nombres y las organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, muestran sus iniciales. Los logotipos que no se leen bien en pequeño, como los blancos sobre fondo transparente o los logotipos de texto anchos, también muestran la inicial.

A veces, aparece una línea discreta para indicar lo que no se sabe, como «Último contacto hace 12 días por correo; no ha habido nada más». Se muestra si hace tiempo que no hay noticias o si la última comunicación sigue sin respuesta. También indica los canales que no están conectados, como WhatsApp. Tu Machine te dice lo que no sabe en vez de hacer suposiciones.

Si se menciona un canal que no está conectado, **Conectar**, junto a él, permite conectarlo.

El título indica lo que hay que hacer y solo cambia cuando eso cambia. Las tareas terminadas conservan su título y muestran debajo cómo terminaron, por ejemplo, «Hecho: Sam lo firmó el martes».

Encima del borrador, una línea tenue indica de qué mensaje procede, junto al logotipo del servicio. Tócala para abrir la conversación en la misma ventana que la bandeja de entrada: si es un chat, puedes responder desde ahí y aparece el cuadro para escribir. Si es un correo, se muestra el hilo y **Responder** debajo. El borrador muestra el logotipo del destinatario, para que sepas enseguida si vas a responder en Slack o por correo.

Si el borrador depende de lo que haya dicho otra persona en otro sitio, como una sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en un mensaje de Sam en #ops». Tócala para leer el mensaje. Desaparece cuando una actualización sustituye ese borrador.

Los chats de Slack, WhatsApp, Telegram, Intercom y otros servicios se muestran como una sola conversación, en orden cronológico: primero aparecen los mensajes anteriores al que originó la tarea y después las respuestas. En WhatsApp, Telegram y Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea se marcan como «Esta tarea» y aparecen abiertos en la vista, en el chat y en el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. El correo muestra el resto del hilo plegado encima y debajo. **Volver a la tarea**, en el menú **⋮** y marcado con una flecha hacia atrás, cierra la conversación y vuelve a la tarea.

Si la conversación está en tu bandeja de entrada, **Abrir en la bandeja de entrada**, en el menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados aparecen plegados detrás de **•••**, como en Gmail. Tócalo para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato como `<mailto:…>`.

Puedes leer y desplazarte por un correo mientras se cargan las imágenes.

Los mensajes se abren del mismo modo desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparecen marcados como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la esquina superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes.

En **Detalles** de un correo solo aparece la información que no se muestra en el encabezado, como las direcciones completas de Cc, Cco o una dirección de respuesta distinta. Si no hay nada más que añadir, no aparece esta opción.

Las respuestas de los hilos de Slack también muestran lo que se dijo antes de que empezara el hilo. **Abrir en Slack** o abrir el mensaje en su propia app está disponible en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área de la tarea (toca uno para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas ocupan menos espacio. El mensaje que las originó aparece en **Detalles**.

Una tarea que indique que está esperando a alguien enlaza tu último mensaje con esa persona, que es lo que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para lo que quieras. Al crearla no se envía nada. Si no eliges **Trabajo** ni **Personal**, se asigna al área que corresponda por la persona y el asunto. También busca el correo al que da seguimiento, aunque sea antiguo.

Si cierras el formulario antes de añadir la tarea, la próxima vez aparecerán el texto y las opciones que elegiste. Los archivos no se guardan. **Descartar**, en el mensaje, los elimina.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas». También puedes hacerlo en tu propio idioma. El icono del calendario muestra opciones rápidas y **Elegir fecha**.
- **Se repite**: vuelve a aparecer con una frecuencia determinada. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula hasta cinco personas o empresas relacionadas con la tarea.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro que tenga The Machine. Busca por texto o por remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: toca el clip, pega una captura de pantalla o arrastra archivos al formulario. En un móvil, la cámara que aparece al lado te permite hacer una foto. Puedes añadir hasta cinco archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Toca × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. También puedes adjuntar archivos sin añadir nada más: la tarea se completa a partir de un PDF o un archivo de texto. Las fotos aparecen como imágenes pequeñas. Tócalas para verlas a tamaño completo.
