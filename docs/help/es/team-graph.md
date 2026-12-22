---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como en un CRM. Qué se comparte, qué no se comparte nunca y cómo mantener algo en privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: c7a14ee99dea7de4
---
En un Fleet de trabajo, tu Machine puede compartir el trabajo con clientes con las Machines de tus compañeros, como en un CRM compartido. Es **Experimental** y está desactivado de forma predeterminada.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que ha informado a sus empleados. Todos pueden ver si está activado.

Si se exige el correo o el calendario de trabajo de todos, también se activa. Después, cada persona elige qué más comparte en **Tus conexiones**. Lo que comparta un compañero nuevo por primera vez se espera una hora, para que pueda mantenerlo en privado antes.

## Tus conexiones

**Tus conexiones**, en **Qué se comparte**, muestra cada conexión con un interruptor. Las conexiones de trabajo del dominio de tu Fleet están activadas de forma predeterminada. Las de dominios de otras empresas están desactivadas y muestran «Otra empresa, no compartida». Esto también se aplica a las de tu propia empresa si el Fleet es de un cliente. Las conexiones personales nunca se comparten. Al desactivar una conexión, se retira lo que se había compartido.

Los calendarios de otras personas que consultas con tu propia cuenta aparecen con su nombre y como personales.

Dentro de una conexión activada, cada hilo se clasifica por separado. El Slack de tu empresa solo cuenta como comunicación entre compañeros. Solo un chat de Slack Connect con otra empresa puede ser trabajo con clientes. Los hilos personales, solo entre compañeros, sensibles y automatizados no se comparten, a menos que compartas alguno tú.

## Obligatorio en el Fleet

Un administrador puede exigir el **Correo de trabajo** y el **Calendario de trabajo** de todos en el dominio del Fleet, en **Obligatorio en el Fleet**, después de confirmar que la empresa ha informado a sus empleados. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias muestran «Obligatorio por» tu Fleet y no se pueden desactivar. Los hilos que mantengas en privado seguirán siendo privados.

## Qué se comparte con el equipo

- Hilos con clientes: correos de trabajo con personas ajenas a tu empresa, incluidos los archivos adjuntos.
- Reuniones con clientes: una breve nota en la Cronología, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una cronología breve. En **Cronología**, **Míos** muestra tus copias. **Equipo** añade lo que tus compañeros han compartido contigo. Las copias de un mismo mensaje cuentan como una sola, y tu copia conserva sus acciones. Pasa el cursor o toca **vía … +3** para ver a todos los compañeros que compartieron ese mensaje.
- Una copia pequeña del logotipo de una organización y de la foto de trabajo de una persona, obtenida de una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten fotos de contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.
- En un tablero de Equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. No se comparten los elementos sensibles, como las negociaciones, ni los chats solo entre compañeros.
- El número y las fechas de las solicitudes del [resumen de equipo](fleet.md#brief-requests) de un compañero.
- Respuestas cuando un compañero pregunta quién conoce a alguien o quiere información sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Qué no se comparte automáticamente

- Hilos sensibles: compra o venta de empresas, inversiones, negociaciones, RR. HH. y contratación, asuntos legales, salud, dinero y seguridad. Ni siquiera se comparte que existen.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Hilos solo entre compañeros, correos personales y cualquier cosa de una cuenta personal. Lo personal nunca se comparte, ni siquiera si tocas Equipo.
- Todo lo que hayas marcado como **Mantener en privado**, y los tableros y proyectos configurados como Solo tú.
- Las personas que sean personales para ti, como tu Familia o tus Amigos, y sus correos. Si participan en un proyecto, este se comparte con su tablero, pero sin incluirlos.

Cada hilo se clasifica según su contenido, y puede haber errores. Comprueba qué se compartiría y usa Mantener en privado para corregirlo. Si compartes un hilo tú con el equipo o con personas concretas, se ignora la etiqueta de contenido sensible. Comprueba quién tendrá acceso.

## Compartir un tablero con personas concretas

En el menú **⋯** de un tablero, toca **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán los proyectos del tablero, con su cronología completa: correos, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y movimientos. También se compartirán los elementos sensibles, como las negociaciones.

Los hilos personales y los que solo sean entre compañeros no se comparten. Tampoco se comparten tu Familia y tus Amigos, los correos automatizados ni las conexiones que no hayas seleccionado.

- Los proyectos que se añadan al tablero más adelante también se compartirán. Si se quita un proyecto del tablero, se retirará.
- Si quitas a alguien o no eliges a nadie, el contenido se retira de su Machine.
- Para compartir un solo hilo con personas concretas, toca su etiqueta y luego **Compartir con…**. Puede incluir correos de trabajo sensibles o automatizados, pero nunca hilos personales ni solo entre compañeros.

## ¿No lo tienes claro? Se espera

Si tu Machine no está segura, no comparte el contenido. Esos hilos se esperan en **¿Compartir esto?**, agrupados por tipo, como «Intercambios con socios y anuncios», y cada grupo incluye una sugerencia:

- **Compartir con el equipo**: todos los miembros del Fleet.
- **Compartir con…**: solo los compañeros que elijas, como un miembro del tablero para las conversaciones con inversores.
- **Mantener en privado**: el contenido solo estará disponible para ti.

Con un solo toque decides sobre todo un grupo. Abre un grupo para desmarcar los hilos que quieras decidir por separado.

Las conversaciones sobre la compra, venta o inversión en una empresa y los asuntos de la junta son sensibles, así que no aparecen aquí. El trabajo cotidiano con una empresa asociada sí cuenta como trabajo con clientes.

## Antes de compartir por primera vez

Tu primera publicación se comparte automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para ver, por organización, los hilos con clientes que se compartirían. Toca **Mantener en privado** en los que quieras excluir o **Compartir ahora** para compartirlos enseguida. Los administradores pueden ver quién aún no ha compartido nada.

## Qué se comparte

**Fleet** › **Qué se comparte** lo muestra todo: el número de elementos por tipo, cada hilo compartido y el motivo por el que se compartió, los que están en **¿Compartir esto?** y lo que mantienes en privado. Toca un asunto para leerlo. **Ajustes** y la etiqueta de cada hilo también llevan aquí.

Los hilos nuevos con clientes se esperan una hora antes de compartirse, para que tengas tiempo de cambiar de opinión. Después, se comparten en un plazo de media hora. Dejar de compartir y **Mantener en privado** se aplican para el equipo en un plazo de 5 minutos.

## Dejar de compartir

Toca la etiqueta **Equipo** de un hilo y luego **Dejar de compartir**. La Machine de cada compañero elimina el hilo, sus archivos adjuntos y las entradas correspondientes de la cronología, o lo hace cuando vuelve a conectarse. Es posible que alguien ya lo haya leído.

Al marcar a una persona, organización o proyecto como **Mantener en privado**, se deja de compartir todo su contenido.

Si mantienes en privado dos hilos de la misma empresa, tu Machine te preguntará una vez si quieres mantener siempre en privado todo lo relacionado con esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Incorporaciones y dispositivos nuevos

Un administrador da acceso a cada persona una sola vez. La solicitud aparece en **Tareas** para todos los administradores y cuenta la primera respuesta. Después, para compartir contenido ya no hace falta ningún visto bueno.

Hasta entonces, en el Graph y el Fleet de la persona nueva se muestra qué administradores tienen pendiente su solicitud. **Míos** y **Equipo** aparecen unos segundos después de dar el visto bueno, sin tener que volver a cargar la página.

Cuando alguien que ya pertenece al Fleet incorpora una Machine nueva, esta recibe el Graph del equipo al cabo de 24 horas. Mientras tanto, los administradores pueden tocar **No es suyo** para impedir que se comparta.

## Cuando alguien se va

Desde ese momento, no recibirá nada nuevo. Lo que haya compartido seguirá en el equipo. Un administrador también puede **Sacar** a alguien y **Volver a compartir** más adelante.

## Desactivarlo para todos

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. No se compartirá nada nuevo.

**Desactivar** conserva lo que ya tienen los compañeros. **Desactivar y quitar los datos compartidos** hace que todas las Machines lo eliminen. Cuando se vuelva a activar el uso compartido, cada persona tendrá que revisarlo antes.

## Dejar de compartir tu propio trabajo

Desactiva tus conexiones en **Tus conexiones**, a menos que el Fleet las exija. Se retirará lo que se haya compartido a través de ellas.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
