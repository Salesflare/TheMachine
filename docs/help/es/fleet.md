---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para tu hogar. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 5fd397e948d97541
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, tu familia o tus amigos a través de The Machine Network. Lo que se cuentan está cifrado de extremo a extremo y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos si alguien los guarda para descifrarlos más adelante. Las Machines antiguas pueden seguir recibiendo mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y recibe un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Si todos están disponibles, pueden compartir tareas y planes, y hacer preguntas a la Machine de los demás. Es gratis; las Machines alojadas que forman parte tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, de una en una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando formas parte de un Fleet. Incluye un panel para cada Fleet y, después, Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen **Qué se comparte**.

## Coste, salir de un Fleet y crear otro

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra sus plazas, quién paga tu Machine y, para el propietario, la tarjeta y las facturas del Fleet. **Salir de este Fleet** te permite salir. Si eres el propietario, primero tienes que pasar el Fleet a otra persona. **Crear otro Fleet** crea uno nuevo.

Cada opción abre esa sección de tu cuenta. Si cambia el precio, primero verás el importe que tienes que confirmar. En una Machine autohospedada, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Al salir de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que ha aprendido de ellos. Las cosas que ha aprendido sobre cómo trabajas, sin mencionar nada de la empresa, esperan 7 días en **De un trabajo que dejaste**, en Aprendizaje. Puedes conservarlas o quitarlas. Las dudosas se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet o selecciona **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y les pregunta primero si así lo indica la regla.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, pero no se comparte nada hasta que lo envíen. El borrador solo tiene en cuenta lo que escribieron o trataron en reuniones. Los correos que solo recibieron, como un boletín o un mensaje en copia, aparecen como encontrados, pero no generan ningún borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo Standard, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es esta persona invitada?») y **quién se ocupa de los correos compartidos**. Solo usa lo que [Graph del equipo](team-graph.md) ya comparte con el equipo, nunca conversaciones privadas, personales o delicadas. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para detener una respuesta, selecciona **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, excepto después de restaurar una copia sin un registro en el que la Machine pueda confiar. En ese caso, seguirá como **Pregúntame primero** hasta que selecciones **Mantener** o **Devolver** en **Copia de seguridad**. Mientras compartir Graph del equipo esté desactivado, tu Machine te preguntará primero quién conoce a alguien y por el contexto de reuniones.

Los Fleets de trabajo con más cautela, Amigos y los Fleets familiares siguen preguntándote primero. Las presentaciones, los traspasos y las preguntas gratuitas mantienen sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, y las ve todo el mundo en el Fleet. Cada aprendizaje también queda registrado en **Actividad**. No pregunta antes.

- Solo incluye conversaciones en las que alguien de tu equipo haya escrito. Nunca conversaciones privadas, personales o delicadas.
- Solo incluye cosas que se repiten con varios clientes: un proceso, una herramienta, un estilo de redacción o quién se ocupa de cada cosa. Nunca algo sobre un solo cliente, comentarios sobre tu propio producto, ni nombres, direcciones, números o citas.
- Descarta los aprendizajes sobre los que tiene dudas.

Tu Machine usa los aprendizajes pertinentes al preparar una tarea de trabajo para esta empresa. Tus datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Si una tarea usa un aprendizaje, lo indica. Por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se envían desde la bandeja de entrada de soporte». Selecciona **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje. Se elimina para todos y no se vuelve a crear. Para impedirlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con más cautela no reciben ninguno.

## Resumen del equipo

Selecciona **Diario** o **Semanal** en **Resumen del equipo**, en la pestaña Fleet, dentro de **Compartir**. Tu Machine pedirá a las Machines de tus compañeros cifras y fechas. Lo que requiera tu atención aparecerá en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad durante dos semanas o más, dos personas del equipo escribiendo a los mismos contactos o una reunión compartida.

- Una tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, como un proyecto en curso. Si no hay nada concreto que decir, se queda como una línea del resumen, no como una tarea.
- La empresa y los compañeros enlazan a sus páginas. **Detalles** muestra lo que escribieron (tócalo para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes. Solo muestra lo que comparte [Graph del equipo](team-graph.md).
- Si lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta ya preparada. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen lo tiene en cuenta. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se encarga del asunto, la tarea se cierra automáticamente. Si ya tienes una tarea para esa empresa, se añade a ella.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente usando solo lo que ya comparte [Graph del equipo](team-graph.md). No responde si compartir Graph del equipo está desactivado. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni notificación.

Para dejar de responder, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, dentro de **Compartir**. En el resumen de tus compañeros aparecerás como alguien que no ha respondido.

En un Fleet con más cautela, las solicitudes esperan a que respondas en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Un propietario o administrador puede conectar Stripe o Intercom una vez y compartir la conexión con el equipo desde **Conexiones compartidas**, en la pestaña Fleet. Los compañeros pueden consultar la conexión, pero no cambiarla, y pueden ver quién la ha compartido. Solo los administradores pueden cambiarla o dejar de compartirla. Consulta [Stripe](stripe.md) y [Intercom](intercom.md).

## Qué responde tu Machine

Configúralo para cada Fleet en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). En **Ajustes** tienes un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, un propietario o administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse**. Un propietario o administrador tendrá que **Aprobar** cada solicitud. Las cuentas personales de Gmail y Outlook.com no cuentan.

Al quitar a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras, las personas que lo integran, sus roles y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar sus roles, quitarlas y responder a las solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine autohospedada, puedes ver quién forma parte del Fleet y acceder a sus ajustes en tu cuenta, donde puedes gestionar a las personas y las invitaciones.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: conexiones compartidas, seguridad, inicio de sesión de empresa, qué Machine responde y estas dos opciones:

- **Personas eliminadas recientemente**: cada persona a la que se ha quitado o que se ha ido. «Eliminada, confirmado» significa que su Machine ha borrado los datos de trabajo y que se ha cerrado su sesión en todas partes. Hasta entonces, aparece **Pendiente** y el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, cambios de rol, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También indica cada vez que nuestro equipo de soporte lee el informe de la Machine de un miembro o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** exporta la actividad. Se conserva durante 12 meses.

**Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activado, la Machine de cada miembro nuevo espera a que des tu visto bueno, incluso en un Fleet gratuito. Si está desactivado, en un Fleet gratuito se inicia de inmediato y se te avisa. Si la Machine tiene un coste, siempre espera a que confirmes el importe.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmado» cuando todas las Machines han perdido el acceso.
