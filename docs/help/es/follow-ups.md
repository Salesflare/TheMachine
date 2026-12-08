---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que indiques lo contrario.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 54474860b53a97dc
---
Cuando alguien deja de responder en un tablero, tu Machine prepara un borrador para hacer seguimiento, con tu estilo y en la misma conversación. La función está desactivada hasta que la actives. Si una de tus habilidades encaja con el tablero, los borradores la siguen, incluido el orden de la información en el correo.

## Activarla

Pulsa **⋯** en un tablero, luego **Seguimientos…** y marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos de ese tablero. También puedes pulsar **Seguimientos desactivados** debajo del nombre del tablero, o **Hacerles seguimiento** en una etapa con proyectos que llevan más de 10 días sin respuesta.

Para un solo proyecto, pulsa **Seguimientos…** en **⋯**, en el tablero o en la página del proyecto. **Para este proyecto** te permite elegir **Activado**, **Desactivado** o usar la configuración del tablero. La configuración del proyecto tiene prioridad sobre la del tablero.

## Ajustes

- De forma predeterminada, espera de 3 a 7 días sin respuesta. El borrador se prepara cuando se cumple el plazo más corto y se envía cuando se cumple el más largo, aunque tengas poco uso disponible.
- **Solo en días laborables**: no se preparan ni se envían seguimientos en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**). Lo que venza durante esos días espera hasta la mañana del siguiente día laborable. Está activado para Trabajo y desactivado para Personal.
- De forma predeterminada, hace de 1 a 3 seguimientos. Siempre envía el mínimo y prepara el resto como borradores. Si cree que es mejor parar, el borrador explica por qué ("La Machine pararía aquí: 9 correos sin respuesta desde agosto") y no queda marcado: puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, no la última etapa del tablero ni Estancado o rechazado. **Personalizar** te permite activar o desactivar etapas y definir un plazo propio para cada una.
- **Canales**: los canales conectados desde los que se puede enviar. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: se activa si el tablero tiene esa etapa.

## Preguntar antes de enviar o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan en tus tareas. **Enviar sin preguntar** da permiso permanente para ese tablero o proyecto y para los correos dirigidos a personas que ya participan en la conversación. Si ocurre algo fuera de lo normal, algo falla o el mensaje va dirigido a alguien nuevo, seguirá esperando tu aprobación. El nivel Cuidadoso siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te envían notificaciones, ni push ni por correo: sus borradores esperan en tu lista y en el resumen de la mañana.

Si ya hay una tarea que espera una respuesta suya en esa conversación, en **Esperando a otros**, el seguimiento se añade a esa tarea. La tarea vuelve cuando toca hacer seguimiento, con **Escribe un recordatorio breve**, en lugar de crear una segunda tarea.

Justo antes de enviar un seguimiento, se vuelve a comprobar el hilo. Si alguien ha escrito desde que se preparó el borrador, no se envía: "No se ha enviado: hay un mensaje nuevo en el hilo". La tarea muestra ese mensaje, quién lo escribió y cuándo, junto con **Leerla** y **Rehacer para este mensaje**. Esta última opción pide un borrador nuevo que tenga en cuenta el mensaje.

## Revisar los seguimientos

Los seguimientos de un tablero se agrupan en una sola tarea, nunca en una tarea por correo. Mientras se preparan los borradores, aparece "Redactando 3 seguimientos…" y, al terminar, "8 seguimientos listos para Alpha testers".

**Revisar** los muestra uno debajo del otro, completos, para que puedas leerlos todos desplazándote. **Enviar**, **Editar** y **Omitir** aparecen en el seguimiento actual. Con el teclado, j y k (o las flechas) te permiten moverte; Enter envía, e edita, s omite (y vuelve a pulsarla para deshacer), x marca o desmarca y c permite hacer cambios. **Enviar todos los marcados** envía los que sigan marcados.

Cada seguimiento incluye su borrador. Si no se puede redactar, se indica qué hace falta primero ("No hay borrador. Primero hace falta: saber a quién va dirigido") y no queda marcado. **Escríbelo** pide que se prepare el borrador igualmente. Si hay más de un destinatario posible, aparece "Destinatario: elige al enviar" y **Enviar** te pide que elijas.

**Omitir** desmarca el borrador y lo mueve al final, con la etiqueta Omitido y la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperar un seguimiento omitido con **Recuperar**, en los seguimientos del proyecto o en su tarea, en Hecho, siempre que no haya llegado otro seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** vuelve a redactar todos los borradores marcados o solo el actual, según tus indicaciones. No se envía nada y **Deshacer cambio** restaura el texto anterior. Mientras el cuadro esté abierto o se esté generando una nueva versión, no se puede enviar nada. Si un borrador cambia, vuelve a mostrarse para revisarlo antes de enviarlo.

Si se envían varios seguidos, también con Enviar sin preguntar, cada buzón envía uno cada 30 a 45 segundos y la tarea indica el progreso: "Enviando 3 de 8…". **Dejar de enviar** detiene los demás. El que ya esté en camino se enviará; los otros vuelven a la revisión como borradores para enviarlos más tarde ("Envío detenido. 1 enviado, 11 guardados como borradores.").

## Correos enviados antes de que tu Machine los leyera

También cuentan los correos que enviaste desde otra aplicación antes de que tu Machine leyera ese buzón. La Machine lee la conversación (o, si no puede, los correos anteriores citados en tu último mensaje). Así, tres correos sin respuesta cuentan como tres y el plazo de "Sin respuesta durante" se cuenta desde el primero. Si ya has llegado al máximo, no prepara otro borrador.

## Cuándo se detienen

Los seguimientos se detienen cuando responden, cuando se gana, se pierde o se archiva el proyecto, cuando se mueve a una etapa cerrada o cuando pospones u omites un seguimiento. Antes de preparar un borrador, tu Machine comprueba la conversación por si hay mensajes más recientes. Así no insiste a alguien que ya haya respondido por otro canal.

También se cierra un seguimiento si alguien vuelve a escribir en esa misma conversación. El seguimiento de otro proyecto no cuenta. Si tu Machine cree que no hace falta hacer seguimiento por otro motivo, la tarea sigue abierta e indica por qué. Tú decides.

**Pausar**, en **Seguimientos…**, pone en pausa los seguimientos de un tablero o proyecto sin desactivarlos. No se preparan ni se envían borradores, no termina ninguna ronda y las tareas de seguimiento abiertas siguen abiertas. Elige un día para reanudarlos o pulsa **Reanudar** cuando quieras. El plazo continúa donde se quedó y lo que ya había vencido se procesa de uno en uno. Mientras tanto, aparece **En pausa**.

Después del último seguimiento sin respuesta, el proyecto muestra "Sin respuesta tras 3 seguimientos" y se mueve a Estancado o rechazado si esa opción está activada. Si se detienen antes de enviar alguno, muestra "Seguimientos detenidos" y el proyecto permanece en su etapa.

Si el correo rebota y la persona tiene otra dirección, el seguimiento se envía a esa dirección ("Ha rebotado; ahora se enviará a <address>"). Si la dirección de un borrador rebota antes de que se envíe, queda retenido: "No se ha enviado: <address> ha rechazado el correo". Se cambia a la otra dirección de esa persona y espera a que pulses Enviar.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando esté permitido y habléis por ahí. De lo contrario, se detienen con el aviso "El correo ha rebotado". Si el proyecto es importante, recibirás una tarea para buscar otra dirección.

## Dónde verlo

El encabezado del tablero muestra "Seguimientos activados, siguiente: jue.". En el tablero, cada proyecto muestra su próximo seguimiento o indica que ya está listo. La página del proyecto incluye los seguimientos enviados, también los que se enviaron automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca del límite de uso, y se ponen al día más tarde. Con IA incluida, comparten el cupo mensual para borradores con las tareas preparadas con antelación, así que nunca lo agotan. En un tablero compartido, solo hace seguimientos la Machine de quien es propietario del proyecto.
