---
title: Tareas
area: cards
summary: Una tarea por cada cosa que necesita tu atención, lista para que des el visto bueno. Qué significa cada parte de una tarea.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c9763afd4876ec72
---
Tu Machine lee todo lo nuevo y crea una tarea solo cuando algo necesita tu atención. Una tarea por asunto, aunque abarque muchos mensajes.

Un chat al que ya has respondido, una conversación de soporte que gestiona tu equipo o una propuesta que nadie ha pedido suelen quedarse fuera de tu lista.

## Dónde están las tareas

La página **Tareas** las agrupa:

- **Recién hecho**: arriba aparece el último paso que confirmaste, como un formulario o una incidencia, que se completó mientras no estabas. Se queda ahí hasta que pulses **Entendido**, como máximo un día, y también te avisa en el móvil.
- **Para ti**: todo lo que está pendiente de ti, primero lo que vence mañana o antes. Cada tarea indica **Preparada** (hay un borrador o resultado listo, y **Hazlo** o **Enviar** lo lleva a cabo), **Te necesita** (primero necesita una decisión o una respuesta tuya; si el trabajo no puede avanzar o utilizarse sin algo que solo tú tienes, como un precio, un dato o una elección, una línea bajo el título lo indica), **Preparando…** (tu Machine está trabajando en ello) o, en el caso de una reunión informativa o del resumen diario, una línea que indica que solo tienes que leerlo, sin nada que hacer (**Hecho** lo quita de la lista).
- **Más antiguos**: tareas plegadas que no han tenido novedades durante una semana (más abajo).
- **Esperando a otros**: tareas plegadas cuyo siguiente paso le corresponde a otra persona (más abajo).
- **Vuelve más tarde**: tareas pospuestas, mensajes que [se envían más tarde](send-later.md) y tareas sin respuesta a **¿Aún hace falta?** (más abajo).
- **Promesas**: lo que has prometido y lo que otras personas te han prometido. Consulta [Promesas](promises.md).
- **Hecho / descartado**: todas las tareas terminadas, de la más reciente a la más antigua, con la hora a la que se terminaron, como «Hecho hace 5 minutos». Las tareas que parecen terminadas ya aparecen como **Parece hecha**.

A veces, una tarea preparada incluye una nota breve sobre una decisión que ha tomado tu Machine, por ejemplo, por qué ha elegido otra hora. Pulsa la nota para leer el mensaje anterior o ver qué ha aprendido tu Machine. Los pasos habituales no incluyen nota. Usa fuentes de la misma área que la tarea y omite las que se mantienen privadas.

Después de enviar, una nota breve indica adónde ha ido la tarea, como «Enviado. Se ha movido a Hecho» o «Enviado. Se ha movido a Más tarde hasta el lunes». Si la respuesta solo promete hacer el trabajo, como «Lo enviaré el martes», la tarea sigue abierta: «Enviado. Se ha mantenido abierta». **Abrir** te lleva a la tarea. La búsqueda encuentra tareas por título o por destinatario, también en Más tarde y Hecho.

**Para ti** muestra primero lo que está vencido o vence mañana o antes, después las preguntas de tu Fleet, luego los seguimientos de un tablero y, por último, el resto. Dentro de cada grupo, de lo más reciente a lo más antiguo. La tarea mantiene su posición mientras tu Machine la prepara y cuando se termina: solo cambia su marca. En los demás grupos abiertos, primero aparece lo que está vencido o vence mañana o antes, y después el resto, de lo más reciente a lo más antiguo. La barra lateral mantiene el mismo orden.

Después de lo que vence pronto, aparecen las tareas más importantes y, al final, las que están perdiendo relevancia. Tu Machine lo decide según lo que ya sabe: cuánto importa, si has hecho una promesa, si hay una fecha límite esta semana, la relación que tienes con esas personas y si esperar puede empeorar las cosas o hacer que pierdan relevancia. No tienes que configurar nada y no supone un coste adicional de IA.

Si tienes [objetivos](dashboard.md) activados, las tareas que ayudan a avanzar en uno de ellos aparecen antes que las demás que no vencen pronto, con **Ayuda a:** y el objetivo debajo.

**Parece hecha** significa que tu Machine ha encontrado indicios de que el trabajo está terminado. Mientras siga abierta, **Reabrir** la devuelve a tu lista y tu Machine aprende de ello. Estas tareas nunca aparecen como atrasadas. Si un mensaje indica que está terminada, se cierra automáticamente al cabo de un día y aparece **Deshacer**. Si no, espera a que pulses **Marcar como hecho**.

Si un mensaje indica que el trabajo ya estaba terminado antes de la primera notificación programada, la tarea se cierra y aparece **Deshacer**. La notificación se cancela.

Una tarea que solo necesita una respuesta se cierra automáticamente cuando tu Machine lee la respuesta que has enviado, por ejemplo, en Gmail o Slack. Un emoji por sí solo o una respuesta que diga que se adjunta un archivo cuando no hay ninguno no la cierra.

Si un mensaje llega de una dirección que solo se parece a la de alguien que conoces, como sam@acme-corp.example en lugar de sam@acmecorp.example, la tarea lo indica claramente: «Esta persona no es Sam Lee». Muestra a quien lo ha enviado con su propia dirección, nunca con el nombre que ha usado. Tu Machine comprueba el mensaje con la persona de la dirección que ya tienes, nunca con quien lo ha escrito.

Una tarea que sigue pendiente de otra persona, como una revisión o una respuesta, indica el paso con **Esperando a:**. Se queda en **Esperando a otros**, plegada sobre Vuelve más tarde, hasta que un mensaje nuevo la reactive.

Lo mismo ocurre después de que hayas respondido con una pregunta: la tarea vuelve la mañana anterior a la fecha límite, en la fecha límite si es más tarde ese mismo día o a la mañana siguiente si ya ha pasado. Indica de quién sigue esperando respuesta y muestra el botón **Escribe un mensaje para recordar**: un borrador breve que puedes revisar y enviar. El resumen anterior está en **Detalles**.

Si la tarea consiste en esperar un resultado que debe entregar otra persona, como un contrato firmado, **Detalles** lo muestra en **Hecho cuando**. Enviar tu parte no cierra la tarea: se queda en **Esperando a otros** hasta que un mensaje indique que se ha recibido el resultado. Entonces se cierra automáticamente y muestra el resultado y **Deshacer**. Si no llega nada cuando toca hacer seguimiento, vuelve a aparecer con **Escribe un mensaje para recordar**. Para cambiar qué se considera terminado, indícalo en el chat.

Antes de cerrar la tarea, tu Machine compara el resultado con lo acordado en la conversación, como el precio, el texto o el enlace que has enviado. Solo la cierra si coinciden e indica qué ha comprobado. Si algo es distinto, se han saltado tu visto bueno o tu parte de un intercambio sigue pendiente, la tarea vuelve a aparecer e indica el motivo.

Si la respuesta ya está en otra tarea, por ejemplo, una respuesta a un mensaje que has enviado, se cierra la tarea que estaba esperando y enlaza con la otra. Aparece **Deshacer**, para que una respuesta solo genere una tarea.

Si el resultado se publicará en una página web pública que se menciona en los mensajes, como un artículo donde aparecerás, tu Machine consulta la página cuando toca hacer seguimiento. Si aparece publicado y no lo estaba cuando la tarea empezó a esperar, también lo comprueba antes de cerrarla. Solo lee la página, como cualquier visitante, y nunca envía nada.

Si no aparece publicado y aún no ha llegado la fecha límite, vuelve a consultar la página a la mañana siguiente. En los demás casos, la tarea vuelve a aparecer como antes, con «Comprobado» o «No se ha podido abrir» y la página en el chat.

Las tareas sin novedades durante una semana pasan de Para ti a **Más antiguos**, para que las nuevas aparezcan primero cuando vuelvas después de unos días. Se considera que no hay novedades si no hay ningún mensaje nuevo ni has hecho nada en la tarea, como enviar un mensaje en el chat, editarla o posponerla. Abrirla no cuenta.

Las tareas urgentes, las que vencen pronto y las que tienen un envío en curso se quedan en Para ti. También se quedan ahí las importantes, las que empeoran si esperas, las que has prometido y las que ayudan a un objetivo, a menos que estén perdiendo relevancia. **Descartar todo** marca como innecesarias todas las tareas de Más antiguos tras una confirmación, igual que **No hace falta** lo hace de una en una. Aparece **Deshacer**. Si algo nuevo ocurre en una tarea, vuelve a Para ti.

Si nadie ha interactuado con una tarea durante una semana, te pregunta una vez: **¿Aún hace falta?** **No hace falta** la cierra y aparece **Deshacer**. **Mantener** la conserva y no vuelve a preguntarte. Si no respondes durante otra semana, se pliega en Vuelve más tarde y deja de contar para el número del icono de la app y el resumen de la mañana. Si la abres, envías un mensaje en el chat, la editas, la pospones o llega un mensaje nuevo, vuelve a aparecer.

Una vez a la semana, un proyecto que se haya quedado parado y no tenga nada pendiente puede generar una tarea con un siguiente paso concreto. Como máximo, tres a la semana. Consulta [Proyectos](projects.md).

Cuando nada necesita tu atención, tu Machine descansa y la lista queda vacía. Mientras comprueba si hay novedades, se activa y te lo indica. Si falla una comprobación o se retrasa, la línea lo indica y muestra **Revisar ahora**.

Los filtros **Todo**, **Trabajo** y **Personal** de la parte superior de la barra lateral muestran todas las tareas o solo las de un tipo. El móvil y el ordenador muestran la misma selección. Si tienes activado Trabajo o Personal, **Mostrar todo** vuelve a mostrar todas las tareas. Una alerta sobre tu Machine, como que un componente se reinicia continuamente, no es ni de Trabajo ni Personal y solo aparece en Todo.

La línea de la parte superior de la lista también permite cambiar directamente a la otra opción: en **Solo personal**, pulsa **Trabajo** o **Mostrar todo**.

La fila de la parte superior de la lista muestra el último resumen de la mañana o de la tarde y lo que incluía, como **Resumen de ayer por la tarde** · 12 terminadas, 3 abiertas. Pulsa la fila para volver a leer ese resumen y usa **Copiar** para pegarlo donde quieras. Cuando lo abres o pulsas su **×**, aparece en todos tus dispositivos hasta el siguiente resumen.

Si no hay un resumen reciente, aparece **Hoy hasta ahora**: lo que se ha hecho hoy y lo que sigue pendiente, tanto de Trabajo como de Personal, o solo de la opción seleccionada.

Las tareas de un proyecto muestran el nombre del proyecto bajo el título. Púlsalo para abrir el proyecto. **Proyecto**, en **Detalles**, permite cambiarlo o quitarlo. Consulta [Tareas de un proyecto](projects.md#a-project-s-to-dos).

**Área**, en **Detalles**, mueve una tarea a tu otra área. También cambia a qué mensajes puede acceder y desde dónde puede enviar. **Deshacer** en la nota la devuelve a su área anterior.

Si una tarea necesita acceder a tu otra área para avanzar y todos los mensajes de los que procede están allí, se mueve automáticamente y continúa. Si no, muestra **Mover a Trabajo** y no se mueve hasta que lo pulses. Una tarea que hayas añadido sin elegir Trabajo o Personal se mueve automáticamente cuando encuentra el área que le corresponde. Hasta entonces no aparece en Trabajo ni en Personal y se mantiene privada.

Una tarea siempre puede leer los mensajes de los que procede. Si necesita otros mensajes de tu otra área, te lo pide con **Usar este correo para esta tarea**. Un buzón de trabajo que hayas etiquetado como Personal cuenta como Personal. Los correos de otra de tus empresas van a las tareas de esa empresa. Una tarea sobre tu vida personal, como un familiar que escribe a tu dirección del trabajo, es Personal desde el principio.

El trabajo que te llega a una cuenta personal, como un cliente por WhatsApp, un pedido en tu buzón personal o una [promesa](promises.md) relacionada con el trabajo, es de Trabajo desde el principio.

Las tareas que muevas o coloques tú siempre se quedan donde las pongas. Trabajo o Personal determina dónde aparece una tarea y con quién se comparte, pero no dónde se responde: la respuesta siempre se envía en la conversación original, también después de moverla, a menos que elijas otra opción.

Una tarea Personal de este tipo sigue respondiendo desde la dirección del trabajo a la que llegó el correo y nunca aparece en un Fleet de trabajo ni en Graph del equipo.

Si tienes dos o más tareas pendientes, **Repasar** en el encabezado de Para ti te las muestra de una en una y en el orden de la lista, con cada borrador completo y las opciones **Enviar** o **Hazlo**, **Pedir cambios**, **Hecho**, **Posponer** y **Omitir**.

Hecho marca la tarea como terminada y pasa a la siguiente. Aparece Deshacer. En un ordenador, Intro envía lo que aparece en pantalla, `C` pide cambios, `D` la marca como terminada, `S` la pospone, `→` la omite y Esc detiene el recorrido. El botón indica cuánto se tarda a tu ritmo, como «2 min». No se envía nada hasta que lo apruebes.

**Pedir cambios** abre un cuadro en lugar de los botones. Ctrl+Intro (⌘Intro en Mac) envía lo que escribas y Esc vuelve a la tarea. Después, la tarea muestra **Reescribiendo…** con tus indicaciones. Puedes pulsar Intro para seguir mientras se reescribe. Cuando el nuevo borrador está listo, vuelve a aparecer al final del recorrido, marcado como **Nuevo borrador**.

Si debajo del cuadro se sugiere un cambio, púlsalo para pedirlo directamente.

Las tareas que te hacen una pregunta también aparecen en el recorrido: **Responder** permite contestar. Las tareas que aún se están preparando se añaden cuando están listas. Al final, se indica cuántas tareas se han enviado o cerrado y cuántas siguen preparándose.

## Revisar ahora

Tu Machine lee cada fuente cada pocos minutos, de día y de noche. Los mensajes nuevos de WhatsApp, Telegram y Signal llegan en unos 15 segundos. Comprueba lo que ha llegado cuando hay 40 mensajes pendientes o cuando el mensaje más antiguo de una persona lleva 15 minutos esperando. Los boletines, las notificaciones y los recibos se incluyen en la siguiente comprobación, en menos de una hora.

Por la noche, desde las 00:00 hasta las 06:30, las comprobaciones se pausan. Los mensajes nuevos se siguen leyendo y guardando, y se comprueban juntos a las 06:30, para que las tareas estén listas antes del resumen de la mañana. En Comprobaciones, dentro de Conexiones, aparece «Pausadas por la noche. Se pondrán al día a las 06:30». Si por la noche haces clic, escribes o te desplazas por la app, escribes en el chat o pulsas una tarea, las comprobaciones se reanudan con normalidad hasta que lleves una hora sin actividad. **Revisar ahora** siempre inicia una comprobación al momento.

**Revisar ahora** lee todas las fuentes al momento. Si no tienes tareas abiertas, pulsa la línea de tu Machine para verla, junto con **Detalles**, que abre Comprobaciones dentro de Conexiones. Si tienes tareas abiertas, pulsa **Comprobado a las 10:03** en la parte superior: muestra lo que se ha leído en la última comprobación y el resultado, junto con **Revisar ahora**. En ese mismo sitio se indica cuándo se ejecuta una comprobación, si ha fallado o si se ha retrasado. También puedes preguntarlo en el chat.

LinkedIn, X y Salesflare tienen su propio ritmo.

## Última comprobación

Después de una comprobación que haya leído mensajes nuevos, aparece una línea sobre tus tareas con lo que ha encontrado, de todas las fuentes consultadas, como «13 mensajes comprobados a las 16:11 · sin tareas nuevas» o «· 2 tareas nuevas». La línea solo se refiere a esa comprobación: las tareas que ya estaban en tu lista siguen pendientes. Si una tarea nueva espera al momento adecuado, como el resumen de la mañana, indica hasta cuándo: «1 tarea aplazada hasta mañana a las 08:30».

Pulsa la línea para ver cada hilo de correo, chat y notificación, con el icono del servicio correspondiente: quién ha escrito, el asunto o las primeras palabras, y la tarea que ha generado o por qué no hacía falta crear una, como «Solo estaba en copia; un compañero está respondiendo» o «La reunión ya está programada para el jueves». Si la comprobación no ha encontrado un motivo claro, el hilo no muestra ninguno. Pulsa uno para leerlo y ver el contexto de la conversación.

Se muestran los 10 primeros resultados. Pulsa debajo para ver el resto. El número que aparece después de un nombre, como (3), indica cuántos mensajes nuevos tiene ese chat. Una notificación de Android sobre un mensaje que ya está en la lista solo aparece una vez. La línea se muestra durante 12 horas después de la comprobación.

Solo se cuentan los correos que recibes. Tus respuestas se leen para entender el contexto y las promesas, pero no cuentan como correo nuevo. Nunca se leen ni se muestran los correos que te envía The Machine, como el resumen de la mañana o un aviso de reparación. Los correos sobre facturación, tu periodo de prueba o una invitación se leen con normalidad.

## Los botones

Una tarea muestra el siguiente paso, como **Hazlo**, **Redactar respuesta** o **Revisar y enviar**, y tiene **Posponer** al lado. Consulta [Hazlo](do-it.md) y [Posponer](snooze.md).

En **Revisar y enviar**, la línea **Para** indica adónde se envía un mensaje de chat. Si es un grupo, primero aparece el nombre y el número de personas, como «Grupo de WhatsApp · Equipo · 5 personas». Si es un hilo de Slack en un canal, el canal aparece debajo de **Dónde**. En un chat privado aparece la persona.

Si una tarea está vinculada a una conversación de [Bandeja de entrada](inbox.md), posponerla también pospone la conversación. Al marcar como terminada la última tarea abierta, la conversación también se marca como terminada. Si vuelves a abrir la tarea o cancelas la pausa, la conversación vuelve a aparecer.

**Pedir cambios** permite indicar qué quieres cambiar: cómo hacerlo o, cuando el borrador ya está listo, qué modificar. Si dejas el texto a medio escribir, seguirá ahí cuando vuelvas. **Cancelar** lo descarta.

Después de **Guardar cambios**, la tarea se queda donde está y mantiene a la vista el borrador actual, atenuado y abierto tal como lo dejaste. Lo que has pedido aparece debajo de **Aplicando el cambio…**, en el mismo cuadro donde lo escribiste. **Enviar** vuelve a aparecer con el nuevo borrador, que sustituye al anterior. Si no se puede aplicar el cambio, se conserva el borrador anterior y se indica brevemente el motivo.

Un borrador preparado puede ofrecer **Otro enfoque** debajo. Ábrelo para leer el segundo borrador o conserva el primero. Consulta [Hazlo](do-it.md) para saber cómo usar el segundo borrador o pedir un cambio.

**Marcar como hecho** indica que ya está resuelto. En un ordenador, aparece con los demás botones cuando caben en una línea. En el móvil, se ve en las tareas listas sin borrador y en las que te hacen una pregunta. En los demás casos está en la parte superior de **…**. La tarea desaparece de la lista al momento y aparece **Deshacer** en el mensaje. Desliza el mensaje o arrástralo con el ratón para cerrarlo antes. El cambio se mantiene.

¿Lo has hecho en otro sitio, como al responder en Gmail o Slack o al asistir a una reunión? Durante un día después de **Marcar como hecho**, tu Machine vincula a la tarea lo que hayas hecho en otro sitio: el correo o mensaje de chat que has enviado a las personas implicadas, o una reunión a la que hayas asistido con ellas, en las cuentas de Trabajo o Personal correspondientes. No aparece en la tarea. Forma parte de tu [exportación de conocimientos](knowledge-export.md). **Deshacer** o **Reabrir** lo elimina.

Para que se haga de otra manera, indícalo en el **Chat** de la tarea. La respuesta solo menciona lo que ha cambiado, como una pausa y hasta cuándo. Si no se ha podido cambiar algo, como una fecha de vencimiento, te lo indica.

En **…**:

- **Pasar…**: asígnala a un compañero, a [Claude Code o Codex](hand-to-agent.md), o [pide a alguien que la revise](ask-to-review.md).
- **Repetir…**: la tarea [vuelve periódicamente](recurring.md).
- **No hace falta**: la tarea desaparece. Si quieres, indica el motivo: **No es relevante**, **Datos incorrectos** o **Ya resuelto**. Tu Machine aprende de ello.

Pulsa el título o **Nombre**, dentro de **Detalles**, para cambiarlo. También puedes pedirlo en el chat, por ejemplo: «Cámbiale el nombre a…». El título se mantiene.

**Reabrir** devuelve una tarea cerrada a la lista. También puede volver automáticamente cuando ocurre algo nuevo, como recibir un mensaje de esa persona, pero no por una respuesta tuya. Cuando vuelve, se indica cuándo ha sido y se ordena como nueva. El chat continúa donde lo dejaste, aunque hayan pasado semanas.

Una factura que tienes que pagar tú, de cualquier país, se convierte en una tarea con el importe, la fecha de vencimiento y los datos de pago que aparecen en ella. No ocurre con las facturas que se pagan automáticamente, como las de domiciliación bancaria o las cargadas a una tarjeta guardada. Si un correo posterior indica que se ha pagado, por ejemplo, porque el remitente confirma que ha recibido el pago, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Una tarea que solo importa hasta una hora determinada, como una confirmación antes de una reunión, se cierra automáticamente al llegar esa hora. Pasa a **Hecho / descartado** como «Ya no hace falta». **Deshacer** la recupera durante un día.

Antes de mostrar como lista una tarea de mensaje o traspaso para otra persona, tu Machine comprueba tus chats recientes con las personas implicadas, incluidos los chats de grupo, y espera a que Slack los lea. Si un mensaje posterior indica que ya está hecho, por ejemplo, porque se lo han pedido y han dicho que sí, la tarea se cierra automáticamente. **Deshacer** la recupera durante un día.

Si otra persona ha escrito en la misma conversación después de que se creara el borrador, **Enviar** lo deja en espera: «No enviado: hay un mensaje nuevo en el hilo». La tarea muestra el mensaje junto con **Leerla** y **Rehacer para este mensaje**. Vuelve a pulsar **Enviar** para enviar el borrador tal como está.

Si un mensaje más reciente cambia el plan, por ejemplo, porque una fiesta se traslada a otro local o se cancela una reserva, The Machine actualiza las tareas automáticamente. Las que siguen siendo necesarias se adaptan al nuevo plan. Las que ya no requieren nada pasan a **Hecho / descartado** como «No hace falta». En el chat aparece «Actualizado:» y el motivo. **Deshacer** las recupera durante un día.

En tus primeras tareas aparece un consejo breve con las acciones principales: **Pedir cambios** y **No hace falta**, y te recuerda que no se envía nada hasta que pulses **Enviar**. El consejo desaparece definitivamente cuando usas su botón o pulsas ×.

El primer día, en la parte superior de Tareas aparece un saludo y el nombre de la persona que lleva más tiempo esperando tu respuesta. Esa respuesta se prepara primero, para que esté lista cuando llegues.

Cada tarea empieza con su título. La línea de debajo indica de quién trata, la organización si corresponde (no solo porque esa persona trabaje allí), el proyecto, si es de Trabajo o Personal y cuándo llegó. Pulsa un nombre para abrir su página en Graph.

Los nombres de personas y organizaciones muestran su foto o logotipo si Graph tiene uno. Si no, muestran sus iniciales. Si un logotipo no se puede leer en tamaño pequeño, como uno blanco sobre fondo transparente o un logotipo horizontal con el nombre completo, también se muestran las iniciales.

A veces, una línea discreta indica lo que no se sabe, como «Último contacto hace 12 días por correo; no hay nada desde entonces». Aparece cuando el último contacto es antiguo o no ha recibido respuesta, y menciona los canales que no están conectados, como WhatsApp. Tu Machine indica lo que no sabe en lugar de hacer suposiciones.

Si menciona un canal que no está conectado, pulsa Conectar junto a él para abrir esa conexión.

El título indica qué hay que hacer y solo cambia si cambia la tarea. Las tareas terminadas conservan su título y muestran debajo cómo se completaron, como «Hecho: Sam lo firmó el martes».

Sobre el borrador, una línea tenue indica de qué mensaje procede, con el logotipo del servicio. Púlsala para abrir la conversación en la misma ventana que la Bandeja de entrada: un chat aparece como una conversación a la que puedes responder directamente, con el cuadro para escribir; un correo aparece como un hilo con **Responder** debajo. El borrador muestra el logotipo del servicio al que se enviará, para que veas de un vistazo si es una respuesta de Slack o un correo.

Si el borrador se basa en la aportación de alguien en otro sitio, como la sugerencia de un compañero en Slack, una línea lo indica, por ejemplo, «Basado en el mensaje de Sam en #ops». Púlsala para leer el mensaje. Desaparece cuando una actualización sustituye al borrador.

Un chat (Slack, WhatsApp, Telegram, Intercom…) aparece como una conversación, de lo más antiguo a lo más reciente: primero los mensajes anteriores al que origina la tarea y después las respuestas. En WhatsApp, Telegram o Signal, tus mensajes aparecen a la derecha, como en la app.

Los mensajes relacionados con la tarea aparecen marcados como «Esta tarea» y se abren en una vista, tanto en el chat como en el hilo de correo. **Mostrar mensajes anteriores** o desplazarte hacia arriba añade mensajes más antiguos. En un correo, el resto del hilo aparece plegado encima y debajo. **Volver a la tarea**, marcado con una flecha hacia atrás en el menú **⋮**, cierra la conversación y muestra la tarea.

En una conversación de correo o WhatsApp, puedes adjuntar archivos con el clip, pegar una captura de pantalla en la respuesta o arrastrar archivos a la conversación. Consulta [Bandeja de entrada](inbox.md#open-and-reply).

Si la conversación está en tu Bandeja de entrada, **Abrir en la bandeja de entrada**, dentro del menú **⋮**, la abre en el mismo mensaje. Usa el botón Atrás del navegador para volver a la tarea.

En los correos de texto sin formato, los mensajes anteriores citados se pliegan detrás de **•••**, como en Gmail. Pulsa para verlos. Los enlaces y las direcciones aparecen como enlaces, nunca como texto sin formato `<mailto:…>`.

Puedes leer y recorrer un correo mientras se cargan las imágenes.

Consulta [Bandeja de entrada](inbox.md#open-and-reply) para saber cómo se muestran los títulos largos de conversaciones, los nombres de remitentes y las tablas anchas.

Un mensaje se abre de la misma manera desde la búsqueda, Graph, las respuestas de Ask o la última comprobación. Aparece marcado como «Este mensaje» o «Mensajes nuevos».

**Abrir en Gmail**, en el menú **⋮** de la parte superior derecha, abre el correo en la cuenta de Gmail a la que llegó. En Android, se abre en la app de Gmail si la tienes instalada.

En **Detalles** de un correo solo aparece la información que no está en el encabezado, como las direcciones completas de Cc, Bcc o una dirección de respuesta distinta. Si no hay nada que añadir, no aparece ninguna.

En una respuesta a un hilo de Slack también se muestra lo que se dijo antes de iniciar el hilo. **Abrir en Slack** o la app correspondiente al mensaje está en el menú **⋮**.

**Detalles** muestra el nombre, el proyecto y el área (pulsa cualquiera para cambiarlo), tu última nota y el resultado de un agente de programación. El título abre el chat. Las tareas terminadas aparecen resumidas; el mensaje de origen está en **Detalles**.

Una tarea que indica «Esperando a» enlaza tu último mensaje a esa persona, el que estás esperando: «Correo para Pat · mar».

## Crea una tarea

**Nueva tarea** (debajo de **Buscar** en un ordenador, **+** en un móvil o `N`) crea una tarea para cualquier cosa. Al crearla no se envía nada. Si no eliges **Trabajo** o **Personal**, se coloca donde corresponde según de quién trata y cuál es el asunto. También encuentra el correo al que da seguimiento, aunque sea antiguo.

Si cierras el cuadro antes de añadirla, el texto y las opciones se conservan para la próxima vez, pero no los archivos. **Descartar** elimina el contenido del mensaje.

- **Vence**: escribe un día o una hora, como «mañana», «el próximo viernes», «3 nov», «14:00» o «dentro de 2 horas», también en tu idioma. El icono del calendario incluye opciones rápidas y **Elegir fecha**.
- **Se repite**: la tarea vuelve periódicamente. Consulta [Tareas recurrentes](recurring.md).
- **Persona**: vincula las personas o empresas relacionadas, hasta un máximo de 5.
- Icono de mensaje: adjunta el mensaje relacionado, ya sea un correo, un mensaje de Slack, Teams, WhatsApp, Telegram o cualquier otro mensaje que tenga The Machine. Busca por texto o por remitente. Cada resultado indica de dónde procede, quién lo ha enviado y cuándo.
- **Archivos**: pulsa el clip, pega una captura de pantalla o arrastra archivos al formulario. En el móvil, la cámara que aparece al lado permite hacer una foto. Puedes añadir hasta 5 archivos, como en el chat (consulta [Añadir archivos](card-chat.md#add-files)). Pulsa × para quitar uno.

Los archivos se quedan en la tarea y The Machine los lee cuando trabaja en ella. No hace falta añadir nada más: puede crear la tarea a partir de un PDF o un archivo de texto. Las fotos aparecen en pequeño. Púlsalas para verlas a tamaño completo.
