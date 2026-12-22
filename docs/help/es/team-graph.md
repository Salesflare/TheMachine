---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como en un CRM. Descubre qué se comparte, qué no y cómo mantener algo en privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 09ca7d67ba09ed54
---
En un Fleet de trabajo, tu Machine puede compartir trabajo con clientes con las Machines de tus compañeros, como en un CRM compartido. Es **Experimental** y está desactivado de forma predeterminada.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que ha informado a sus empleados. Todos pueden ver si está activado.

Si el Fleet exige el correo de trabajo o el calendario de todos, también se activa. Después, cada persona elige qué más compartir en **Tus conexiones**. Cuando se incorpora un compañero nuevo, su primer contenido no se comparte hasta que pasa una hora, para que pueda mantenerlo en privado antes.

## Tus conexiones

En **Qué se comparte**, **Tus conexiones** muestra cada conexión con un interruptor. Las conexiones de trabajo del dominio de tu Fleet están activadas de forma predeterminada. Las de otro dominio de empresa están desactivadas y muestran «Otra empresa, no se comparte». Esto también se aplica al dominio de tu empresa cuando el Fleet pertenece a un cliente. Las conexiones personales nunca se comparten. Si desactivas una conexión, se retira lo que se había compartido.

Los calendarios de otras personas a los que accedes con tu propia cuenta aparecen con su nombre y como personales.

Aunque una conexión esté activada, cada hilo se clasifica por separado. El Slack de tu empresa solo cuenta como comunicación con compañeros. Un chat de Slack Connect con otra empresa sí puede ser trabajo con clientes. Los hilos personales, solo con compañeros, sensibles y automatizados no se comparten, salvo que compartas uno manualmente.

## Obligatorio en el Fleet

Un administrador puede exigir el **Correo de trabajo** y el **Calendario de trabajo** de todos en el dominio del Fleet, en **Obligatorio en el Fleet**, después de confirmar que la empresa ha informado a sus empleados. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias muestran «Obligatorio en» seguido del nombre de tu Fleet y no se pueden desactivar. Los hilos que mantengas en privado seguirán siendo privados.

## Qué se comparte con el equipo

- Hilos con clientes: correo de trabajo con personas ajenas a tu empresa, incluidos los archivos adjuntos. Si tu buzón no permite compartir alguno, se comparte el hilo sin el archivo y se indica «no disponible».
- Reuniones con clientes: una breve entrada en la Cronología, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una cronología breve. En **Cronología**, **Míos** muestra tus copias. **Equipo** añade lo que tus compañeros han compartido contigo. Las copias de un mismo mensaje cuentan una sola vez y tu copia conserva sus acciones. Pasa el cursor o toca **vía … +3** para ver a todos los compañeros que han compartido ese mensaje.
- Una copia pequeña del logotipo de una organización y de la foto de trabajo de una persona, obtenida mediante una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.
- En un tablero del equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. Los elementos sensibles, como las negociaciones, y los chats solo con compañeros no se comparten.
- El número y las fechas del [resumen del equipo](fleet.md#brief-requests) de un compañero.
- Respuestas cuando un compañero pregunta quién conoce a alguien o quiere contexto sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Qué no se comparte automáticamente

- Hilos sensibles: sobre comprar o vender una empresa, inversiones, negociaciones, RR. HH. y contratación, temas legales, Salud, dinero y seguridad. Ni siquiera se comparte que existen.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Hilos solo con compañeros, correo personal y cualquier contenido de una cuenta personal. El contenido personal nunca se comparte, ni siquiera si tocas **Equipo**.
- Cualquier elemento que hayas marcado como **Mantener en privado**, además de los tableros y proyectos configurados como Solo tú.
- Personas que para ti son personales, como tus familiares o amigos, y sus correos. Si participan en un proyecto, este se comparte con su tablero, pero sin incluirlos a ellos.

Cada hilo se evalúa según el tema del que trata, y la evaluación puede ser incorrecta. Comprueba qué se compartiría y usa Mantener en privado para corregirlo. Si compartes un hilo con el equipo o con personas concretas, se ignora cualquier etiqueta de contenido sensible. Comprueba quién tendrá acceso.

## Compartir un tablero con las personas que elijas

En el menú **⋯** de un tablero, toca **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán los proyectos del tablero con toda su cronología: correo, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y movimientos. También se compartirán los elementos sensibles, como las negociaciones.

Los hilos personales y los que son solo con compañeros no se comparten. Tampoco se comparten tus familiares y amigos, el correo automatizado ni las conexiones que no hayas seleccionado.

- Los proyectos que añadas al tablero más adelante también se compartirán. Si quitas un proyecto, dejará de compartirse.
- Si quitas a alguien o no eliges a nadie, se retirará el contenido de su Machine.
- Para compartir un hilo con personas concretas, toca su etiqueta y luego **Compartir con…**. Puedes incluir correos de trabajo sensibles o automatizados, pero nunca hilos personales ni solo con compañeros.

## Si no hay certeza, espera

Si tu Machine no está segura, no comparte el contenido. Los hilos quedan pendientes en **¿Compartir esto?**, agrupados por tipo, por ejemplo, «Intercambios con socios y anuncios», y cada grupo incluye una sugerencia:

- **Compartir con el equipo**: todo el mundo en el Fleet.
- **Compartir con…**: solo los compañeros que elijas, por ejemplo, un miembro del tablero para hablar de negociaciones con inversores.
- **Mantener en privado**: el contenido se queda contigo.

Con un toque decides qué hacer con todo un grupo. Abre el grupo para desmarcar los hilos que quieras decidir uno por uno.

Las conversaciones sobre comprar, vender o invertir en una empresa, y los asuntos de la junta directiva, son sensibles, así que no aparecen aquí. El trabajo cotidiano con una empresa asociada sí cuenta como trabajo con clientes.

## Antes de compartir por primera vez

Tu primer contenido se comparte automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para ver, por organización, los hilos con clientes que se compartirían. Toca **Mantener en privado** en los que quieras excluir o **Compartir ahora** para compartirlos de inmediato. Los administradores pueden ver quién aún no ha compartido nada.

## Qué se comparte

Mientras compartir esté activado, **Fleet** › **Qué se comparte** muestra todo: el número de elementos de cada tipo, cada hilo compartido y el motivo, los hilos pendientes en **¿Compartir esto?** y lo que mantienes en privado. Toca un asunto para leerlo. También puedes llegar aquí desde **Ajustes** y desde la etiqueta de cada hilo.

Los hilos nuevos con clientes esperan una hora antes de compartirse, para que puedas cambiar de opinión. Después, se comparten en un plazo de media hora. Si dejas de compartir un hilo o lo marcas como **Mantener en privado**, el cambio llega al equipo en un máximo de 5 minutos.

## Dejar de compartir

Toca la etiqueta **Equipo** de un hilo y luego **Dejar de compartir**. La Machine de cada compañero elimina el hilo, sus archivos adjuntos y las entradas correspondientes de la cronología. Si está desconectada, lo hará cuando vuelva a estar en línea. Es posible que alguien ya lo haya leído.

Si marcas a una persona, organización o proyecto como **Mantener en privado**, dejas de compartir todo su contenido.

Si mantienes en privado dos hilos de la misma empresa, tu Machine te preguntará si quieres mantener siempre en privado todo lo relacionado con esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Incorporaciones y dispositivos nuevos

Un administrador autoriza a cada persona una sola vez. La solicitud aparece en **Tareas** para todos los administradores y cuenta la primera respuesta. Después, no hace falta volver a pedir permiso para compartir.

Hasta que se autorice, el Graph y el Fleet de la persona nueva indican qué administradores deben aprobarla. **Míos** y **Equipo** aparecen unos segundos después de la autorización, sin tener que volver a cargar la página.

Si alguien que ya forma parte del equipo estrena Machine, recibirá el Graph del equipo después de 24 horas. Mientras tanto, los administradores pueden tocar **No es suyo** para impedir que se comparta.

## Cuando alguien se va

A partir de ese momento, no recibirá nada nuevo. Lo que haya compartido seguirá con el equipo. Un administrador también puede **Sacar** a esa persona y **Volver a compartir** su contenido más adelante.

## Desactivar para todo el mundo

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. No se compartirá nada nuevo y la página lo indicará.

**Desactivar** conserva lo que ya tienen los compañeros. **Desactivar y quitar los datos compartidos** hace que todas las Machines lo eliminen. Si se vuelve a activar la función, cada persona tendrá que revisar el contenido antes de compartirlo de nuevo.

## Dejar de compartir tu propio trabajo

Desactiva tus conexiones en **Tus conexiones**, salvo que el Fleet las exija. Se retirará lo que se había compartido.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
