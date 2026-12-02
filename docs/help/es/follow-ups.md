---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que indiques lo contrario.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 301c311d3f9dd558
---
Cuando alguien de un tablero deja de responder, tu Machine redacta un borrador de seguimiento por ti, con tu tono y en la misma conversación. Está desactivado hasta que lo actives. Si una de tus habilidades encaja con el tablero, los borradores la siguen, incluido el orden del correo.

## Activarlo

Pulsa **⋯** en un tablero y, después, **Seguimientos…**. Marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos del tablero. También puedes pulsar **Seguimientos desactivados** debajo del nombre del tablero o **Hacerles seguimiento** en una etapa con proyectos que no hayan recibido respuesta en 10 días o más.

Para un solo proyecto, pulsa **Seguimientos…** en su menú **⋯** del tablero o en su página. **Para este proyecto** permite elegir **Activado**, **Desactivado** o la opción del tablero. La configuración del proyecto tiene prioridad sobre la del tablero.

## Configuración

- De forma predeterminada, espera de 3 a 7 días sin respuesta. El seguimiento se redacta cuando se cumple el plazo más corto y se envía cuando se cumple el más largo, aunque te quede poco uso.
- **Solo en días laborables**: no se redacta ni se envía nada en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**). Lo que venza en esos días espera hasta la mañana de tu siguiente día laborable. Está activado para Trabajo y desactivado para Personal.
- De forma predeterminada, hace entre 1 y 3 seguimientos. Siempre envía el mínimo y redacta los demás. Cuando cree que es mejor parar, el borrador explica por qué ("La Machine pararía aquí: 9 correos sin respuesta desde agosto") y no aparece marcado. Puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, no incluye la última etapa del tablero ni Estancado o rechazado. **Personalizar** permite activar o desactivar etapas y establecer un plazo propio para cada una.
- **Canales**: los canales conectados desde los que se puede enviar. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: se activa si el tablero tiene esa fila.

## Preguntar antes o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan en tus tareas. **Enviar sin preguntar** da permiso permanente para ese tablero o proyecto, para los correos a personas que ya participan en su conversación. Si ocurre algo inusual o falla el envío, o el correo va dirigido a alguien nuevo, el borrador sigue esperando. El nivel de cautela siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te avisan mediante notificaciones push ni por correo: sus borradores esperan en tu lista y en el resumen de la mañana.

Justo antes de enviar un seguimiento, se vuelve a comprobar el hilo. Si alguien ha escrito desde que se redactó el borrador, no se envía: "No se ha enviado: hay un mensaje nuevo en el hilo". La tarea muestra el mensaje, quién lo escribió y cuándo, junto con **Leerla** y **Rehacer para este mensaje**. Esta última opción pide un nuevo borrador que tenga en cuenta el mensaje.

## Revisarlos

Los seguimientos de un tablero aparecen en una sola tarea, nunca en una tarea por correo. Mientras se redactan, muestra "Redactando 3 seguimientos…" y, después, "8 seguimientos listos para Alpha testers".

**Revisar** los muestra uno debajo de otro, completos, para que puedas leerlos todos desplazándote por la lista. **Enviar**, **Editar** y **Omitir** aparecen en el seguimiento actual. Con el teclado, j y k (o las flechas) permiten moverse por la lista; Enter envía, e edita, s omite (y vuelve a pulsarla para deshacerlo), x marca o desmarca, y c permite pedir cambios. **Enviar los marcados** envía los que sigan marcados.

Cada seguimiento incluye su borrador. Si no se puede redactar, indica qué hace falta primero ("No hay borrador. Hace falta saber primero a quién va dirigido.") y no aparece marcado. **Escríbelo** pide el borrador de todos modos. Si hay más de un posible destinatario, muestra "Destinatario: elige uno al enviar" y, al pulsar **Enviar**, te pide que elijas.

**Omitir** desmarca un borrador y lo mueve al final de la lista, con la etiqueta Omitido y la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperar un borrador omitido con **Recuperar**, en los seguimientos del proyecto o en su tarea de Hecho, siempre que no haya llegado un seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** reescribe todos los borradores marcados o solo el actual, según lo que indiques. No se envía nada y **Deshacer cambio** recupera el texto anterior. Mientras el cuadro esté abierto o se esté reescribiendo un borrador, no se puede enviar nada. Si un borrador cambia, vuelve a mostrarse antes de poder enviarlo.

Cuando se envían varios seguidos, también con la opción Enviar sin preguntar, cada buzón envía uno cada 30 o 45 segundos. La tarea muestra el progreso: "Enviando 3 de 8…". **Dejar de enviar** detiene los demás. El que ya esté en camino se envía y los demás vuelven a la revisión como borradores para enviarlos más tarde ("Envío detenido. 1 enviado, 11 guardados como borradores.").

## Correos enviados antes de que tu Machine leyera el buzón

También cuentan los correos que enviaste desde otra aplicación antes de que tu Machine leyera ese buzón. Lee la conversación directamente o, si no puede, los correos anteriores citados en tu último mensaje. Así, tres correos sin respuesta cuentan como tres, y el recuento de "Sin respuesta durante" empieza con el primero. Si ya alcanzaste el máximo, no redacta otro seguimiento.

## Cuándo se detienen

Los seguimientos se detienen cuando la otra persona responde, cuando el proyecto se gana, se pierde, se archiva o se mueve a una etapa cerrada, y cuando pospones u omites uno. Antes de redactar, tu Machine comprueba si hay algo nuevo en la conversación, para no insistir a alguien que ya haya respondido por otro medio.

Un seguimiento también se cierra si alguien ya ha vuelto a escribir en esa misma conversación. El seguimiento de otro proyecto nunca cuenta. Si tu Machine cree que no hace falta un seguimiento por otro motivo, la tarea sigue abierta e indica por qué: tú decides.

**Pausar**, en **Seguimientos…**, detiene temporalmente los seguimientos de un tablero o proyecto sin desactivarlos. No se redacta ni se envía nada, no se cierra ninguna ronda y las tareas de seguimiento abiertas siguen abiertas. Elige el día en que quieras reanudarlos o pulsa **Reanudar** cuando quieras. El plazo continúa desde donde se quedó y lo que ya había vencido llega poco a poco. Mientras tanto, aparece **En pausa**.

Después del último seguimiento sin respuesta, el proyecto muestra "Sin respuesta después de 3 seguimientos" y pasa a Estancado o rechazado si esa opción está activada. Si se detiene antes de enviar ninguno, muestra "Seguimientos detenidos" y permanece en su etapa.

Si el correo de la otra persona rebota y tiene otra dirección, el seguimiento se envía allí ("El correo ha rebotado; ahora se enviará a <address>"). Si el correo de un borrador rebota antes de enviarse, queda retenido: "No se ha enviado: <address> ha rebotado". Se cambia a la otra dirección de esa persona y espera a que lo envíes.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando esté permitido y habléis por allí. Si no, se detienen con el mensaje "El correo ha rebotado". Si el proyecto es importante, recibes una tarea para buscar una dirección nueva.

## Dónde verlo

El encabezado del tablero indica "Seguimientos activados; siguiente: jue.". Un proyecto del tablero muestra cuándo toca el siguiente seguimiento o si ya está listo. La página del proyecto enumera los seguimientos enviados, incluidos los que se enviaron automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca del límite de uso, y se ponen al día más tarde. En un tablero compartido, solo hace seguimientos la Machine de la persona propietaria del proyecto.
