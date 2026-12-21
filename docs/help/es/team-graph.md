---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como en un CRM. Qué se comparte, qué nunca se comparte y cómo mantener algo en privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 3820d1429a4f9fa0
---
En un Fleet de trabajo, tu Machine puede compartir el trabajo con clientes con las Machines de tus compañeros, como en un CRM compartido. Es **Experimental** y viene desactivado.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que ha informado a su personal. Todos pueden ver si está activado.

Si se exige el correo o el calendario de trabajo de todos, también se activa. Después, cada persona elige qué más comparte en **Tus conexiones**. Lo que comparta un compañero nuevo por primera vez espera una hora, para que pueda mantenerlo en privado antes.

## Tus conexiones

En **Qué se comparte**, **Tus conexiones** muestra cada conexión con un interruptor. Las conexiones de trabajo del dominio de tu Fleet vienen activadas. Las de dominios de otras empresas vienen desactivadas y muestran «Otra empresa, no compartida». Las personales nunca se comparten. Si desactivas una conexión, se retira lo que se había compartido.

El calendario de otra persona que consultas con tu propia cuenta aparece con su nombre y como personal.

Dentro de una conexión activada, cada hilo se clasifica por separado. El Slack de tu empresa solo cuenta como conversaciones con compañeros. Un chat de Slack Connect con otra empresa sí puede ser trabajo con clientes. Los hilos personales, solo con compañeros, sensibles y automatizados no se comparten, a menos que compartas alguno tú.

## Obligatorio en el Fleet

En **Obligatorio en el Fleet**, un administrador puede exigir el **Correo de trabajo** y el **Calendario de trabajo** de todos en el dominio del Fleet, después de confirmar que la empresa ha informado a su personal. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias indican «Obligatorio en» tu Fleet y no se pueden desactivar. Los hilos que mantengas en privado seguirán siendo privados.

## Qué se comparte con el equipo

- Hilos con clientes: correos de trabajo con personas de fuera de tu empresa, incluidos los archivos adjuntos.
- Reuniones con clientes: una breve línea en la Cronología, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una breve cronología. En **Cronología**, **Míos** muestra tus copias. **Equipo** añade lo que tus compañeros han compartido contigo. Los duplicados de un mismo mensaje cuentan una sola vez y tu copia conserva sus acciones. Pasa el cursor o toca **vía … +3** para ver qué compañeros han compartido ese mensaje.
- Una pequeña copia del logotipo de una organización y de la foto de trabajo de una persona, obtenida de una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten imágenes de contactos de Google, WhatsApp, Telegram o Facebook, ni imágenes que hayas cambiado o quitado.
- En un tablero del equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. No se comparten los elementos sensibles, como las operaciones, ni los chats solo con compañeros.
- Recuentos y fechas del [resumen del equipo](fleet.md#brief-requests) de un compañero.
- Respuestas cuando un compañero pregunta quién conoce a alguien o quiere contexto sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Qué no se comparte automáticamente

- Hilos sensibles: compra o venta de una empresa, inversiones, negociaciones, Recursos Humanos y contratación, asuntos legales, salud, dinero y seguridad. Ni siquiera se indica que existen.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Hilos solo con compañeros, correos personales y cualquier cosa de una cuenta personal. Lo personal nunca se comparte, ni siquiera si tocas Equipo.
- Todo lo que hayas marcado como **Mantener en privado**, y los tableros y proyectos configurados como Solo tú.
- Alguien que sea personal para ti, como tu familia o tus amigos, y sus correos. Los proyectos en los que participe sí se comparten con su tablero, pero sin esa persona.

Cada hilo se clasifica según su contenido, y la clasificación puede ser incorrecta. Revisa qué se compartiría y usa Mantener en privado para corregirlo. Si compartes un hilo con el equipo o con personas concretas, se ignora la etiqueta de sensible. Comprueba quién podrá verlo.

## Compartir un tablero con personas concretas

En el menú **⋯** de un tablero, toca **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán sus proyectos con la cronología completa: correos, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y movimientos. También se compartirán los elementos sensibles, como las operaciones.

Los hilos personales y solo con compañeros no se comparten. Tampoco se comparten tu familia y tus amigos, los correos automatizados ni las conexiones que no hayas seleccionado.

- Los proyectos que se añadan al tablero más adelante también se compartirán. Si se quita un proyecto, se dejará de compartir.
- Si quitas a alguien o no eliges a nadie, el tablero se quitará de su Machine.
- Para compartir un hilo con personas concretas, toca su etiqueta y luego **Compartir con…**. Puedes incluir correos de trabajo sensibles o automatizados, pero nunca hilos personales ni solo con compañeros.

## ¿No lo tienes claro? Puede esperar

Si tu Machine no está segura, no comparte el contenido. Esos hilos esperan en **¿Compartir esto?**, agrupados por tipo, como «Intercambios con socios y anuncios», y cada grupo incluye una sugerencia:

- **Compartir con el equipo**: todos los miembros del Fleet.
- **Compartir con…**: solo los compañeros que elijas, como un miembro del tablero para hablar de negociaciones con inversores.
- **Mantener en privado**: el contenido solo lo verás tú.

Una pulsación permite decidir sobre todo un grupo. Abre un grupo para desmarcar los hilos que quieras decidir uno por uno.

Las conversaciones sobre comprar, vender o invertir en una empresa, y los asuntos de un consejo, son sensibles, así que no aparecen aquí en espera. El trabajo del día a día con una empresa asociada sí cuenta como trabajo con clientes.

## Antes de compartir por primera vez

Tu primera publicación se comparte automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para revisar los hilos con clientes que se compartirían, agrupados por organización. Toca **Mantener en privado** en los que quieras excluir o **Compartir ahora** para compartirlos de inmediato. Los administradores pueden ver quién aún no ha compartido.

## Qué se comparte

**Fleet** › **Qué se comparte** muestra todo: el recuento por tipo, cada hilo compartido y el motivo, los que están en **¿Compartir esto?** y lo que mantienes en privado. Toca un asunto para leerlo. **Ajustes** y la etiqueta de cada hilo también llevan aquí.

Los hilos nuevos con clientes esperan una hora antes de compartirse, para que tengas tiempo de cambiar de opinión. Después, se comparten en un plazo de media hora. Dejar de compartir y usar **Mantener en privado** se refleja para el equipo en un plazo de 5 minutos.

## Dejar de compartir

Toca la etiqueta **Equipo** de un hilo y luego **Dejar de compartir**. La Machine de cada compañero eliminará el hilo, sus archivos adjuntos y sus líneas de la cronología, o lo hará cuando vuelva a conectarse. Puede que alguien ya lo haya leído.

Si usas **Mantener en privado** en una persona, organización o proyecto, dejas de compartir todo su contenido.

Si mantienes en privado dos hilos de la misma empresa, tu Machine te preguntará una vez si quieres mantener siempre en privado todo lo de esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Cómo se unen personas y dispositivos nuevos

Un administrador da acceso a cada persona una sola vez. La solicitud aparece en **Tareas** para todos los administradores y cuenta la primera respuesta. Después, no hace falta volver a dar permiso para compartir.

Hasta entonces, el Graph y el Fleet de la persona nueva indican qué administradores tienen que responder. **Míos** y **Equipo** aparecen unos segundos después de dar el visto bueno, sin tener que volver a cargar la página.

La nueva Machine de alguien que ya forma parte del Fleet recibe el Graph del equipo al cabo de 24 horas. Mientras tanto, los administradores pueden tocar **No es suyo** para excluirla.

## Cuando alguien se va

Desde ese momento, no recibirá nada nuevo. Lo que haya compartido seguirá en el equipo. Un administrador también puede **Sacar** a alguien y **Volver a compartir** más adelante.

## Desactivar para todos

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. No se compartirá nada nuevo.

**Desactivar** conserva lo que ya tienen los compañeros. **Desactivar y quitar los datos compartidos** hace que todas las Machines los eliminen. Cuando se vuelve a activar la función, cada persona revisa el contenido antes de compartirlo de nuevo.

## Dejar de compartir tu propio trabajo

Desactiva tus conexiones en **Tus conexiones**, salvo que el Fleet las exija. Se retirará lo que se había compartido.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
