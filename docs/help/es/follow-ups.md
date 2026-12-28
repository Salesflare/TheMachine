---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que le indiques lo contrario.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 2f0fc5eea5c48263
---
Cuando alguien deja de responder en un tablero, tu Machine prepara el borrador del seguimiento por ti, con tu tono y en la misma conversación. Está desactivado hasta que lo actives. Si alguna de tus habilidades encaja con el tablero, los borradores la siguen, incluido el orden de la información en el correo.

## Activarlo

Pulsa **⋯** en un tablero y luego **Seguimientos…**. Después, marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos del tablero. También puedes pulsar **Seguimientos desactivados** debajo del nombre del tablero, o **Hacerles seguimiento** en una etapa con proyectos que llevan 10 días o más sin respuesta.

Para un solo proyecto, pulsa **Seguimientos…** en su **⋯**, en el tablero o en su página. **Para este proyecto** te permite elegir **Activado**, **Desactivado** o usar el ajuste del tablero. El ajuste del proyecto prevalece sobre el del tablero.

## Ajustes

- De forma predeterminada, espera de 3 a 7 días sin respuesta. El borrador del seguimiento se prepara tras la espera más corta y se envía al cumplirse la más larga, incluso si tienes poco uso disponible.
- **Solo en días laborables**: no se preparan ni se envían borradores en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**), el 1 de enero ni los días festivos del calendario de festivos que sigues en Google Calendar. Lo que venza esos días esperará hasta la mañana de tu siguiente día laborable. Activado en Trabajo y desactivado en Personal.
- De forma predeterminada, hace entre 1 y 3 seguimientos. Siempre envía el mínimo y prepara el resto como borradores. Si cree que es mejor parar, el borrador explica el motivo («The Machine pararía aquí: 9 correos sin respuesta desde agosto») y no queda marcado: puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, todas menos la última etapa del tablero y Estancado o rechazado. **Personalizar** te permite activar o desactivar etapas y establecer un tiempo de espera propio para cada una.
- **Canales**: los canales conectados desde los que se puede enviar. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: activado si el tablero tiene esa fila.

## Preguntar antes de enviar o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan en tus tareas. **Enviar sin preguntar** da permiso permanente para ese tablero o proyecto, para correos dirigidos a personas que ya participan en su conversación. Los casos poco habituales o con errores, así como los mensajes dirigidos a alguien nuevo, seguirán esperando tu aprobación. El nivel Prudente siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te avisan, ni por notificación push ni por correo: sus borradores esperan en tu lista y en el resumen de la mañana.

Si una tarea ya está esperando a que respondan en esa conversación, en **Esperando a otros**, el seguimiento se añade a esa tarea: vuelve cuando le toque, como si fuera la hora de insistir, con **Escribe un recordatorio breve**, en vez de crear una segunda tarea.

Justo antes de enviar un seguimiento, se vuelve a comprobar el hilo. Si alguien ha escrito desde que se preparó el borrador, no se envía: «No enviado: hay un mensaje nuevo en el hilo». La tarea muestra ese mensaje, quién lo escribió y cuándo, junto con **Leerla** y **Rehacer para este mensaje**. Esta última opción prepara un borrador nuevo que tiene en cuenta el mensaje.

## Revisarlos

Los seguimientos de un tablero se agrupan en una sola tarea, nunca en una tarea por correo. Mientras se preparan, aparece «Escribiendo 3 seguimientos…» y luego «8 seguimientos listos para Alpha testers».

**Revisar** los muestra uno debajo de otro y completos, para que puedas leerlos todos desplazándote por la lista. En el seguimiento actual aparecen **Enviar**, **Editar** y **Omitir**. Con el teclado, j y k (o las flechas) permiten moverse, Enter envía, e edita, s omite (y vuelve a deshacer la omisión), x marca o desmarca, y c permite hacer cambios. **Enviar todos los seleccionados** envía los que sigan marcados.

Mientras se envía un seguimiento, el botón muestra «Enviando…». Si cierras la revisión, el envío no se detiene: seguirás viendo «1 seguimiento en camino» o el motivo por el que no se envió.

Cada seguimiento incluye su borrador. Si no se puede redactar, se indica qué hace falta primero («No hay borrador. Primero necesitas: a quién va dirigido») y no queda marcado. **Escríbelo** pide que se prepare el borrador igualmente. Si hay más de un destinatario posible, aparece «Quién lo recibe: selecciónalo al pulsar Enviar» y **Enviar** te pide que elijas uno.

**Omitir** desmarca el borrador y lo lleva al final de la lista, con la indicación «Omitido» y la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperarlo con **Recuperar** en los seguimientos del proyecto o en su tarea de **Hecho**, siempre que no haya llegado un seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** reescribe todos los borradores marcados o solo el actual, según lo que indiques. No se envía nada y **Deshacer cambio** recupera el texto anterior. Mientras el cuadro de cambios esté abierto o se esté preparando una nueva versión, no se puede enviar nada. Además, todo borrador que haya cambiado vuelve a mostrarse antes de poder enviarse.

Si se envían varios seguidos, también al usar Enviar sin preguntar, cada buzón envía uno cada 30 a 45 segundos. La tarea muestra el progreso: «Enviando 3 de 8…». **Dejar de enviar** detiene el resto. Los que ya estén en camino se envían igualmente y los demás vuelven a la revisión como borradores, para enviarlos más tarde («Detenido. 1 enviado y 11 guardados como borradores»).

## Correos enviados antes de que tu Machine los leyera

También cuentan los correos que enviaste desde otra app antes de que tu Machine leyera ese buzón. Lee la conversación (o, si no puede, los correos anteriores citados en tu último mensaje). Así, tres correos sin respuesta cuentan como tres, y «Sin respuesta desde» se calcula desde el primero. Si ya se alcanzó el máximo, no prepara otro seguimiento.

## Cuándo se detienen

Los seguimientos se detienen cuando responden, cuando el proyecto se gana, se pierde, se archiva o pasa a una etapa cerrada, y cuando pospones u omites uno. Antes de preparar un borrador, tu Machine comprueba la conversación para detectar mensajes más recientes y no insistir a alguien que ya respondió por otro medio.

Un seguimiento también se cierra cuando alguien vuelve a escribir en esa misma conversación. El seguimiento de otro proyecto no cuenta. Si tu Machine cree que no hace falta por otro motivo, la tarea sigue abierta y explica por qué: tú decides.

**Pausar** en **Seguimientos…** pone en pausa un tablero o proyecto sin desactivar los seguimientos: no se prepara ni se envía nada, no termina ninguna ronda y las tareas de seguimiento abiertas siguen abiertas. Elige un día para reanudarlos o pulsa **Reanudar** cuando quieras. La espera continúa desde donde se quedó y lo que ya vencía se va procesando de uno en uno. Mientras tanto, aparece **En pausa**. Tus otros mensajes se siguen enviando.

Después del último seguimiento sin respuesta, el proyecto muestra «Sin respuesta tras 3 seguimientos» y pasa a Estancado o rechazado si esa opción está activada. Si se detienen antes de enviar ninguno, muestra «Seguimientos detenidos» y el proyecto permanece en su etapa.

Si el correo rebota y la persona tiene otra dirección, el seguimiento se envía allí («Rebotó, ahora a <address>»). Si el correo de un borrador rebota antes de enviarse, se detiene: «No se ha enviado: <address> ha rebotado». Pasa a la otra dirección de esa persona y espera a que lo envíes.

Un reenvío también puede indicar qué dirección usar. Si, desde el mismo buzón, enviaste el mismo asunto y el mismo texto a una sola dirección distinta durante los últimos siete días, y ambos correos forman parte del seguimiento, se usa el hilo del reenvío. Si un seguimiento estaba esperando a que eligieras una dirección, el borrador se prepara de nuevo cuando la dirección ya está clara.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando se permite y tienes una conversación allí. De lo contrario, se detienen con el mensaje «El correo rebotó». Si el proyecto es importante, recibirás una tarea para buscar otra dirección.

## Dónde verlo

En la cabecera del tablero aparece «Seguimientos activados, siguiente: jue». En cada proyecto del tablero se muestra el próximo seguimiento o si ya está listo. En la página del proyecto aparece una lista de los seguimientos enviados, incluidos los que se enviaron automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca del límite de uso, y se ponen al día más tarde. Con la IA incluida, comparten el cupo mensual para borradores con las tareas preparadas con antelación, así que nunca lo agotan. En un tablero compartido, solo la Machine de quien es dueño del proyecto hace seguimientos.
