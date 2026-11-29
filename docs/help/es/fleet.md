---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para tu hogar. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 7e96b4c09dbccb4b
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, tu familia o tus amigos a través de The Machine Network. Lo que se cuentan está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y recibe un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todo el mundo tiene tiempo, podéis compartir tareas y planes, y preguntar a las Machines de los demás. Es gratis; las Machines alojadas que forman parte tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, de una en una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando ya formas parte de un Fleet. Tiene un panel para cada Fleet, seguido de Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y en un Fleet de trabajo que comparte su Graph aparece **Qué se comparte**.

## Lo que cuesta, salir de un Fleet y crear otro

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra sus plazas, quién paga tu Machine y, para el propietario, la tarjeta y las facturas del Fleet. **Salir de este Fleet** te permite salir; antes, el propietario tiene que pasarle el Fleet a otra persona. **Crear otro Fleet** crea uno nuevo.

Cada opción abre esa sección de tu cuenta, y si cambia el precio, primero muestra el importe que tienes que confirmar. En una Machine alojada por ti, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las lecciones que solo tratan sobre tu forma de trabajar, sin mencionar nada de la empresa, esperan 7 días en **De un trabajo que dejaste**, en Aprendizaje: puedes conservarlas o eliminarlas. Las que no estén claras se eliminan con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o usa **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y, si esas reglas lo indican, primero le pregunta.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envía. El borrador solo tiene en cuenta lo que escribió o las reuniones a las que asistió. Los correos que solo recibió, como un boletín o un correo en copia, aparecen como encontrados, pero no generan borradores.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es este invitado?») y **quién se ocupa de los correos compartidos**. Solo usa lo que el [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para detener una respuesta, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**. Mientras esté desactivado el uso compartido de Graph del equipo, primero te pregunta quién conoce a alguien y el contexto de reuniones.

En los Fleets de trabajo con revisión, los Fleets de Amigos y los Fleets familiares, siempre te pregunta primero. Las presentaciones, los traspasos y las preguntas gratuitas siguen teniendo sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, a disposición de todos los miembros del Fleet, y cada uno queda registrado en **Actividad**. No pregunta a nadie antes.

- Solo incluye conversaciones en las que alguien de tu equipo haya escrito. Nunca conversaciones privadas, personales o sensibles.
- Solo incluye lo que se repite con varios clientes: un proceso, una herramienta, un estilo de escritura o quién se ocupa de cada cosa. Nunca información sobre un cliente concreto, comentarios sobre tu propio producto ni nombres, direcciones, números o citas.
- Descarta lo que no tiene claro.

Tu Machine utiliza los aprendizajes pertinentes al preparar una tarea de trabajo para esta empresa. Primero aplica tus propios datos, reglas y habilidades, y nunca los usa en tareas personales. Si una tarea utiliza un aprendizaje, lo indica, por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se tramitan desde la bandeja de entrada de soporte». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje: desaparece para todos y no se vuelve a crear. Para detenerlos, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con revisión no reciben ninguno.

## Resumen del equipo

Elige **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, en **Compartir**. A partir de entonces, tu Machine pide a las Machines de tus compañeros cifras y fechas. Lo que requiera tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad durante dos semanas o más, dos personas del equipo escribiendo a los mismos contactos o una reunión compartida.

- Una tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, por ejemplo, un proyecto en curso. Si no hay nada concreto que decir, aparece como una línea en el resumen, no como una tarea.
- La empresa y los compañeros incluyen enlaces a sus páginas. **Detalles** muestra lo que escribieron (pulsa para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes. Solo muestra lo que comparte el [Graph del equipo](team-graph.md).
- Si lo que escribieron solo aparece en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema, ya preparada. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen lo tiene en cuenta. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se hace cargo, la tarea se cierra automáticamente. Si ya tienes una tarea para esa empresa, la nueva se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo le pide cifras y fechas a tu Machine. En un Fleet de trabajo, tu Machine responde automáticamente con lo que ya comparte el [Graph del equipo](team-graph.md), y no responde si está desactivado el uso compartido de Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni como notificación.

Para detenerlas, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, en **Compartir**. A partir de entonces, en su resumen aparecerá que no has respondido.

En un Fleet con revisión, las solicitudes esperan tu respuesta en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que eliges una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

El propietario o un administrador puede conectar Stripe o Intercom una vez y compartirlo con el equipo desde **Conexiones compartidas** en la pestaña Fleet. Los compañeros pueden consultarlo, pero no modificarlo, y pueden ver quién lo ha compartido. Solo los administradores pueden modificarlo o dejar de compartirlo. Consulta [Stripe](stripe.md) e [Intercom](intercom.md).

## Qué responde tu Machine

Configúralo para cada Fleet, en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, el propietario o un administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en la página Cuenta.

Los compañeros que inicien sesión con ese dominio de empresa verán **Solicitar unirse**, y un propietario o administrador tendrá que **Aprobar** cada solicitud. Las cuentas personales de Gmail y Outlook.com nunca sirven.

Al quitar a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras, sus miembros, sus roles y las invitaciones. En una Machine alojada, puedes invitar, cambiar roles, quitar personas y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine alojada por ti, muestra quién forma parte del Fleet y un enlace a los ajustes de ese Fleet en tu cuenta, donde puedes gestionar sus miembros e invitaciones.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: conexiones compartidas, seguridad, inicio de sesión de empresa, qué Machine responde y estas dos opciones:

- **Eliminaciones recientes**: muestra a cada persona que se ha eliminado o que se ha ido. «Eliminada y confirmada» significa que su Machine ha eliminado los datos de trabajo y se ha cerrado su sesión en todas partes. Hasta entonces, indica **Pendiente** y el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, roles, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También registra cada vez que nuestro equipo de asistencia lee el informe de la Machine de un miembro o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

**Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activado, la Machine de un miembro nuevo espera tu visto bueno, incluso en un Fleet gratuito. Si está desactivado, en un Fleet gratuito se inicia de inmediato y te avisamos. Si una Machine tiene un coste, siempre espera a que confirmes el importe.

Después de **Dejar de compartir**, una conexión compartida indica «Eliminada y confirmada» cuando todas las Machines han perdido el acceso.
