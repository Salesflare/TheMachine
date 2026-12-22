---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para tu hogar. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 9c916795c9e6286d
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, familia o amigos a través de The Machine Network. Lo que se comunican está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos por si alguien los guarda para descifrarlos más adelante. Las Machines antiguas pueden seguir recibiendo mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y consulta un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todos tienen tiempo, podéis compartir tareas y planes, y hacer preguntas a la Machine de los demás. Gratis; las Machines alojadas que forman parte tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquiera que use The Machine, de uno en uno. Gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando formas parte de un Fleet. Tiene un panel para cada Fleet, y luego las secciones Amigos, Network, Compartir y Actividad. Los propietarios y administradores también ven **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen la sección **Qué se comparte**.

## Coste, cómo salir y cómo crear otro Fleet

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra cuánto cuesta la Machine de cada miembro y el total, quién paga tu Machine y, para el propietario, los datos de facturación del Fleet. **Salir de este Fleet** te permite salir. Si eres el propietario, primero tienes que pasar el Fleet a otra persona. **Crear otro Fleet** crea uno nuevo.

En una Machine alojada, estas opciones se abren directamente en la app. Cualquier acción que cambie lo que alguien paga, como empezar a pagar, pagar tu Machine por tu cuenta, cambiar la tarjeta, consultar facturas, cancelar o salir de un Fleet que paga tu Machine, abre la sección correspondiente de tu cuenta, donde puedes confirmar primero el importe. En una Machine alojada por tu cuenta, se abre tu cuenta en una pestaña nueva y tienes que iniciar sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las cuentas de tus otras empresas se quedan, igual que cualquier cuenta sobre la que no esté segura. El correo que recibas te indicará cuáles son. Los aprendizajes que solo traten sobre cómo trabajas, sin mencionar el nombre de la empresa, esperan 7 días en **De un trabajo que dejaste**, en Aprendizaje. Puedes mantenerlos o quitarlos. Los que no sean seguros se eliminan junto con el resto.

## Preguntar a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o selecciona **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y le pregunta primero cuando así lo indiquen esas reglas.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envíe. El borrador solo tiene en cuenta lo que haya escrito o tratado en reuniones. Los correos que solo haya recibido, como un boletín o un mensaje en copia, aparecen como encontrados, pero no generan un borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo Estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es este invitado?») y **quién se ocupa de los correos compartidos**. Solo usa lo que [Graph del equipo](team-graph.md) ya comparte con tu equipo. Nunca usa conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para desactivar una opción, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, salvo después de restaurar sin un registro en el que tu Machine pueda confiar. En ese caso, se queda en **Pregúntame primero** hasta que selecciones **Mantener** o **Devolver** en **Copia de seguridad**. Si compartir en Graph del equipo está desactivado, tu Machine te pregunta primero quién conoce a alguien y el contexto de las reuniones.

Los Fleets de trabajo con Seguridad Prudente, Amigos y los Fleets familiares siempre te preguntan primero. Las presentaciones, los traspasos y las preguntas gratuitas siguen sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de asistencia con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todos los miembros del Fleet. Cada uno queda registrado en **Actividad**. No se pregunta a nadie antes.

- Solo incluye conversaciones en las que haya escrito alguien de tu equipo. Nunca conversaciones privadas, personales o sensibles.
- Solo incluye cosas que se repitan con varios clientes: un proceso, una herramienta, un estilo de escritura o quién se ocupa de cada cosa. Nunca incluye información sobre un cliente concreto, comentarios sobre tu propio producto, nombres, direcciones, números ni citas.
- Se descartan los aprendizajes sobre los que no haya seguridad.

Tu Machine usa los aprendizajes pertinentes cuando prepara una tarea de trabajo para esta empresa. Tus propios datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Si una tarea usa un aprendizaje, lo indica, por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se gestionan desde la bandeja de entrada de asistencia». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje. Se elimina para todos y no vuelve a crearse. Para desactivar esta opción, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con Seguridad Prudente no reciben aprendizajes.

## Resumen del equipo

Selecciona **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, en **Compartir**. Tu Machine pedirá entonces a las Machines de tus compañeros cifras y fechas. Lo que requiera tu atención aparecerá en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad durante dos semanas o más, dos personas de tu equipo escribiendo a los mismos contactos o una reunión compartida.

- Una tarea indica quién debe ocuparse, desde cuándo, qué pidió y qué está en juego, como un proyecto abierto. Si no hay nada concreto que decir, aparece en el resumen como una línea, no como una tarea.
- La empresa y los compañeros tienen enlaces a sus páginas. **Detalles** muestra lo que escribieron (pulsa para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes, solo lo que comparte [Graph del equipo](team-graph.md).
- Si lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema, ya preparada. Sus respuestas aparecen en la tarea.
- **No hace falta** cierra la tarea y el resumen lo tiene en cuenta. Solo volverá a aparecer si hay novedades.
- Cuando alguien responde o se hace cargo, la tarea se cierra automáticamente. Si ya tienes una tarea sobre esa empresa, la nueva se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo le pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente, solo con lo que [Graph del equipo](team-graph.md) ya comparte. No responde si compartir en Graph del equipo está desactivado. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni notificación.

Para desactivar esta opción, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, en **Compartir**. En ese caso, el resumen de tus compañeros indicará que no has respondido.

En un Fleet con Seguridad Prudente, las solicitudes esperan en la pestaña Fleet, en **Solicitudes de resumen del equipo**. Puedes elegir **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que eliges una opción, y las solicitudes sin responder caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores del Fleet configuran y gestionan Stripe e Intercom desde **Conexiones compartidas** en la pestaña Fleet. Los destinatarios tienen acceso de solo lectura y pueden ver quién se lo concedió. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para saber cómo configurarlas y quitarlas.

Comprueba las direcciones de correo de las cuentas al elegir destinatarios. Las insignias **Administrador** y **Propietario** coinciden con la lista de Personas.

## Qué responde tu Machine

Configúralo para cada Fleet en la sección Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, el propietario o un administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en **Gestionar**, en la pestaña Fleet, o en la página Cuenta.

Los compañeros que inicien sesión con el dominio de la empresa verán **Solicitar unirse** en la parte superior de la pestaña Fleet. El propietario o un administrador tendrá que **Aprobar** cada solicitud. **Ahora no** lo oculta durante un tiempo. Las cuentas personales de Gmail y Outlook.com nunca sirven.

Si eliminas a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o emparejar una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras: sus miembros, sus roles y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar roles, eliminar miembros y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine alojada por tu cuenta, se muestra quién forma parte del Fleet y un enlace a los ajustes de ese Fleet en tu cuenta, donde puedes gestionar a sus miembros e invitaciones.

En una Machine alojada, Gestionar también incluye los ajustes de cada Fleet, con un interruptor para cada opción:

- **Seguridad Prudente**: consulta [Niveles de seguridad](security-levels.md). Si la activas, se te preguntará primero.
- **Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activada, la Machine de un nuevo miembro espera a que le des el visto bueno, incluso en un Fleet gratuito. Si está desactivada, en un Fleet gratuito la Machine se inicia enseguida y se te avisa. Si la Machine tiene un coste, siempre espera a que confirmes el importe.
- **Inicio de sesión de empresa**: consulta la sección anterior.

Debajo aparecen estas opciones:

- **Eliminados recientemente**: muestra a cada persona eliminada o que se haya ido. «Confirmado» significa que su Machine ha eliminado los datos de trabajo y que se ha cerrado su sesión en todas partes. Hasta entonces, aparece **Pendiente** y el motivo.
- **Actividad**: muestra quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, cambios de rol, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También muestra cada vez que nuestro equipo de asistencia ha leído el informe de una Machine o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

Si tienes una Machine alojada y otra alojada por tu cuenta, **Tu Machine en él**, en el panel de cada Fleet, te permite elegir cuál responde por ti en ese Fleet. Si añadir una Machine alojada por tu cuenta genera un coste de Network, se abre tu cuenta para que lo confirmes primero.

**Siguiente propietario**, en Gestionar, permite preguntarle una vez al propietario quién se hará cargo del Fleet si elimina su cuenta.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: las conexiones compartidas y, en una Machine alojada por tu cuenta, también los ajustes indicados arriba.

Después de seleccionar **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmado» cuando todas las Machines han perdido el acceso.
