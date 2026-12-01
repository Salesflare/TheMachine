---
title: Graph del equipo
area: fleet
summary: Experimental. Comparte el trabajo con clientes con tu Fleet de trabajo, como si fuera un CRM. Descubre qué se comparte, qué nunca se comparte y cómo mantener algo en privado.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: d47f3e35290a3617
---
En un Fleet de trabajo, tu Machine puede compartir el trabajo con clientes con las Machines de tus compañeros, como si fuera un CRM compartido. Es **Experimental** y está desactivado de forma predeterminada.

## Activarlo

Un administrador activa **Compartir el Graph en este Fleet** en **Qué se comparte** y confirma que la empresa puede compartir este correo y que ha informado a sus empleados. Todo el mundo puede ver si está activado.

Exigir el correo o el calendario de trabajo de todos también lo activa. Después, cada persona elige qué más compartir en **Tus conexiones**. La primera vez que un nuevo compañero comparte algo, se espera una hora para que pueda mantenerlo en privado primero.

## Tus conexiones

En **Qué se comparte**, **Tus conexiones** muestra cada conexión con un interruptor. Las conexiones de trabajo con el dominio de tu Fleet están activadas de forma predeterminada. Las de dominios de otras empresas están desactivadas y muestran «Otra empresa, no compartida». Las personales nunca se comparten. Si desactivas una conexión, se retira lo que se había compartido.

El calendario de otra persona que lees con tu propia cuenta aparece con su propio nombre, como personal.

Dentro de una conexión activada, cada hilo se clasifica igualmente. El Slack de tu empresa cuenta solo como comunicación entre compañeros. Solo un chat de Slack Connect con otra empresa puede ser trabajo con clientes. Los hilos personales, solo para compañeros, confidenciales y automatizados no se comparten, a menos que compartas uno tú.

## Obligatorio en el Fleet

Un administrador puede exigir el **Correo de trabajo** y el **Calendario de trabajo** de todos en el dominio del Fleet, en **Obligatorio en el Fleet**, después de confirmar que la empresa ha informado a sus empleados. El correo de trabajo pertenece a la empresa, como en cualquier CRM. Las conexiones obligatorias muestran «Obligatorio en» seguido del nombre de tu Fleet, y no se pueden desactivar. Los hilos que mantengas en privado seguirán siendo privados.

## Qué se comparte con el equipo

- Hilos con clientes: correos de trabajo con personas ajenas a tu empresa, incluidos los archivos adjuntos.
- Reuniones con clientes: una breve línea en la Cronología, no la reunión en sí.
- Personas, organizaciones y proyectos de trabajo, con una cronología breve. En la **Cronología** de una página, **Equipo** muestra cada evento una sola vez, en tu idioma cuando la Machine de un compañero lo haya escrito así, e indica quién lo ha compartido: «a través de Sam, Kim y Lee».
- Una copia pequeña del logotipo de una organización y de la foto de trabajo de una persona, obtenida de una búsqueda, Slack, LinkedIn, X, Salesflare o Microsoft. Nunca se comparten imágenes de contactos de Google, WhatsApp, Telegram o Facebook, ni imágenes que hayas cambiado o eliminado.
- En un tablero del equipo, las reuniones de un proyecto, las notas de Zoom, las conversaciones de Intercom y los chats. No se comparten los hilos confidenciales, como los de negociaciones, ni los chats solo para compañeros.
- Recuentos y fechas del [resumen del equipo](fleet.md#brief-requests) de un compañero.
- Respuestas cuando un compañero pregunta quién conoce a alguien o quiere información sobre una reunión. Consulta [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizajes del equipo](fleet.md#team-learnings): cómo trabaja el equipo, sin nombres ni datos de clientes.

## Qué no se comparte automáticamente

- Hilos confidenciales: sobre comprar o vender una empresa, inversiones, negociaciones, Recursos Humanos y contratación, asuntos legales, salud, dinero y seguridad. Ni siquiera se comparte que existen.
- Correos automatizados: recibos, facturas, alertas, boletines y facturas de proveedores.
- Hilos solo para compañeros, correos personales y cualquier contenido de una cuenta personal. El contenido personal nunca se comparte, ni siquiera si pulsas Equipo.
- Cualquier contenido que hayas marcado como **Mantener en privado**, y los tableros y proyectos configurados como «Solo tú».
- Personas que son personales para ti, como tu familia o tus amigos, y sus correos. Los proyectos en los que participen se comparten con su tablero, pero sin incluirlos a ellos.

Cada hilo se clasifica según su contenido, y puede que la clasificación no sea correcta. Comprueba qué se compartiría y usa «Mantener en privado» para corregirlo. Si compartes tú un hilo con el equipo o con personas concretas, se ignora la etiqueta de confidencialidad. Comprueba quién podrá verlo.

## Compartir un tablero con personas concretas

En el menú **⋯** de un tablero, pulsa **Compartir tablero…** y elige a tus compañeros. Solo ellos recibirán los proyectos del tablero, con sus cronologías completas: correos, reuniones y notas de Zoom, conversaciones de Intercom, chats, tareas y movimientos. También se compartirán los hilos confidenciales, como los de negociaciones.

Los hilos personales y solo para compañeros no se comparten. Tampoco se comparten tu familia y tus amigos, los correos automatizados ni las conexiones que no hayas seleccionado.

- Los proyectos que se añadan después al tablero también se compartirán. Si se quita un proyecto del tablero, se retirará lo que se había compartido.
- Si quitas a alguien o no eliges a nadie, el contenido se retirará de su Machine.
- Para compartir un solo hilo con personas concretas, pulsa su etiqueta y luego **Compartir con…**. Puede incluir correos de trabajo confidenciales o automatizados, pero nunca hilos personales ni solo para compañeros.

## Si no está claro, espera

Si tu Machine no está segura, no comparte el contenido. Los hilos se quedan en **¿Compartir esto?**, agrupados por tipo (por ejemplo, «Intercambios con socios y ofertas»), y cada grupo incluye una sugerencia:

- **Compartir con el equipo**: todo el mundo en el Fleet.
- **Compartir con…**: solo los compañeros que elijas, como un miembro del tablero para las conversaciones con inversores.
- **Mantener en privado**: el contenido se queda contigo.

Con un solo toque decides qué hacer con todo un grupo. Abre un grupo para desmarcar los hilos que quieras decidir uno por uno.

Las conversaciones sobre comprar, vender o invertir en una empresa, y los asuntos de juntas directivas, son confidenciales y no aparecen aquí. El trabajo diario con una empresa asociada cuenta como trabajo con clientes.

## Antes de compartir por primera vez

La primera vez que compartas algo, se compartirá automáticamente una hora después de que tu Machine te avise. Durante esa hora, abre **Fleet** y luego **Qué se comparte** para ver, por organización, los hilos con clientes que se compartirían. Pulsa **Mantener en privado** en los que quieras excluir, o **Compartir ahora** para compartirlos de inmediato. Los administradores pueden ver quién aún no ha compartido nada.

## Qué se comparte

**Fleet** › **Qué se comparte** muestra todo: el número de elementos de cada tipo, cada hilo compartido y el motivo, los que están en **¿Compartir esto?** y lo que mantienes en privado. Pulsa un asunto para leerlo. También puedes acceder aquí desde **Ajustes** y desde la etiqueta de cada hilo.

Los hilos nuevos con clientes esperan una hora antes de compartirse, para que puedas cambiar de opinión. Después, se comparten en un plazo de media hora. Si dejas de compartir algo o lo marcas como **Mantener en privado**, los cambios llegan a tu equipo en un máximo de 5 minutos.

## Dejar de compartir

Pulsa la etiqueta **Equipo** de un hilo y luego **Dejar de compartir**. La Machine de cada compañero eliminará el hilo, sus archivos adjuntos y las líneas correspondientes de su cronología, o lo hará cuando vuelva a conectarse. Puede que alguien ya lo haya leído.

Si marcas a una persona, organización o proyecto como **Mantener en privado**, dejarás de compartir todo su contenido.

Si mantienes en privado dos hilos de la misma empresa, tu Machine te preguntará una sola vez si quieres mantener siempre en privado todo lo relacionado con esa empresa.

## Quién puede verlo

Solo las Machines de tus compañeros. El contenido está cifrado de extremo a extremo. The Machine Network lo transmite, pero no puede leerlo.

## Incorporaciones y dispositivos nuevos

Un administrador da acceso a cada persona una sola vez. La solicitud aparece en **Tareas** para todos los administradores y cuenta la primera respuesta. Después, para compartir no hace falta ningún otro visto bueno.

Mientras tanto, el Graph y el Fleet de la persona nueva indican qué administradores tienen que darle acceso. **Míos** y **Equipo** aparecen unos segundos después de recibir el visto bueno, sin tener que volver a cargar la página.

La nueva Machine de alguien que ya forma parte del Fleet recibirá el Graph del equipo al cabo de 24 horas. Mientras tanto, los administradores pueden pulsar **No es suyo** para excluirla.

## Cuando alguien se va

Desde ese momento, no recibe nada nuevo. Lo que haya compartido se queda con el equipo. Un administrador también puede **Sacar** a alguien y **Volver a compartir** más adelante.

## Desactivar para todos

Un administrador desactiva **Compartir el Graph en este Fleet** en **Qué se comparte**. No se comparte nada nuevo.

**Desactivar** mantiene lo que ya tienen los compañeros. **Desactivar y quitar los datos compartidos** hace que todas las Machines lo eliminen. Cuando se vuelva a activar la opción, cada persona revisará el contenido antes de compartirlo de nuevo.

## Dejar de compartir tu propio trabajo

Desactiva tus conexiones en **Tus conexiones**, salvo que el Fleet las exija. Se retirará lo que se había compartido.

Consulta también [Fleets](fleet.md) y [Seguridad y privacidad](security-and-privacy.md).
