---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que le indiques lo contrario.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 8c911ae1bf6e18d6
---
Cuando alguien deja de responder en un tablero, tu Machine redacta el seguimiento por ti, con tu tono y en la misma conversación. Está desactivado hasta que lo actives. Si una de tus habilidades encaja con el tablero, los borradores la siguen, incluso en lo que va primero en el correo.

## Actívalo

**⋯** en un tablero, luego **Seguimientos…** y marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos del tablero. También puedes tocar **Seguimientos desactivados** debajo del nombre del tablero, o **Hacerles seguimiento** en una etapa con proyectos que llevan más de 10 días sin respuesta.

Para un proyecto, toca **Seguimientos…** en **⋯**, en el tablero o en su página. **Para este proyecto** permite elegir **Activado**, **Desactivado** o el ajuste del tablero. El ajuste propio del proyecto prevalece sobre el del tablero.

## Ajustes

- De forma predeterminada, espera entre 3 y 7 días sin respuesta. El seguimiento se redacta una vez transcurrido el plazo más corto y se envía antes de que termine el más largo, incluso si te queda poco uso.
- **Solo en días laborables**: no se redacta ni se envía nada en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**). Lo que venza esos días esperará hasta la mañana de tu siguiente día laborable. Está activado para Trabajo y desactivado para Personal.
- De forma predeterminada, hace entre 1 y 3 seguimientos. Siempre envía el mínimo y redacta el resto. Si cree que es mejor parar, el borrador explica por qué ("The Machine pararía aquí: 9 correos sin respuesta desde agosto") y no aparece marcado. Puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, no incluye la última etapa del tablero ni Estancado o rechazado. **Personalizar** permite activar o desactivar etapas y asignar un plazo propio a cada una.
- **Canales**: los canales conectados desde los que se puede enviar. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: está activado si el tablero tiene esa fila.

## Preguntar o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan en tus tareas. **Enviar sin preguntar** es una autorización permanente para ese tablero o proyecto, para los correos dirigidos a personas que ya participan en la conversación. Si algo es inusual o falla, o si va dirigido a alguien nuevo, seguirá esperando a que lo revises. El nivel de cautela siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te avisan por notificación push ni por correo: sus borradores esperan en tu lista y en el resumen de la mañana.

Si ya hay una tarea que espera una respuesta de alguien en esa conversación, en **Esperando a otros**, el seguimiento se añade a esa tarea: vuelve cuando llegue el momento de hacer seguimiento, como lo haría normalmente, con **Escribe un recordatorio breve**, en lugar de crear otra tarea.

Justo antes de enviar un seguimiento, se vuelve a revisar el hilo. Si alguien ha escrito desde que se creó el borrador, no se envía: "No se ha enviado: hay un mensaje nuevo en el hilo". La tarea muestra el mensaje, quién lo escribió y cuándo, con las opciones **Leerla** y **Rehacer para este mensaje**. Esta última pide un borrador nuevo que tenga en cuenta el mensaje.

## Revisarlos

Los seguimientos de un tablero se agrupan en una sola tarea, nunca en una tarea por correo. Mientras se redactan, aparece "Redactando 3 seguimientos…"; después, "8 seguimientos listos para Alpha testers".

**Revisar** los muestra uno debajo de otro, completos, para que puedas leerlos todos desplazándote. Las opciones **Enviar**, **Editar** y **Omitir** aparecen en el seguimiento seleccionado. Con el teclado, j y k (o las flechas) permiten moverse; Intro lo envía, e lo edita, s lo omite (y vuelve a pulsarla para deshacer), x lo marca o desmarca y c permite pedir cambios. **Enviar todos los seleccionados** envía los que sigan marcados.

Mientras se envía un seguimiento, el botón muestra "Enviando…". Cerrar la revisión no detiene el envío: seguirás viendo "Hay 1 seguimiento en camino" o el motivo por el que no se ha enviado.

Cada seguimiento incluye su borrador. Si no se puede redactar, indica qué hace falta primero ("No hay borrador. Antes hace falta saber a quién va dirigido") y no aparece marcado. **Escríbelo** pide el borrador igualmente. Si hay varios destinatarios posibles, indica "Quién lo recibe: elige al enviar" y **Enviar** te pide que elijas uno.

**Omitir** desmarca un borrador y lo mueve al final, con la etiqueta Omitido y la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperar uno omitido con **Recuperar**, en los seguimientos del proyecto o en su tarea, en Hecho, siempre que no haya llegado un seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** vuelve a redactar todos los borradores marcados o solo el actual, según lo que indiques. No se envía nada y **Deshacer cambio** recupera el texto anterior. Mientras el cuadro esté abierto o se esté haciendo una nueva versión, no se puede enviar nada. Si un borrador ha cambiado, vuelve a mostrarse antes de poder enviarlo.

Cuando se envían varios seguidos, también con Enviar sin preguntar, cada buzón envía uno cada 30 a 45 segundos. La tarea muestra el progreso: "Enviando 3 de 8…". **Dejar de enviar** detiene los demás. El que ya esté en camino se envía, y el resto vuelve a la revisión como borradores para enviarlos más tarde ("Se ha detenido. 1 enviado, 11 guardados como borradores.").

## Correos enviados antes de que tu Machine los leyera

También cuentan los correos que enviaste desde otra aplicación antes de que tu Machine leyera ese buzón. Lee la conversación completa (o, si no puede, los correos anteriores citados en el último mensaje), así que tres correos sin respuesta cuentan como tres y "Sin respuesta durante" se calcula desde el primero. Si ya se alcanzó el máximo, no redacta otro.

## Cuándo se detiene

Los seguimientos se detienen cuando responden, cuando el proyecto se gana, se pierde, se archiva o se mueve a una etapa cerrada, y cuando pospones u omites uno. Antes de redactar, tu Machine revisa la conversación por si hay novedades, así no insiste con alguien que ya respondió por otro lado.

También se cierra un seguimiento si alguien ya ha vuelto a escribir en esa misma conversación. El seguimiento de otro proyecto no cuenta. Si tu Machine cree que no hace falta por otro motivo, la tarea sigue abierta y explica por qué. Tú decides.

**Pausar**, en **Seguimientos…**, pausa un tablero o un proyecto sin desactivar los seguimientos: no se redacta ni se envía nada, no termina ninguna ronda y las tareas de seguimiento abiertas siguen abiertas. Elige el día en que quieres reanudar o toca **Reanudar** cuando quieras. El plazo continúa desde donde se quedó y lo que ya había vencido se va gestionando de uno en uno. Mientras tanto, aparece **En pausa**. Los demás mensajes se siguen enviando.

Después del último seguimiento sin respuesta, el proyecto muestra "Sin respuesta después de 3 seguimientos" y pasa a Estancado o rechazado si esa opción está activada. Si se detiene antes de enviar ninguno, muestra "Seguimientos detenidos" y permanece en su etapa.

Si el correo rebota y la persona tiene otra dirección, el seguimiento se envía a esa dirección ("Ha rebotado, ahora se enviará a <address>"). Si rebota la dirección de un borrador antes de enviarlo, el envío se retiene: "No se ha enviado: <address> ha rebotado". Se cambia a la otra dirección de esa persona y queda a la espera de que pulses Enviar.

Un reenvío también puede indicar qué dirección usar. Si en los últimos siete días enviaste desde el mismo buzón el mismo asunto y texto a una sola otra dirección, y ambos correos están incluidos en el seguimiento, se usa el hilo del reenvío. Si un seguimiento esperaba a que eligieras una dirección, el borrador se prepara de nuevo cuando ya se conoce.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando esté permitido y hables con esa persona por allí. De lo contrario, se detienen con el mensaje "El correo ha rebotado". Si el proyecto es importante, recibes una tarea para buscar otra dirección.

## Dónde verlo

El encabezado del tablero muestra "Seguimientos activados, próximo: jue.". En un proyecto del tablero aparece el próximo seguimiento o si ya hay uno listo. La página del proyecto enumera los seguimientos enviados, incluidos los que se enviaron automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca del límite de uso y se ponen al día más tarde. Con IA incluida, comparten el espacio mensual para borradores con las tareas preparadas con antelación, así que nunca lo agotan. En un tablero compartido, solo la Machine de quien es propietario del proyecto hace el seguimiento.
