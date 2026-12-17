---
title: Seguimientos
area: graph
summary: Haz seguimiento automáticamente si alguien no responde, en todo un tablero o en un proyecto. Te pregunta antes, salvo que le indiques lo contrario.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: e4be28a7bb2239eb
---
Cuando alguien deja de responder en un tablero, tu Machine redacta el seguimiento por ti, con tu estilo y en la misma conversación. Está desactivado hasta que lo actives. Si una de tus habilidades encaja con el tablero, los borradores la siguen, incluso en lo que va primero en el correo.

## Activarlo

Pulsa **⋯** en un tablero y luego **Seguimientos…**. Marca **Hacer seguimiento si no hay respuesta**. Se aplica a todos los proyectos del tablero. También puedes pulsar **Seguimientos desactivados** debajo del nombre del tablero o **Hacerles seguimiento** en una etapa con proyectos que llevan más de 10 días sin respuesta.

Para un proyecto, pulsa **Seguimientos…** en su menú **⋯** del tablero o en su página. **Para este proyecto** te permite elegir **Activado**, **Desactivado** o el ajuste del tablero. El ajuste del proyecto prevalece sobre el del tablero.

## Ajustes

- De forma predeterminada, espera de 3 a 7 días sin respuesta. El seguimiento se redacta tras la espera más corta y se envía cuando vence la más larga, incluso si te queda poco uso.
- **Solo en días laborables**: no se redacta ni se envía nada en tus días libres (según **Ajustes** > **Notificaciones** > **Horario laboral**). Lo que venza entonces espera hasta la mañana de tu siguiente día laborable. Activado para Trabajo y desactivado para Personal.
- De forma predeterminada, hace de 1 a 3 seguimientos. Siempre envía el mínimo y redacta los demás. Si considera que es mejor parar, el borrador explica por qué ("Tu Machine pararía aquí: 9 correos sin respuesta desde agosto") y no está marcado. Puedes enviarlo, omitirlo o elegir **Parar los seguimientos aquí**. Nunca supera el máximo.
- **Etapas**: **Todas las etapas abiertas**, es decir, no la última etapa del tablero ni Estancado o rechazado. **Personalizar** te permite activar o desactivar etapas y elegir un tiempo de espera para cada una.
- **Canales**: los canales conectados que pueden enviar mensajes. El seguimiento se envía por el mismo canal que el último mensaje. **Cambiar de canal si no hay respuesta** prueba el siguiente canal permitido.
- **Mover a Estancado o rechazado después del último**: activado si el tablero tiene esa fila.

## Preguntar antes de enviar o enviar automáticamente

**Pregúntame antes de enviar** es la opción predeterminada: los borradores esperan en tus tareas. **Enviar sin preguntar** da permiso permanente para ese tablero o proyecto, para correos dirigidos a personas que ya participan en la conversación. Si algo no es habitual o falla, o el mensaje va dirigido a alguien nuevo, también espera a que lo revises. El nivel de precaución siempre pregunta. Un seguimiento nunca se envía dos veces.

Los seguimientos nunca te avisan, ni con notificaciones push ni por correo: sus borradores esperan en tu lista y en el resumen de la mañana.

Si ya hay una tarea que espera una respuesta en esa conversación, en **Esperando a otros**, el seguimiento se añade a esa tarea. Vuelve cuando toque insistir, con **Escribe un recordatorio breve**, en lugar de crear otra tarea.

Justo antes de enviar un seguimiento, se vuelve a comprobar el hilo. Si alguien ha escrito desde que se creó el borrador, no se envía: "No se ha enviado: hay un mensaje nuevo en el hilo". La tarea muestra el mensaje, quién lo ha escrito y cuándo, junto con **Leerla** y **Rehacer para este mensaje**. Esta opción pide un borrador nuevo que tenga en cuenta el mensaje.

## Revisarlos

Los seguimientos de un tablero aparecen en una sola tarea, nunca en una tarea por correo. Mientras se redactan, aparece "Redactando 3 seguimientos…" y luego "8 seguimientos listos para Alpha testers".

**Revisar** los muestra uno debajo de otro, completos, para que puedas leerlos todos desplazándote por la lista. **Enviar**, **Editar** y **Omitir** aparecen en el seguimiento actual. Con el teclado, j y k (o las flechas) permiten moverse, Intro envía, e edita, s omite (y, si la vuelves a pulsar, deshace la acción), x marca o desmarca y c cambia el texto. **Enviar todos los marcados** envía los que sigan marcados.

Cada seguimiento incluye su borrador. Si no se puede redactar, indica qué hace falta primero ("No hay borrador. Primero hace falta saber a quién va dirigido.") y no está marcado. **Escríbelo** pide el borrador igualmente. Si un borrador tiene más de un destinatario posible, aparece "Destinatario: elige uno al enviar" y **Enviar** te pide que elijas.

**Omitir** desmarca un borrador y lo mueve al final de la lista, donde aparece como omitido con la opción **Deshacer**. Se omite definitivamente al cerrar la revisión. Puedes recuperar uno omitido con **Recuperar** en los seguimientos del proyecto o en su tarea, dentro de Hecho, siempre que no haya llegado un seguimiento más reciente. El seguimiento de un solo proyecto es una tarea normal.

**Pedir cambios…** vuelve a redactar todos los borradores marcados o solo el actual, según lo que le indiques. No se envía nada y **Deshacer cambio** recupera el texto anterior. Mientras el cuadro esté abierto o se esté redactando de nuevo, no se puede enviar nada. Si un borrador cambia, vuelve a mostrarse antes de poder enviarlo.

Cuando se envían varios seguidos, también con la opción Enviar sin preguntar, cada buzón envía uno cada 30 a 45 segundos. La tarea muestra el progreso: "Enviando 3 de 8…". **Dejar de enviar** detiene los demás: el que ya esté en camino se envía, y los otros vuelven a la revisión como borradores para enviarlos más tarde ("Envío detenido. 1 enviado, 11 guardados como borradores.").

## Correos enviados antes de que tu Machine los leyera

También cuentan los correos que enviaste desde otra aplicación antes de que tu Machine leyera ese buzón. Lee la conversación (o, si no puede, los correos anteriores que estén citados en el último mensaje), así que tres correos sin respuesta cuentan como tres y el plazo de "Sin respuesta durante" empieza desde el primero. Si ya has llegado al máximo, no redacta otro seguimiento.

## Cuándo se detiene

Los seguimientos se detienen cuando responden, cuando se gana, se pierde o se archiva el proyecto, cuando se mueve a una etapa cerrada y cuando pospones u omites uno. Antes de redactar, tu Machine comprueba la conversación por si hay algo más reciente, para no insistirle a alguien que ya haya respondido por otro medio.

Un seguimiento también se cierra si alguien ya ha vuelto a escribir en esa misma conversación. El seguimiento de otro proyecto nunca cuenta. Si tu Machine considera que no hace falta por otro motivo, la tarea sigue abierta y explica por qué. Tú decides.

**Pausar** en **Seguimientos…** pone en pausa un tablero o proyecto sin desactivar los seguimientos: no se redacta ni se envía nada, no termina ninguna ronda y las tareas de seguimiento abiertas siguen abiertas. Elige cuándo reanudar o pulsa **Reanudar** cuando quieras. La espera continúa donde se quedó y lo que ya venció llega de uno en uno. Mientras tanto, aparece **En pausa**.

Después del último seguimiento sin respuesta, el proyecto muestra "Sin respuesta después de 3 seguimientos" y pasa a Estancado o rechazado si esa opción está activada. Si se detiene antes de enviar alguno, aparece "Seguimientos detenidos" y el proyecto permanece en su etapa.

Si el correo rebota y la persona tiene otra dirección, el seguimiento se envía a esa dirección ("El correo ha rebotado. Ahora se enviará a <address>"). Si la dirección de un borrador rebota antes de que se envíe, se retiene: "No se ha enviado: ha rebotado <address>". Se cambia a la otra dirección y espera a que pulses Enviar.

También puede aparecer una dirección distinta para reenviar un correo. Si, desde el mismo buzón y en los últimos siete días, enviaste el mismo asunto y el mismo texto a una sola dirección más, y ambos correos forman parte del seguimiento, se utiliza el hilo del reenvío. Si un seguimiento estaba esperando a que eligieras una dirección, el borrador se prepara de nuevo cuando ya se conoce la dirección.

Si no hay otra dirección, los seguimientos pasan a LinkedIn o WhatsApp cuando esté permitido y tengas una conversación allí. De lo contrario, se detienen y aparece "El correo ha rebotado". Si el proyecto es importante, se crea una tarea para buscar una dirección nueva.

## Dónde verlo

En el encabezado del tablero aparece "Seguimientos activados, siguiente el jue.". En el tablero, cada proyecto muestra el próximo seguimiento o que ya está listo. En la página del proyecto puedes ver lo que se ha enviado, incluidos los mensajes enviados automáticamente.

Los seguimientos esperan si tu Machine está ocupada o cerca del límite de uso, y se ponen al día más tarde. Con la IA incluida, comparten el espacio mensual para borradores con las tareas preparadas con antelación, así que nunca lo agotan. En un tablero compartido, solo hace seguimiento la Machine de quien sea propietario del proyecto.
