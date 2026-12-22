---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como en un CRM. Descubre qué se comparte, qué no se comparte nunca y cómo mantener algo en privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: ace098b382312a56
---
En un Fleet de trabajo, tu Machine puede compartir trabajo con clientes con las Machines de tus compañeros, como en un CRM compartido. Es **Experimental** y está desactivado de forma predeterminada.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que ha informado a sus empleados. Todo el mundo puede ver si está activado.

También se activa si se exige el correo de trabajo o el calendario de trabajo de todo el mundo. Después, cada persona elige qué más compartir en **Tus conexiones**. Lo que comparta por primera vez un compañero nuevo espera una hora, para que pueda mantenerlo en privado antes.

## Tus conexiones

En **Qué se comparte**, **Tus conexiones** muestra cada conexión con un interruptor. Las conexiones de trabajo con el dominio de tu Fleet están activadas de forma predeterminada. Las de dominios de otras empresas están desactivadas y muestran «Otra empresa, no compartida». También ocurre con las de tu propia empresa si el Fleet es de un cliente. Las personales nunca se comparten. Si desactivas una conexión, se deja de compartir lo que compartía.

Los calendarios de otras personas que lees con tu propia cuenta aparecen con su propio nombre, como personales.

Aunque una conexión esté activada, cada hilo se clasifica por separado. El Slack de tu propia empresa solo cuenta como comunicación con compañeros. Solo un chat de Slack Connect con otra empresa puede ser trabajo con clientes. Los hilos personales, solo para compañeros, sensibles y automatizados no se comparten, salvo que compartas alguno tú.

## Obligatorio en el Fleet

En **Obligatorio en el Fleet**, un administrador puede exigir el **Correo de trabajo** y el **Calendario de trabajo** de todo el mundo con el dominio del Fleet, después de confirmar que la empresa ha informado a sus empleados. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias muestran «Obligatorio en» tu Fleet y no se pueden desactivar. Los hilos que mantengas en privado seguirán siendo privados.

## Qué se comparte con el equipo

- Hilos con clientes: correos de trabajo con personas ajenas a tu empresa, incluidos los archivos adjuntos. Si tu buzón no puede proporcionar un hilo, se comparte sin él y aparece como «no disponible».
- Reuniones con clientes: una línea breve en la Cronología, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una cronología breve. En **Cronología**, **Míos** muestra tus copias. **Equipo** añade lo que tus compañeros han compartido contigo. Las copias de un mismo mensaje cuentan una sola vez y tu copia conserva sus acciones. Pasa el cursor o toca **a través de … +3** para ver a todos los compañeros que han compartido ese mensaje.
- Una copia pequeña del logotipo de una organización y de la foto de trabajo de una persona: obtenidas mediante una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten fotos de contactos de Google, WhatsApp, Telegram o Facebook, ni imágenes que hayas cambiado o eliminado.
- En un tablero del equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. No se comparten los elementos sensibles, como las negociaciones, ni los chats solo para compañeros.
- El número y las fechas del [resumen del equipo](fleet.md#brief-requests) de un compañero.
- Respuestas cuando un compañero pregunta quién conoce a alguien o quiere contexto sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Antes de escribir a alguien

Si escribes a un cliente con quien un compañero acaba de hablar, aparece una línea discreta encima del cuadro del mensaje, por ejemplo: «Ada les escribió ayer». Aparece al responder desde la [Bandeja de entrada](inbox.md), en el borrador de una tarea y al escribir un [correo nuevo](email-composer.md). Tócala para leer lo que ha compartido. Nunca retrasa el envío del mensaje.

Aparece cuando un compañero fue el último de tu equipo en escribirle o reunirse con esa persona, durante los últimos 7 días y en una conversación en la que no participas. Desaparece cuando tú le escribes o te reúnes con ella.

Una reunión solo cuenta si todo el equipo puede leer la reunión en sí, por ejemplo, si está en un tablero compartido, y tu compañero estaba invitado.

Solo usa lo que ya recibe todo el equipo en las cuentas de trabajo de la empresa del Fleet. Una conversación que hayas movido a Personal no genera ninguna línea. Si dos Fleets usan el mismo dominio de correo, solo aparece en las cuentas que hayas asignado a la empresa de ese Fleet. Los hilos privados, personales, sensibles o compartidos con personas concretas no generan ninguna línea. Tampoco la genera un compañero que se haya ido o haya dejado de compartir, ni un Fleet con el uso compartido desactivado.

## Qué no se comparte automáticamente

- Hilos sensibles: compra o venta de una empresa, inversiones, negociaciones, RR. HH. y selección de personal, asuntos legales, salud, dinero y seguridad. Ni siquiera se comparte que existan.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Hilos solo para compañeros, correos personales y cualquier cosa de una cuenta personal. El contenido personal nunca se comparte, ni siquiera si tocas Equipo.
- Todo lo que hayas marcado como **Mantener en privado**, y los tableros y proyectos configurados como Solo tú.
- Las personas que sean personales para ti, como tu Familia o tus Amigos, y sus correos. Si forman parte de un proyecto, este se comparte con su tablero, pero sin incluirlas.

Cada hilo se clasifica según su contenido, y la clasificación puede ser incorrecta. Comprueba qué se compartiría y usa Mantener en privado para corregirlo. Si compartes un hilo manualmente con el equipo o con personas concretas, se ignora su clasificación como sensible. Comprueba quién podrá verlo.

## Compartir un tablero con personas concretas

En el menú **⋯** de un tablero, toca **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán sus proyectos con la cronología completa: correos, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y cambios. También se comparten los elementos sensibles, como las negociaciones.

Los hilos personales y los que sean solo para compañeros no se comparten. Tampoco se comparten los de tu Familia y tus Amigos, los correos automatizados ni las conexiones que no hayas seleccionado.

- Los proyectos que añadas al tablero más adelante también se compartirán. Si mueves uno fuera del tablero, dejará de compartirse.
- Si quitas a alguien o no seleccionas a nadie, el contenido dejará de compartirse desde su Machine.
- Para compartir un hilo con personas concretas, toca su etiqueta y luego **Compartir con…**. Puedes incluir correos de trabajo sensibles o automatizados, pero nunca hilos personales ni solo para compañeros.

## ¿No lo tienes claro? Espera

Si tu Machine no está segura, no comparte el contenido. Esos hilos esperan en **¿Compartir esto?**, agrupados por tipo, como «Intercambios con socios y anuncios», y cada grupo incluye una sugerencia:

- **Compartir con el equipo**: todo el mundo del Fleet.
- **Compartir con…**: solo los compañeros que elijas, por ejemplo, un miembro del tablero para hablar de negociaciones con inversores.
- **Mantener en privado**: solo tú podrás verlo.

Una sola acción decide qué hacer con todo un grupo. Abre un grupo para desmarcar los hilos que quieras decidir por separado.

Las conversaciones sobre la compra, venta o inversión en una empresa, así como los asuntos del consejo de administración, son sensibles y no esperan aquí. El trabajo cotidiano con una empresa asociada cuenta como trabajo con clientes.

## Antes de compartir por primera vez

La primera vez que compartas algo, se hará automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para ver, por organización, los hilos con clientes que se compartirían. Toca **Mantener en privado** en los que quieras excluir o **Compartir ahora** para compartirlos al momento. Los administradores pueden ver quién todavía no ha compartido nada.

## Qué se comparte

Mientras esté activado el uso compartido, **Fleet** › **Qué se comparte** lo muestra todo: el número de elementos de cada tipo, cada hilo compartido y el motivo por el que se compartió, los que aparecen en **¿Compartir esto?** y lo que mantienes en privado. Toca un asunto para leerlo. También puedes llegar aquí desde **Ajustes** y desde la etiqueta de cada hilo.

Los hilos nuevos con clientes esperan una hora antes de compartirse, para que puedas cambiar de opinión. Después, se comparten en un plazo de media hora. Si dejas de compartir algo o lo marcas como **Mantener en privado**, el cambio llega a tu equipo en un máximo de 5 minutos.

## Dejar de compartir

Toca la etiqueta **Equipo** de un hilo y luego **Dejar de compartir**. La Machine de cada compañero eliminará el hilo, sus archivos adjuntos y las líneas de su cronología, o lo hará cuando vuelva a estar en línea. Puede que alguien ya lo haya leído.

Si marcas a una persona, una organización o un proyecto como **Mantener en privado**, dejarás de compartir todo su contenido.

Si mantienes en privado dos hilos de la misma empresa, tu Machine te preguntará una vez si quieres mantener siempre en privado el contenido de esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Incorporaciones y dispositivos nuevos

Un administrador da permiso a cada persona una sola vez. La solicitud aparece en **Tareas** para cada administrador y cuenta la primera respuesta. A partir de entonces, no hace falta volver a dar el visto bueno para compartir.

Mientras tanto, el Graph y el Fleet de la nueva persona indican qué administradores deben responder. **Míos** y **Equipo** aparecen unos segundos después de dar el visto bueno, sin tener que volver a cargar la página.

La nueva Machine de alguien que ya forma parte del equipo recibe el Graph del equipo después de 24 horas. Mientras tanto, los administradores pueden tocar **No es suyo** para impedir que se comparta.

## Cuando alguien se va

A partir de ese momento, no recibirá nada nuevo. Lo que haya compartido seguirá estando disponible para el equipo. Un administrador también puede **Sacar** a alguien y **Volver a compartir** más adelante.

## Desactivarlo para todo el mundo

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. No se comparte nada nuevo y la página lo indica.

**Desactivar** conserva lo que ya tienen tus compañeros. **Desactivar y quitar los datos compartidos** hace que todas las Machines lo eliminen. Cuando se vuelva a activar el uso compartido, cada persona tendrá que revisar el contenido otra vez.

## Dejar de compartir tu trabajo

Desactiva tus conexiones en **Tus conexiones**, salvo que el Fleet las exija. Se dejará de compartir lo que compartían.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
