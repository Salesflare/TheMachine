---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como en un CRM. Descubre qué se comparte, qué no se comparte nunca y cómo mantener algo en privado.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: e2d66f14a5d59c2c
---
En un Fleet de trabajo, tu Machine puede compartir el trabajo con clientes con las Machines de tus compañeros, como en un CRM compartido. Es **Experimental** y está desactivado de forma predeterminada.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que ha informado a sus empleados. Todos pueden ver si está activado.

Si se exige el correo de trabajo o el calendario de todos, también se activa. Después, cada persona elige qué más comparte en **Tus conexiones**. Cuando se incorpora un compañero, su primer contenido no se comparte hasta que pasa una hora, para que pueda mantenerlo en privado primero.

## Tus conexiones

**Tus conexiones**, en **Qué se comparte**, muestra cada conexión con un interruptor. Las conexiones de trabajo cuyo dominio coincide con el del Fleet se activan de forma predeterminada. Las de dominios de otras empresas se desactivan de forma predeterminada y muestran «Otra empresa, no compartida». Las personales nunca se comparten. Si desactivas una conexión, se retira lo que se había compartido.

El calendario de otra persona que consultas con tu propia cuenta aparece con su propio nombre, como personal.

Dentro de una conexión activada, cada conversación se clasifica por separado. El Slack de tu empresa solo cuenta como conversaciones con compañeros. Solo un chat de Slack Connect con otra empresa puede ser trabajo con clientes. Las conversaciones personales, solo con compañeros, sensibles y automatizadas quedan fuera, a menos que compartas alguna tú.

## Obligatorio en el Fleet

Un administrador puede exigir que todos usen su **Correo de trabajo** y su **Calendario de trabajo** del dominio del Fleet, en **Obligatorio en el Fleet**, después de confirmar que la empresa ha informado a sus empleados. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias muestran «Obligatorio por» y el nombre del Fleet, y no se pueden desactivar. Las conversaciones que mantengas en privado seguirán siendo privadas.

## Qué se comparte con el equipo

- Conversaciones con clientes: correos de trabajo con personas ajenas a tu empresa, incluidos los archivos adjuntos.
- Reuniones con clientes: una breve línea en la **Cronología**, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una cronología breve. En **Cronología**, **Míos** muestra tus copias. **Equipo** añade lo que tus compañeros han compartido contigo. Las copias del mismo mensaje cuentan una sola vez, y tu copia conserva sus acciones. Pasa el cursor o toca **vía … +3** para ver a todos los compañeros que compartieron ese mensaje.
- Una copia pequeña del logotipo de una organización y de la foto de trabajo de una persona, obtenida mediante una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten imágenes de contactos de Google, WhatsApp, Telegram o Facebook, ni imágenes que hayas cambiado o eliminado.
- En un tablero del equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. Las conversaciones sensibles, como las de negocios, y las que son solo con compañeros quedan fuera.
- El recuento y las fechas del [resumen del equipo](fleet.md#brief-requests) de un compañero.
- Las respuestas cuando un compañero pregunta quién conoce a alguien o quiere contexto sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Qué se excluye del uso compartido automático

- Conversaciones sensibles: compraventa de empresas, inversiones, negociaciones, RR. HH. y contratación, asuntos legales, salud, dinero y seguridad. Ni siquiera se indica que existen.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Conversaciones solo con compañeros, correos personales y cualquier contenido de una cuenta personal. El contenido personal nunca se comparte, ni siquiera si tocas Equipo.
- Todo lo que hayas marcado como **Mantener en privado**, y los tableros y proyectos configurados como «Solo tú».
- Las personas que sean personales para ti, como tu familia o tus amigos, y sus correos. Si están en un proyecto, este se comparte con su tablero, pero sin incluirlos.

Cada conversación se clasifica según su contenido, y puede clasificarse mal. Revisa qué se compartiría y usa «Mantener en privado» para corregirlo. Si compartes una conversación con el equipo o con personas concretas, se ignora la etiqueta de contenido sensible. Comprueba quién podrá verla.

## Compartir un tablero con personas concretas

En el menú **⋯** de un tablero, toca **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán sus proyectos con la cronología completa: correos, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y cambios. También se compartirán los proyectos sensibles, como los de negocios.

Las conversaciones personales y las que son solo con compañeros quedan fuera, al igual que las de tu familia y tus amigos, los correos automatizados y las conexiones que no hayas seleccionado.

- También se comparte cualquier proyecto que se añada al tablero más adelante. Si se quita del tablero, se retira.
- Si quitas a alguien o no seleccionas a nadie, el contenido se retira de su Machine.
- Para compartir una conversación con personas concretas, toca su etiqueta y luego **Compartir con…**. Puede incluir correos de trabajo sensibles o automatizados, pero nunca conversaciones personales o solo con compañeros.

## ¿No lo tienes claro? Espera

Si tu Machine no está segura, no comparte el contenido. Esas conversaciones esperan en **¿Compartir esto?**, agrupadas por tipo (por ejemplo, «Intercambios con socios y sobre anuncios»), cada una con una sugerencia:

- **Compartir con el equipo**: todos los miembros del Fleet.
- **Compartir con…**: solo los compañeros que elijas, como un miembro del tablero para conversaciones con inversores.
- **Mantener en privado**: solo tú podrás verlo.

Una sola acción decide por todo un grupo. Abre un grupo para desmarcar las conversaciones que quieras decidir una por una.

Las conversaciones sobre comprar, vender o invertir en una empresa, y los asuntos del consejo, son sensibles, así que no aparecen aquí. El trabajo habitual con una empresa asociada sí cuenta como trabajo con clientes.

## Antes de compartir por primera vez

La primera vez que compartas, el contenido se enviará automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para ver, por organización, las conversaciones con clientes que se compartirían. Toca **Mantener en privado** en las que quieras excluir o **Compartir ahora** para compartirlas enseguida. Los administradores pueden ver quién aún no ha compartido nada.

## Qué se comparte

**Fleet** › **Qué se comparte** muestra todo: el recuento por tipo, cada conversación compartida y el motivo, las que están en **¿Compartir esto?** y lo que mantienes en privado. Toca un asunto para leerlo. También puedes acceder desde **Ajustes** y desde la etiqueta de cada conversación.

Las conversaciones nuevas con clientes esperan una hora antes de compartirse, por si cambias de opinión. Se comparten en la media hora siguiente. El contenido que dejas de compartir y el que marcas como **Mantener en privado** llega a tu equipo en un plazo de 5 minutos.

## Dejar de compartir

Toca la etiqueta **Equipo** de una conversación y luego **Dejar de compartir**. La Machine de cada compañero elimina la conversación, sus archivos adjuntos y las líneas de su cronología, o lo hace cuando vuelve a conectarse. Es posible que alguien ya la haya leído.

Si marcas una persona, organización o proyecto como **Mantener en privado**, dejas de compartir todo su contenido.

Si mantienes en privado dos conversaciones con la misma empresa, tu Machine te preguntará una vez si quieres mantener siempre en privado todo lo de esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Incorporaciones y dispositivos nuevos

Un administrador autoriza a cada persona una sola vez. La solicitud aparece en **Tareas** para todos los administradores, y cuenta la primera respuesta. Después, para compartir ya no hace falta ninguna otra aprobación.

Hasta entonces, Graph y Fleet de la persona nueva indican qué administradores tienen pendiente responder. **Míos** y **Equipo** aparecen unos segundos después de la aprobación, sin tener que volver a cargar la página.

La nueva Machine de alguien que ya forma parte del Fleet recibe el Graph del equipo después de 24 horas. Mientras tanto, los administradores pueden tocar **No es suyo** para excluirlo.

## Cuando alguien se va

A partir de ese momento, esa persona no recibe nada nuevo. Lo que haya compartido seguirá disponible para el equipo. Un administrador también puede **Sacar** a alguien y **Volver a compartir** más adelante.

## Desactivar para todos

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. No se comparte nada nuevo.

**Desactivar** conserva lo que los compañeros ya tienen. **Desactivar y quitar los datos compartidos** hace que todas las Machines los eliminen. Cuando se vuelve a activar el uso compartido, cada persona revisa el contenido antes de compartirlo de nuevo.

## Dejar de compartir tu propio trabajo

Desactiva tus conexiones en **Tus conexiones**, salvo que el Fleet las exija. Se retira lo que se había compartido desde ellas.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
