---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que indiques lo contrario.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 588cb29f51047e73
---
Cuando alguien deja de responder en un tablero, tu Machine prepara un borrador de seguimiento con tu tono y en la misma conversación. Está desactivado hasta que lo actives. Si alguna de tus habilidades encaja con el tablero, los borradores la siguen, incluido lo primero que aparece en el correo.

## Activarlo

Pulsa **⋯** en un tablero y luego **Seguimientos…**. Marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos del tablero. También puedes pulsar **Seguimientos desactivados** bajo el nombre del tablero o **Hacerles seguimiento** en una etapa con proyectos que llevan más de 10 días sin respuesta.

Para un solo proyecto, pulsa **Seguimientos…** en su **⋯**, en el tablero o en su página. **Para este proyecto** te permite elegir **Activado**, **Desactivado** o el ajuste del tablero. El ajuste propio del proyecto prevalece sobre el del tablero.

## Ajustes

- De forma predeterminada, espera entre 3 y 7 días sin respuesta. El borrador de seguimiento se prepara tras la espera más corta y se envía cuando se cumple la más larga, incluso si vas justo de uso.
- **Solo en días laborables**: no se preparan ni se envían borradores en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**). Lo que venza en esos días espera hasta la mañana siguiente en que trabajes. Está activado para Trabajo y desactivado para Personal.
- De forma predeterminada, hace entre 1 y 3 seguimientos. Siempre envía el mínimo y prepara borradores para el resto. Si cree que es mejor parar, el borrador explica el motivo ("The Machine pararía aquí: 9 correos sin respuesta desde agosto") y no aparece marcado: puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, no incluye la última etapa del tablero ni Estancado o rechazado. **Personalizar** permite activar o desactivar etapas y asignar a cada una su propia espera.
- **Canales**: los canales conectados desde los que se puede enviar. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: está activado si el tablero tiene esa fila.

## Preguntar antes o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan en tus tareas. **Enviar sin preguntar** da permiso permanente para ese tablero o proyecto, para los correos dirigidos a personas que ya participan en su conversación. Si algo es inusual o falla, o el correo va dirigido a alguien nuevo, seguirá esperando a que lo revises. El nivel Cuidadoso siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te avisan por notificación push ni por correo: sus borradores esperan en tu lista y en el resumen de la mañana.

Justo antes de enviarlo, se vuelve a comprobar el hilo. Si alguien ha escrito desde que se preparó el borrador, no se envía: "No se ha enviado: hay un mensaje nuevo en el hilo". La tarea muestra ese mensaje, quién lo ha escrito y cuándo, junto con **Leerla** y **Rehacer para este mensaje**, que solicita un borrador nuevo que tenga en cuenta el mensaje.

## Revisarlos

Los seguimientos de un tablero se agrupan en una sola tarea, no en una por correo. Mientras se preparan, muestra "Escribiendo 3 seguimientos…" y después "8 seguimientos listos para Alpha testers".

**Revisar** los muestra uno debajo del otro, completos, para que puedas leerlos todos desplazándote por la lista. En el seguimiento actual aparecen **Enviar**, **Editar** y **Omitir**. Con el teclado, j y k (o las flechas) te permiten desplazarte; Intro lo envía, e lo edita, s lo omite (y lo vuelve a pulsar para deshacerlo), x lo marca o desmarca y c permite hacer cambios. **Enviar todos los marcados** envía los que sigan marcados.

Cada seguimiento incluye su borrador. Si no se puede redactar, indica qué hace falta primero ("Sin borrador. Hace falta primero: saber a quién va dirigido") y no aparece marcado. **Escríbelo** solicita el borrador de todos modos. Si un borrador tiene más de un destinatario posible, indica "Destinatario: elige al enviar" y **Enviar** te pide que elijas.

**Omitir** desmarca un borrador y lo mueve al final de la lista, con la etiqueta «Omitido» y la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperar uno omitido con **Recuperar**, en los seguimientos del proyecto o en su tarea de Hecho, siempre que no haya llegado ningún seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** reescribe todos los borradores marcados o solo el actual, según lo que pidas. No se envía nada y **Deshacer cambio** recupera el texto anterior. Mientras el cuadro esté abierto o se esté preparando una versión nueva, no se puede enviar nada. Si un borrador cambia, se vuelve a mostrar antes de poder enviarlo.

Cuando se envían varios seguidos, también con Enviar sin preguntar, cada buzón envía uno cada 30 a 45 segundos. La tarea muestra el progreso: "Enviando 3 de 8…". **Dejar de enviar** detiene los demás: el que ya esté en camino se envía y los otros vuelven a la revisión como borradores, para enviarlos más tarde ("Detenido. 1 enviado, 11 se mantienen como borradores").

## Correos enviados antes de que tu Machine los leyera

También cuentan los correos que enviaste desde otra aplicación antes de que tu Machine leyera ese buzón. Lee la conversación (o, si no puede, los correos anteriores citados en el último mensaje), así que tres correos sin respuesta cuentan como tres y «Sin respuesta desde» se calcula desde el primero. Si ya has llegado al máximo, no prepara otro borrador.

## Cuándo se detienen

Los seguimientos se detienen cuando alguien responde, cuando se gana o se pierde el proyecto, se archiva o se mueve a una etapa cerrada, y cuando pospones u omites uno. Antes de preparar un borrador, tu Machine comprueba si hay algo nuevo en la conversación, para no insistirle a alguien que ya haya respondido por otro canal.

Un seguimiento también se cierra cuando alguien vuelve a escribir en esa misma conversación. El seguimiento de otro proyecto nunca cuenta. Si tu Machine cree que no hace falta por otro motivo, la tarea sigue abierta e indica por qué. Tú decides.

**Pausar**, en **Seguimientos…**, detiene los seguimientos de un tablero o proyecto sin desactivarlos: no se preparan ni se envían borradores, no se completa ninguna ronda y las tareas de seguimiento abiertas siguen abiertas. Elige el día en que quieres reanudarlos o pulsa **Reanudar** cuando quieras. El tiempo de espera continúa donde se quedó y lo que vencía se procesa de uno en uno. Mientras tanto, aparece **En pausa**.

Después del último seguimiento sin respuesta, el proyecto muestra "Sin respuesta tras 3 seguimientos" y pasa a Estancado o rechazado si esa opción está activada. Si se detienen antes de enviar ninguno, muestra "Seguimientos detenidos" y el proyecto permanece en su etapa.

Si el correo de alguien rebota y tiene otra dirección, el seguimiento se envía a esa dirección ("Ha rebotado; ahora se enviará a <address>"). Si una dirección rebota antes de que se envíe un borrador, se retiene: "No se ha enviado: <address> ha rebotado". Se cambia a la otra dirección y espera a que pulses Enviar.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando esté permitido y habléis por ahí. Si no, se detienen con el mensaje "El correo ha rebotado". Si el proyecto es importante, recibes una tarea para buscar otra dirección.

## Dónde verlo

El encabezado del tablero muestra "Seguimientos activados, próximo: jue.". Un proyecto del tablero muestra su próximo seguimiento o indica que ya está listo. La página del proyecto incluye los seguimientos enviados, también los que se enviaron automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca del límite de uso y se ponen al día más tarde. Con la IA incluida, comparten el espacio mensual para borradores con las tareas preparadas de antemano, así que nunca lo agotan. En un tablero compartido, solo la Machine de quien es propietario del proyecto hace el seguimiento.
