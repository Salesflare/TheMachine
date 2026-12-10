---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para tu Hogar. Machines que se ayudan siguiendo tus reglas para compartir.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: b61213d6b571b27d
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, tu familia o tus amigos a través de The Machine Network. Lo que se cuentan está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos por si alguien los guarda para descifrarlos más adelante. Las Machines antiguas aún pueden recibir mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y recibe un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todos están disponibles, permite compartir tareas y planes, y hacer preguntas a la Machine de los demás. Es gratis; las Machines alojadas que forman parte tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona en The Machine, una por una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando formas parte de un Fleet, con un panel para cada Fleet, seguido de Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen **Qué se comparte**.

## Coste, salir de un Fleet y crear otro

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra sus puestos, quién paga tu Machine y, para el propietario, la tarjeta y las facturas del Fleet. **Salir de este Fleet** te permite salir; antes, el propietario tiene que pasar el Fleet a otra persona. **Crear otro Fleet** inicia uno nuevo.

Cada opción abre esa sección de tu cuenta, y si cambia el precio, primero se muestra el importe para que lo confirmes. En una Machine alojada por ti, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las lecciones que solo tratan de cómo trabajas, sin mencionar nada de la empresa, esperan 7 días en **De un trabajo que dejaste**, en Aprendizaje. Puedes mantenerlas o quitarlas. Las que no sean claras se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o usa **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y le pregunta primero cuando así lo indica la regla.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta elaborado a partir de sus propias cuentas de trabajo, y no se comparte nada hasta que lo envíe. El borrador solo tiene en cuenta lo que esa persona escribió o las reuniones a las que asistió. Los correos que solo recibió, como un boletín o un correo en copia, aparecen como encontrados, pero no generan borradores.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es este invitado?») y **quién se ocupa de los correos compartidos**. Solo usa lo que el [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para detener una respuesta, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, excepto después de restaurar una copia sin un registro en el que la Machine pueda confiar: en ese caso, permanece como **Pregúntame primero** hasta que elijas **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido de Graph del equipo, la Machine te preguntará primero quién conoce a alguien y el contexto de reuniones.

Los Fleets de trabajo con revisión, Amigos y los Fleets familiares siempre te preguntan primero. Las presentaciones, los traspasos y las preguntas gratuitas tienen sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que el Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todos los miembros del Fleet, y cada uno queda registrado en **Actividad**. No se pregunta a nadie antes.

- Solo se incluyen conversaciones en las que alguien de tu equipo haya escrito. Nunca conversaciones privadas, personales o sensibles.
- Solo se incluye lo que se repite con varios clientes: un proceso, una herramienta, un estilo de redacción o quién se ocupa de cada cosa. Nunca algo sobre un cliente concreto, comentarios sobre tu propio producto, ni nombres, direcciones, números o citas.
- Se descartan los aprendizajes que no estén claros.

Tu Machine usa los aprendizajes pertinentes cuando prepara una tarea de trabajo para esta empresa. Tus datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Una tarea que haya usado un aprendizaje lo indica, por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos salen de la bandeja de entrada de soporte». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier miembro del Fleet puede **Quitar** un aprendizaje: desaparece para todos y no vuelve a generarse. Para evitarlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con revisión no reciben aprendizajes.

## Resumen del equipo

Elige **Diario** o **Semanal** para el **Resumen del equipo** en la pestaña Fleet, en **Compartir**. A continuación, tu Machine pide a las Machines de tus compañeros cifras y fechas. Lo que requiere tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad durante dos semanas o más, dos personas de tu equipo escribiendo a los mismos contactos o una reunión compartida.

- Una tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, como un proyecto abierto. Si no hay nada concreto que añadir, queda como una línea en el resumen, no como una tarea.
- La empresa y los compañeros enlazan a sus páginas. **Detalles** muestra lo que escribieron (pulsa para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes, solo lo que comparte el [Graph del equipo](team-graph.md).
- Si lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema, ya redactada. Sus respuestas aparecen en la tarea.
- **No hace falta** cierra la tarea y el resumen aprende de ello. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se hace cargo, la tarea se cierra automáticamente. Si ya tienes una tarea para esa empresa, la nueva se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo le pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente usando solo lo que el [Graph del equipo](team-graph.md) ya comparte, y no responde mientras esté desactivado el uso compartido de Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni notificación.

Para detenerlo, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, en **Compartir**. Entonces, el resumen de tus compañeros indicará que no has respondido.

En un Fleet con revisión, las solicitudes esperan tu respuesta en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores del Fleet configuran y gestionan Stripe e Intercom en **Conexiones compartidas**, en la pestaña Fleet. Los destinatarios tienen acceso de solo lectura y pueden ver quién se lo ha concedido. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para configurarlas y quitarlas.

Comprueba los correos de las cuentas al elegir a los destinatarios. Las insignias **Administrador** y **Propietario** coinciden con la lista de Personas.

## Qué responde tu Machine

Configúralo para cada Fleet, en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). En **Ajustes** tienes un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, un propietario o administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse**, y un propietario o administrador tendrá que **Aprobar** cada solicitud. Las cuentas personales de Gmail y Outlook.com no cuentan.

Si quitas a alguien del Fleet, se cerrará su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras: sus miembros, sus funciones y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar sus funciones, quitarlas y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine alojada por ti, se muestra quién forma parte del Fleet y un enlace a los ajustes de ese Fleet en tu cuenta, donde puedes gestionar a sus miembros y las invitaciones.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: conexiones compartidas, seguridad, inicio de sesión de empresa, qué Machine responde y estas dos opciones:

- **Eliminados recientemente**: cada persona que se haya eliminado o que se haya ido. «Eliminado, confirmado» significa que su Machine ha eliminado los datos de trabajo y que se ha cerrado su sesión en todas partes. Hasta entonces, indica **Pendiente** y el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, funciones, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También cada vez que nuestro equipo de soporte lee el informe de la Machine de un miembro o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

**Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activado, la Machine de cada nuevo miembro espera tu visto bueno, incluso en un Fleet gratuito. Si está desactivado, se inicia de inmediato en un Fleet gratuito y se te avisa. Si la Machine tiene un coste, siempre espera a que confirmes el importe.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminado, confirmado» cuando todas las Machines hayan perdido el acceso.
