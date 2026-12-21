---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que le indiques lo contrario.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: ee1c80915ae371ac
---
Cuando alguien de un tablero deja de responder, tu Machine redacta el seguimiento por ti, con tu estilo y en la misma conversación. Está desactivado hasta que lo actives. Si una de tus habilidades encaja con el tablero, los borradores la siguen, incluido lo que va primero en el correo.

## Activarlo

Pulsa **⋯** en un tablero y, después, **Seguimientos…**. Marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos del tablero. También puedes pulsar **Seguimientos desactivados** debajo del nombre del tablero o **Hacerles seguimiento** en una etapa con proyectos que llevan 10 días o más sin respuesta.

Para un solo proyecto, pulsa **Seguimientos…** en su menú **⋯**, en el tablero o en su página. **Para este proyecto** te permite elegir **Activado**, **Desactivado** o el ajuste del tablero. El ajuste del proyecto tiene prioridad sobre el del tablero.

## Ajustes

- Espera de 3 a 7 días sin respuesta, de forma predeterminada. El seguimiento se redacta después del tiempo de espera más corto y se envía al cumplirse el más largo, incluso si tienes poco uso disponible.
- **Solo en días laborables**: no se redacta ni se envía nada en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**). Lo que venza entonces espera hasta la mañana de tu próximo día laborable. Está activado para Trabajo y desactivado para Personal.
- De forma predeterminada, hace entre 1 y 3 seguimientos. Siempre envía el mínimo y redacta los demás. Cuando cree que es mejor parar, el borrador explica por qué ("The Machine pararía aquí: 9 correos sin respuesta desde agosto") y no aparece marcado: puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, todas menos la última etapa del tablero y Estancado o rechazado. **Personalizar** te permite activar o desactivar etapas y asignar a cada una su propio tiempo de espera.
- **Canales**: los canales conectados que pueden enviar mensajes. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: está activado si el tablero tiene esa fila.

## Preguntar antes de enviar o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan entre tus tareas. **Enviar sin preguntar** da permiso permanente para ese tablero o proyecto, solo para correos dirigidos a personas que ya participan en su conversación. Cualquier caso inusual o fallido, o un mensaje dirigido a alguien nuevo, seguirá esperando tu aprobación. El nivel Cuidadoso siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te avisan mediante notificaciones push o correo: los borradores esperan en tu lista y en el resumen de la mañana.

Si ya hay una tarea esperando a que respondan en esa conversación, en **Esperando a otros**, el seguimiento pasa a formar parte de esa tarea: vuelve cuando le toque hacer seguimiento, como lo haría normalmente, con **Escribe un recordatorio breve**, en lugar de crear una segunda tarea.

Justo antes de enviar un seguimiento, se vuelve a comprobar el hilo. Si alguien ha escrito desde que se creó el borrador, no se envía: "No se ha enviado: hay un mensaje nuevo en el hilo". La tarea muestra ese mensaje, quién lo escribió y cuándo, junto con **Leerla** y **Rehacer para este mensaje**, que pide un borrador nuevo que tenga en cuenta el mensaje.

## Revisarlos

Los seguimientos de un tablero aparecen en una sola tarea, nunca en una por correo. Mientras se redactan, muestra "Redactando 3 seguimientos…" y después "8 seguimientos listos para los probadores de Alpha".

**Revisar** los muestra uno debajo de otro, completos, para que puedas leerlos todos desplazándote. **Enviar**, **Editar** y **Omitir** aparecen en el seguimiento actual. Con el teclado, j y k (o las flechas) te permiten moverte; Enter lo envía, e lo edita, s lo omite (y lo deshace si vuelves a pulsarla), x lo marca o desmarca y c permite hacer cambios. **Enviar todos los seleccionados** envía los que sigan marcados.

Mientras se envía un seguimiento, el botón muestra "Enviando…". Si cierras la revisión, el envío no se detiene: seguirás viendo "1 seguimiento en camino" o el motivo por el que no se envió.

Todos los seguimientos incluyen su borrador. Si no se puede redactar uno, indica qué falta ("No hay borrador. Antes hace falta saber a quién va dirigido") y no aparece marcado. **Escríbelo** pide que se redacte de todos modos. Si hay más de un posible destinatario, muestra "Destinatario: elige al enviar" y, al pulsar **Enviar**, te pide que elijas.

**Omitir** desmarca un borrador y lo mueve al final, donde aparece como omitido con la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperar uno omitido con **Recuperar** en los seguimientos del proyecto o en su tarea, en Hecho, siempre que no haya llegado ningún seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** vuelve a redactar todos los borradores marcados o solo el actual, según lo que indiques. No se envía nada y **Deshacer cambio** recupera el texto anterior. Mientras el cuadro esté abierto o se esté redactando una nueva versión, no se puede enviar nada. Además, los borradores que hayan cambiado se vuelven a mostrar antes de enviarlos.

Si se envían varios seguidos, también con Enviar sin preguntar, cada buzón envía uno cada 30 a 45 segundos. La tarea indica el progreso: "Enviando 3 de 8…". **Dejar de enviar** detiene los demás: el que ya esté en camino se envía y los otros vuelven a la revisión como borradores para enviarlos más tarde ("Envío detenido. 1 enviado, 11 guardados como borradores").

## Correos enviados antes de que tu Machine los leyera

También cuentan los correos que enviaste desde otra app antes de que tu Machine leyera ese buzón. Lee la conversación directamente o, si no puede, los correos anteriores citados en el último mensaje. Así, tres correos sin respuesta cuentan como tres y «Sin respuesta desde» se cuenta desde el primero. Si ya has alcanzado el máximo, no redacta otro seguimiento.

## Cuándo se detienen

Los seguimientos se detienen cuando responden, cuando se gana o se pierde el proyecto, se archiva o se mueve a una etapa cerrada, y cuando pospones u omites uno. Antes de redactar, tu Machine comprueba si hay algo más reciente en la conversación, para no insistir a alguien que ya haya respondido por otro lado.

Un seguimiento también se cierra si alguien ya ha vuelto a escribir en esa misma conversación. El seguimiento de otro proyecto nunca cuenta. Si tu Machine cree que no hace falta un seguimiento por otro motivo, la tarea sigue abierta y explica por qué. Tú decides.

**Pausar** en **Seguimientos…** pone en pausa un tablero o proyecto sin desactivar los seguimientos: no se redacta ni se envía nada, no termina ninguna tanda y las tareas de seguimiento abiertas siguen abiertas. Elige el día en que quieres reanudarlos o pulsa **Reanudar** cuando quieras. El tiempo de espera continúa donde se quedó y lo que ya vencía se procesa de uno en uno. Mientras tanto, aparece **En pausa**.

Después del último seguimiento sin respuesta, el proyecto muestra "Sin respuesta después de 3 seguimientos" y pasa a Estancado o rechazado si esa opción está activada. Si se detiene antes de enviar ninguno, muestra "Seguimientos detenidos" y permanece en su etapa.

Si el correo rebota y la persona tiene otra dirección, el seguimiento se envía a esa dirección ("El correo ha rebotado. Ahora se enviará a <address>"). Si la dirección de un borrador rebota antes de enviarlo, el envío se detiene: "No se ha enviado: <address> ha rebotado", y se cambia a la otra dirección de esa persona para que el borrador espere a que lo envíes.

También puede mostrarse qué dirección usar al reenviar. Si en los últimos siete días enviaste el mismo asunto y el mismo texto desde el mismo buzón a una sola dirección más, y ambos correos están en el seguimiento, se usa el hilo del reenvío. Si un seguimiento estaba esperando a que eligieras una dirección, el borrador se prepara de nuevo cuando se confirma la dirección.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando está permitido y habláis por allí. Si no, se detienen con el mensaje "El correo ha rebotado". Si el proyecto es importante, se crea una tarea para buscar una dirección nueva.

## Dónde verlo

El encabezado del tablero muestra "Seguimientos activados, próximo: jue.". Un proyecto del tablero muestra su próximo seguimiento o indica que ya hay uno listo. La página del proyecto muestra los seguimientos enviados, incluidos los que se enviaron automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca de su límite de uso, y se ponen al día más tarde. Con la IA incluida, comparten el espacio mensual para borradores con las tareas preparadas con antelación, así que nunca lo agotan. En un tablero compartido, solo la Machine de quien es dueño del proyecto hace seguimientos.
