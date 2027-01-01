---
title: Familia
area: fleet
summary: Un Fleet familiar gratis para hasta 6 personas: consulta cuándo están libres, comparte tareas y planes, y haz preguntas.
covers: family
code: machine/fleet/family.py, machine/fleet/family_questions.py, dashboard.html
order: 6
keywords: family, household, shared to-dos, shopping list
translated: fbabecedae23e1a7
---
## Qué hace

- Encuentra un horario: «¿Cuándo estamos todos libres el sábado?». Solo se comparten los horarios ocupados. Si no se conoce el calendario de alguien, o solo se conoce en parte, se indica quién es. Esos horarios nunca cuentan como libres.
- Tareas: pídele a alguien de tu familia que haga algo. Puede aceptar o rechazar.
- Planes: propón uno. Todos responden «Me apunto» o «No puedo». «Me apunto» lo añade a tu calendario de Google, sin invitar a nadie. Puedes deshacerlo para quitarlo. Si The Machine no puede modificar ningún calendario, te da un enlace para añadirlo tú.

Las preguntas de trabajo no pasan por un Fleet familiar.

## Pregúntale a la Machine de alguien

En el panel de tu Familia, en la pestaña Fleet, elige a una persona y pregúntale: «¿Hay novedades sobre la alfombra?».

- Su Machine prepara un borrador de respuesta a partir de sus mensajes personales. La persona ve el borrador y los mensajes de los que sale, puede cambiarlo si quiere y enviarlo. No te llega nada antes, salvo que haya configurado [Siempre](family.md#always-for-one-person) para ti.
- La respuesta aparece en el panel de tu Familia y como aviso. Si pasan tres días sin respuesta, aparece **Sin respuesta**.
- En el borrador se omiten el trabajo, lo que esté marcado como sensible o se mantenga en privado, y los códigos, enlaces y números de cuenta. Tu Machine también tiene cuidado con los regalos y las sorpresas, pero se le puede escapar alguno. Si no está segura, no prepara ningún borrador y respondes con tus propias palabras.
- Si la pregunta no trata de un asunto doméstico corriente, no se prepara ningún borrador ni se busca nada. Solo ves la pregunta.
- Todas las preguntas que te hacen, y exactamente lo que se envía, aparecen en [Actividad](activity.md).
- ¿No quieres que alguien te haga preguntas? Configura **Nunca** para esa persona en el panel Compartir. No se lo diremos.
- Una Machine que no esté actualizada todavía no puede responder. Verás un aviso.

## Siempre para una persona

En el panel Compartir, **Añadir una excepción** configura **Siempre** para las preguntas de una persona. A partir de entonces, las respuestas sobre asuntos domésticos corrientes se le envían automáticamente, también si son sobre algo que aún no conocía.

- Te pregunta primero sobre salud, dinero, trabajo, problemas legales, regalos y sorpresas, relaciones, contraseñas y códigos, cualquier asunto privado o confidencial, los asuntos de otras personas o dónde estás. También si algo no está claro. Puede que se le escape algo, así que configúralo para alguien a quien normalmente responderías de todos modos.
- Primero recibes una notificación con **Detener**. La tarea muestra la respuesta y sus mensajes: puedes cambiarla, **Enviar ahora**, **Detener** o **Rechazar**. Si no haces nada, se envía entre 10 y 18 minutos después. Por la noche, espera hasta la mañana.
- Cerca de las fiestas en las que se suelen hacer regalos y de su cumpleaños, te pregunta antes sobre cualquier cosa que se haya comprado o reservado.
- Las respuestas solo se envían si proceden de un correo de un remitente verificado por tu servicio de correo, o de un hilo en el que hayas escrito. Si un mensaje posterior cambia las cosas, o trata de otra casa, coche o persona, te pregunta primero.
- Como máximo, 3 al día. La otra persona ve que la respuesta se envió automáticamente. **Actividad** también muestra cada respuesta, con **Pregúntame primero** para desactivar Siempre.

## Sugerencias para invitar

Si una tarea trata de planes familiares con alguien que aún no está en tu Familia, como «¿Quién recoge a los niños el miércoles?», puede sugerirte que invites a esa persona.

- **Invitar** muestra su dirección y el correo que recibiría. No se envía nada hasta que pulses **Enviar invitación**. ¿Aún no tienes un Fleet familiar? Primero tienes que ponerle un nombre.
- En una Machine alojada, todo esto ocurre en la app. En tu ordenador, se abre tu cuenta en una pestaña nueva.
- La misma invitación aparece en la página de esa persona en [Graph](graph.md): **Invitar a tu Familia**.
- **Ahora no** la oculta durante 90 días.
- Solo se sugiere para personas de tu familia, según tu Graph o lo que tú hayas dicho. Nunca para contactos de trabajo, personas que ya estén en tu Familia ni alguien que tenga una invitación pendiente. Como máximo, una vez por persona.
- Desactívalo en **Ajustes**, **General**, en Fleet: **Sugerir invitar a la familia**.

## Ya lo has hecho

Si recibís el mismo correo, factura o formulario y uno de los dos marca su tarea como hecha, en la tarea de la otra persona aparece «Robin lo hizo · sáb, 7 de nov».

- **Hecho** cierra tu tarea. **Aún hace falta** la mantiene y oculta el mensaje.
- Nada se cierra automáticamente.
- Un recordatorio con el mismo enlace al formulario cuenta como la misma tarea.
- Solo se comparte un código, nunca la tarea. Desactívalo en el panel Compartir: Tareas que ya has hecho.

## Reglas

De forma predeterminada, se comparten los horarios libres y ocupados, y se te pregunta antes en el caso de las tareas, los planes y las preguntas. Cámbialo en el panel Compartir: consulta [Reglas para compartir](sharing-rules.md).

Un Fleet familiar es gratis. Las Machines alojadas en él cuestan {price.family_pair} al mes por las dos primeras en conjunto y, a partir de ahí, {price.family_seat} por cada una, sin IVA. Consulta [Planes y facturación](plans-and-billing.md).
