---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como en un CRM. Descubre qué se comparte, qué nunca se comparte y cómo mantener algo en privado.
covers: team-graph
code: machine/shared_graph/core.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: 0f3c3db0b92c960f
---
En un Fleet de trabajo, tu Machine puede compartir el trabajo con clientes con las Machines de tus compañeros, como en un CRM compartido. Es **Experimental** y está desactivado de forma predeterminada.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que se lo ha comunicado a sus empleados. Todos pueden ver si está activado.

Si se exige el correo o el calendario de trabajo de todos, también se activa. Después, cada persona elige qué más compartir en **Tus conexiones**. La primera vez que un nuevo compañero comparte algo, se espera una hora para que pueda mantenerlo en privado primero.

## Tus conexiones

**Tus conexiones**, en **Qué se comparte**, muestra cada conexión con un interruptor. Las conexiones de trabajo del dominio de tu Fleet están activadas de forma predeterminada. Las de dominios de otras empresas están desactivadas y muestran «Otra empresa, no compartida». Esto también se aplica a las conexiones de tu propia empresa cuando el Fleet pertenece a un cliente. Las conexiones personales nunca se comparten. Al desactivar una conexión, se retira lo que se había compartido.

El calendario de otra persona que lees con tu propia cuenta aparece con su propio nombre, como personal.

Aunque una conexión esté activada, cada conversación se clasifica por separado. El Slack de tu empresa solo cuenta como comunicación entre compañeros. Solo un chat de Slack Connect con otra empresa puede ser trabajo con clientes. Las conversaciones personales, solo entre compañeros, sensibles y automatizadas no se comparten, a menos que compartas alguna por tu cuenta.

## Obligatorio en el Fleet

En **Obligatorio en el Fleet**, un administrador puede exigir el **Correo de trabajo** y el **Calendario de trabajo** de todos en el dominio del Fleet, después de confirmar que la empresa se lo ha comunicado a sus empleados. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias muestran «Obligatorio por» tu Fleet y no se pueden desactivar. Las conversaciones que mantienes en privado siguen siendo privadas.

## Qué se comparte con el equipo

- Conversaciones con clientes: correos de trabajo con personas ajenas a tu empresa, incluidos los archivos adjuntos. Si tu buzón no permite incluir alguno, la conversación se comparte sin él y aparece el aviso «no disponible».
- Reuniones con clientes: una breve línea en la Cronología, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una cronología breve. En **Cronología**, **Míos** muestra tus copias. **Equipo** añade lo que tus compañeros han compartido contigo. Si hay copias del mismo mensaje, solo cuenta una y tu copia conserva sus acciones. Pasa el cursor o toca **via … +3** para ver a todos los compañeros que compartieron ese mensaje.
- Una copia pequeña del logotipo de una organización y de la foto de trabajo de una persona, obtenida mediante una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten fotos de Google Contacts, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.
- En un tablero del equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. Las conversaciones sensibles, como las de negocios, y los chats solo entre compañeros no se comparten.
- Recuentos y fechas del [resumen del equipo](fleet.md#brief-requests) de un compañero.
- Respuestas cuando un compañero pregunta quién conoce a alguien o necesita contexto sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Antes de escribirle a alguien

Cuando escribes a un cliente con quien un compañero acaba de hablar, aparece una línea discreta encima del cuadro de mensaje, por ejemplo: «Ada les escribió ayer». Aparece al responder en tu [Bandeja de entrada](inbox.md), en el borrador de una tarea y al redactar un [correo nuevo](email-composer.md). Tócala para leer lo que compartió tu compañero. No retrasa el envío del mensaje.

Aparece cuando un compañero fue el último del equipo en escribirle o reunirse con esa persona durante los últimos 7 días, en una conversación en la que tú no participas. Cuando ya le hayas escrito o te hayas reunido con esa persona, desaparece.

Una reunión solo cuenta si todo el equipo puede leer la reunión en sí, por ejemplo, si está en un tablero compartido, y tu compañero estaba invitado.

Solo utiliza información que todo el equipo ya puede consultar en las cuentas de trabajo de la empresa del Fleet. Si mueves una conversación a Personal, no aparece ninguna línea. Si dos Fleets usan el mismo dominio de correo, solo aparece en las cuentas que hayas asignado a la empresa de ese Fleet. Tampoco aparece ninguna línea para una conversación privada, personal, sensible o compartida con personas concretas. Lo mismo ocurre si un compañero se ha ido o ha dejado de compartir, o si se ha desactivado el uso compartido en el Fleet.

## Qué no se comparte automáticamente

- Conversaciones sensibles: compra o venta de empresas, inversiones, negociaciones, RR. HH. y contratación, asuntos legales, salud, dinero y seguridad. Ni siquiera se indica que existen.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Conversaciones solo entre compañeros, correo personal y cualquier contenido de una cuenta personal. El contenido personal nunca se comparte, ni siquiera si tocas Equipo.
- Cualquier contenido que hayas marcado como **Mantener en privado**, y los tableros y proyectos configurados como Solo tú.
- Las personas que sean personales para ti, como tu familia o tus amigos, y sus correos. Si forman parte de un proyecto, este se comparte con su tablero, pero sin incluirlos.

Cada conversación se clasifica según su contenido, y la clasificación puede ser incorrecta. Comprueba qué se compartiría y usa Mantener en privado para corregirlo. Si compartes una conversación con el equipo o con personas concretas, se ignora la etiqueta de contenido sensible. Comprueba quién podrá verla.

## Compartir un tablero con personas concretas

En el menú **⋯** de un tablero, toca **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán sus proyectos con cronologías completas: correos, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y movimientos. También se comparten los proyectos sensibles, como los de negocios.

Las conversaciones personales y las que solo son entre compañeros no se comparten. Tampoco se comparten las conversaciones con tu familia o tus amigos, los correos automatizados ni las conexiones que no hayas seleccionado.

- Los proyectos que añadas al tablero más adelante también se compartirán. Si quitas un proyecto del tablero, dejará de compartirse.
- Si quitas a una persona o no eliges a nadie, el contenido se retirará de su Machine.
- Para compartir una sola conversación con personas concretas, toca su etiqueta y luego **Compartir con…**. Puedes compartir correos de trabajo sensibles o automatizados, pero nunca conversaciones personales ni conversaciones solo entre compañeros.

## Si no está claro, espera

Si tu Machine no está segura, no comparte el contenido. Las conversaciones esperan en **¿Compartir esto?**, agrupadas por tipo, como «Intercambios con socios y sobre ofertas», y cada una incluye una sugerencia:

- **Compartir con el equipo**: con todos los miembros del Fleet.
- **Compartir con…**: solo con los compañeros que elijas, por ejemplo, con un miembro del tablero para hablar de inversores.
- **Mantener en privado**: solo tú podrás verlo.

Una sola acción resuelve todo un grupo. Abre un grupo para desmarcar las conversaciones que quieras decidir por separado.

Las conversaciones sobre la compra, venta o inversión en una empresa, así como los asuntos de los consejos de administración, son sensibles, por lo que no esperan aquí. El trabajo diario con una empresa colaboradora sí cuenta como trabajo con clientes.

## Antes de compartir por primera vez

La primera vez que compartas algo, se enviará automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para ver, por organización, las conversaciones con clientes que se compartirían. Toca **Mantener en privado** en las que quieras excluir o **Compartir ahora** para enviarlas de inmediato. Los administradores pueden ver quién aún no ha compartido nada.

## Qué se comparte

Mientras el uso compartido esté activado, **Fleet** › **Qué se comparte** muestra todo: el recuento por tipo, cada conversación compartida y el motivo por el que se compartió, las conversaciones que aparecen en **¿Compartir esto?** y lo que mantienes en privado. Toca un asunto para leerlo. **Ajustes** y la etiqueta de cada conversación también llevan a esta página.

Las conversaciones nuevas con clientes esperan una hora antes de compartirse, para que tengas tiempo de cambiar de opinión. Se comparten durante la media hora siguiente. Al dejar de compartir o marcar algo como **Mantener en privado**, el cambio llega al equipo en un máximo de 5 minutos.

## Dejar de compartir

Toca la etiqueta **Equipo** de una conversación y luego **Dejar de compartir**. La Machine de cada compañero eliminará la conversación, sus archivos adjuntos y las líneas correspondientes de la cronología, o lo hará cuando vuelva a conectarse. Es posible que alguien ya la haya leído.

Si marcas una persona, organización o proyecto como **Mantener en privado**, dejará de compartirse todo su contenido.

Si mantienes en privado dos conversaciones con la misma empresa, tu Machine te preguntará una vez si quieres mantener siempre en privado todo el contenido de esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Incorporaciones y nuevos dispositivos

Un administrador permite que cada persona se una una sola vez. La solicitud aparece en **Tareas** para cada administrador y cuenta la primera respuesta. Después, compartir no requiere más vistos buenos.

Mientras esperan, la persona nueva puede ver en su Graph y en el Fleet qué administradores aún deben aprobar su acceso. **Míos** y **Equipo** aparecen unos segundos después del visto bueno, sin tener que actualizar la página.

Una nueva Machine de alguien que ya forma parte del equipo recibe el Graph del equipo al cabo de 24 horas. Mientras tanto, los administradores pueden tocar **No es suyo** para impedir que se comparta.

## Cuando alguien se va

Desde ese momento, no recibirá nada nuevo. Lo que haya compartido seguirá disponible para el equipo. Un administrador también puede **Sacar** a alguien y **Volver a compartir** más adelante.

## Desactivar el uso compartido para todos

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. Dejará de compartirse contenido nuevo y la página lo indicará.

**Desactivar** conserva lo que los compañeros ya tienen. **Desactivar y quitar los datos compartidos** hace que todas las Machines los eliminen. Si se vuelve a activar el uso compartido, cada persona revisará primero el contenido.

## Dejar de compartir tu propio trabajo

Desactiva tus conexiones en **Tus conexiones**, salvo que el Fleet las exija. Se retirará lo que se haya compartido desde ellas.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
