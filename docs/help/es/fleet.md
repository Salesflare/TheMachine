---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para tu hogar. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c8c567c70df23b40
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, familia o amigos a través de The Machine Network. Lo que se dicen está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa tareas, pregunta quién conoce a alguien, consigue presentaciones y recibe un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todos tienen tiempo, podéis compartir tareas y planes, y hacer preguntas a la Machine de los demás. Es gratis; las Machines alojadas en él tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, de una en una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando ya formas parte de un Fleet. Tiene un panel para cada Fleet y, después, las secciones Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y en un Fleet de trabajo que comparte su Graph aparece **Qué se comparte**.

## Lo que cuesta, salir de un Fleet y crear uno

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra sus plazas, quién paga tu Machine y, para el propietario, la tarjeta y las facturas del Fleet. **Salir de este Fleet** te permite salir; si eres el propietario, primero tienes que pasar la propiedad a otra persona. **Crear otro Fleet** inicia uno nuevo.

Cada opción abre el paso correspondiente de tu cuenta. Si cambia el precio, primero verás el importe que tienes que confirmar. En una Machine autogestionada, se abre tu cuenta en una pestaña nueva y tendrás que iniciar sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las lecciones que solo tratan sobre cómo trabajas, sin mencionar a la empresa, esperan 7 días en Aprendizaje, bajo **De un trabajo que dejaste**. Puedes conservarlas o quitarlas. Las que no estén claras se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet o selecciona **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y le pregunta primero si así lo indica la regla.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envíe. El borrador solo tiene en cuenta lo que haya escrito o hablado en reuniones. Los correos que solo haya recibido, como un boletín o un mensaje en copia, aparecen como encontrados, pero no generan ningún borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es esta persona invitada?») y **quién se ocupa de los correos compartidos**. Solo usa lo que el [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para desactivar una opción, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, salvo después de una restauración sin un registro de actividad en el que Machine pueda confiar. En ese caso, se queda en **Pregúntame primero** hasta que selecciones **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido del Graph del equipo, las preguntas sobre quién conoce a alguien y el contexto de reuniones te consultan primero.

Los Fleets de trabajo con revisión, Amigos y los Fleets familiares siguen consultándote primero. Las presentaciones, los traspasos y las preguntas gratuitas siguen teniendo sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que el Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Se muestran en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todas las personas del Fleet. Además, cada aprendizaje se registra en **Actividad**. No se consulta a nadie antes.

- Solo se usan conversaciones en las que alguien de tu equipo haya escrito. Nunca conversaciones privadas, personales o sensibles.
- Solo se incluye lo que se repite con varios clientes: un proceso, una herramienta, un estilo de escritura o quién se ocupa de cada cosa. Nunca información sobre un cliente concreto, comentarios sobre tu propio producto, nombres, direcciones, números ni citas.
- Se descartan los aprendizajes que no estén claros.

Tu Machine usa los aprendizajes pertinentes al preparar una tarea de trabajo para esta empresa. Tus datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Si una tarea ha usado un aprendizaje, lo indica. Por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se envían desde la bandeja de entrada de soporte». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje. Se elimina para todos y no se vuelve a crear. Para impedirlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con revisión no reciben aprendizajes.

## Resumen del equipo

Elige **Diario** o **Semanal** en **Resumen del equipo**, en la pestaña Fleet, dentro de **Compartir**. Entonces, tu Machine pide a las Machines de tus compañeros cifras y fechas. Lo que requiera tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad desde hace dos semanas o más, dos personas del equipo que escriben a los mismos contactos o una reunión compartida.

- Una tarea indica quién tiene que responder, desde cuándo, qué ha pedido y qué está en juego, por ejemplo, un proyecto abierto. Si no hay nada concreto que decir, se queda como una línea del resumen y no se convierte en una tarea.
- La empresa y los compañeros incluyen enlaces a sus páginas. **Detalles** muestra lo que han escrito (púlsalo para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes, solo las que comparte el [Graph del equipo](team-graph.md).
- Si lo que han escrito solo aparece en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta ya preparada sobre el tema. Sus respuestas aparecen en la tarea.
- **No hace falta** cierra la tarea y el resumen aprende de ello. Solo volverá a aparecer si hay novedades.
- Cuando alguien responde o se ocupa del asunto, la tarea se cierra automáticamente. Si ya tienes una tarea para esa empresa, se añade a ella.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente solo con lo que ya comparte el [Graph del equipo](team-graph.md), y no responde si está desactivado el uso compartido del Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni notificación.

Para desactivar esta opción, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, dentro de **Compartir**. A partir de entonces, el resumen de tus compañeros indicará que no has respondido.

En un Fleet con revisión, las solicitudes esperan en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Un propietario o administrador puede conectar Stripe o Intercom una vez y compartirlo con el equipo desde **Conexiones compartidas**, en la pestaña Fleet. Los compañeros pueden verlo, pero no modificarlo, y pueden ver quién lo ha compartido. Solo los administradores pueden modificarlo o dejar de compartirlo. Consulta [Stripe](stripe.md) e [Intercom](intercom.md).

## Qué responde tu Machine

Configúralo para cada Fleet en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo a **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, el propietario o un administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse**. Un propietario o administrador tendrá que **Aprobar** cada solicitud. Las cuentas personales de Gmail y Outlook.com no sirven.

Si quitas a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra todos los Fleets que administras: sus integrantes, sus roles y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar roles, quitar integrantes y responder a solicitudes para unirse desde ahí. Si el cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine autogestionada, puedes ver quién forma parte del Fleet y acceder a un enlace a los ajustes de ese Fleet en tu cuenta, donde puedes gestionar sus integrantes y sus invitaciones.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y también en Gestionar, abre los ajustes de ese Fleet en tu cuenta. Desde ahí puedes gestionar las conexiones compartidas, la seguridad, el inicio de sesión de empresa y qué Machine responde, además de estas dos opciones:

- **Eliminados recientemente**: cada persona a la que se ha quitado o que se ha ido. «Eliminado, confirmado» significa que su Machine ha borrado los datos de trabajo y que se ha cerrado su sesión en todas partes. Hasta entonces, aparece como **Pendiente**, junto con el motivo.
- **Actividad**: quién ha hecho qué y cuándo. Incluye invitaciones, incorporaciones, eliminaciones, roles, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También registra cada vez que nuestro equipo de soporte lee el informe de Machine de un miembro o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

**Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: activada, la Machine de cada nuevo miembro espera a que des tu visto bueno, incluso en un Fleet gratuito. Desactivada, en un Fleet gratuito se inicia al momento y te avisamos. Si una Machine tiene un coste, siempre espera a que confirmes el importe.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmada» cuando todas las Machines han perdido acceso a ella.
