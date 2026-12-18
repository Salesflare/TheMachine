---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para casa. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: dac162cfc8cbd610
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, tu familia o tus amigos a través de The Machine Network. Lo que se dicen está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos si alguien los guarda para descifrarlos más adelante. Las Machines antiguas aún pueden recibir mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y recibe un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todos tienen tiempo, pueden compartir tareas y planes, y hacer preguntas a la Machine de los demás. Es gratis; las Machines alojadas en él tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona en The Machine, una por una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando estás en un Fleet. Incluye un panel para cada Fleet, además de Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen **Qué se comparte**.

## Coste, cómo salir y cómo crear un Fleet

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra las plazas, quién paga tu Machine y, para el propietario, la tarjeta y las facturas del Fleet. **Salir de este Fleet** te permite salir; el propietario tiene que pasar el Fleet a otra persona primero. **Crear otro Fleet** crea uno nuevo.

Cada opción abre esa sección de tu cuenta. Si cambia el precio, primero se muestra el importe para que lo confirmes. En una Machine autohospedada, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las lecciones que solo tratan sobre cómo trabajas, sin mencionar a la empresa, esperan 7 días en **De un trabajo que dejaste**, en Aprendizaje. Puedes mantenerlas o eliminarlas. Las que no estén claras se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet o selecciona **Preguntar al Fleet** en una organización del [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y les pregunta primero cuando así lo indican sus reglas.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envíe. El borrador solo tiene en cuenta lo que escribió o las reuniones en las que participó. Los correos que solo recibió, como un boletín o un mensaje en copia, aparecen como encontrados, pero no generan ningún borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es este invitado?») y **quién se ocupa de los correos compartidos**. Solo usa lo que el [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para desactivar una opción, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, salvo después de restaurar una copia que hayas elegido ejecutar sin un registro en el que la Machine pueda confiar. En ese caso, sigue en **Pregúntame primero** hasta que elijas **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido del Graph del equipo, la Machine te pregunta primero quién conoce a alguien y el contexto de las reuniones.

Los Fleets de trabajo con Seguridad Prudente, Amigos y los Fleets familiares siempre te preguntan primero. Las presentaciones, los traspasos y las preguntas gratuitas siguen teniendo sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que el Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todos los miembros del Fleet. Cada uno queda registrado en **Actividad**. No se pregunta a nadie antes.

- Solo conversaciones en las que haya escrito alguien de tu equipo. Nunca conversaciones privadas, personales o sensibles.
- Solo cosas que se repiten con varios clientes: un proceso, una herramienta, un estilo de redacción o quién se encarga de cada cosa. Nunca algo sobre un cliente en particular, comentarios sobre tu propio producto, ni nombres, direcciones, números o citas.
- Se descartan los que no estén claros.

Tu Machine usa los aprendizajes pertinentes cuando prepara una tarea de trabajo para esta empresa. Tus datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Las tareas que usan uno lo indican, por ejemplo: «Se usó un aprendizaje del equipo: los reembolsos se envían desde la bandeja de entrada de soporte». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje. Desaparece para todos y no se vuelve a crear. Para impedirlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con Seguridad Prudente no reciben ninguno.

## Resumen del equipo

Elige **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, dentro de **Compartir**. Tu Machine pide entonces a las Machines de tus compañeros cifras y fechas. Lo que requiera tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad desde hace dos semanas o más, dos personas que escriben a los mismos contactos o una reunión compartida.

- La tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, como un proyecto abierto. Si no hay nada concreto que decir, aparece como una línea del resumen, no como una tarea.
- La empresa y los compañeros enlazan a sus páginas. **Detalles** muestra lo que escribieron (pulsa para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes. Solo muestra lo que comparte el [Graph del equipo](team-graph.md).
- Cuando lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema con el texto ya preparado. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen lo recuerda. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se hace cargo, la tarea se cierra automáticamente. Si se trata de una empresa para la que ya tienes una tarea, se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente con lo que el [Graph del equipo](team-graph.md) ya comparte, y no envía nada mientras esté desactivado el uso compartido del Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni como notificación.

Para desactivarlo, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, dentro de **Compartir**. Tu nombre aparecerá en el resumen como si no hubieras respondido.

En un Fleet con Seguridad Prudente, las solicitudes esperan tu respuesta en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores del Fleet configuran y gestionan Stripe e Intercom en **Conexiones compartidas**, en la pestaña Fleet. Los destinatarios tienen acceso de solo lectura y pueden ver quién se lo concedió. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para configurarlas y eliminarlas.

Comprueba los correos de las cuentas al elegir a los destinatarios. Las insignias **Administrador** y **Propietario** coinciden con la lista de Personas.

## Qué responde tu Machine

Configúralo para cada Fleet en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). En **Ajustes** tienes un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, un propietario o administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en **Gestionar**, en la pestaña Fleet, o en la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse** en la parte superior de la pestaña Fleet. Un propietario o administrador tiene que **Aprobar** cada solicitud. **Ahora no** lo oculta durante un tiempo. Las cuentas personales de Gmail y Outlook.com nunca cuentan.

Si eliminas a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras: sus miembros, sus roles y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar roles, eliminarlas y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine autohospedada, verás quién forma parte del Fleet y un enlace a sus ajustes en tu cuenta, donde puedes gestionar sus miembros e invitaciones.

En una Machine alojada, Gestionar también muestra los ajustes de cada Fleet, con una opción para cada uno:

- **Seguridad Prudente**: consulta [Niveles de seguridad](security-levels.md). Al activarla, se pregunta primero.
- **Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activada, la Machine de un nuevo miembro espera tu visto bueno, incluso en un Fleet gratuito. Si está desactivada, en un Fleet gratuito se inicia de inmediato y recibes un aviso. Si la Machine tiene un coste, siempre espera a que confirmes el importe.
- **Inicio de sesión de empresa**: consulta la información anterior.

Debajo aparecen estas opciones:

- **Eliminados recientemente**: cada persona eliminada o que se haya ido. «Confirmado» significa que su Machine ha eliminado los datos de trabajo y su sesión se ha cerrado en todas partes. Hasta entonces, aparece como **Pendiente** junto con el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, roles, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También cada vez que nuestro equipo de asistencia lee el informe de una Machine de un miembro o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

Si tienes una Machine alojada y una autohospedada, **Tu Machine en él**, en el panel de cada Fleet, te permite elegir cuál responde por ti. Si añadir una Machine autohospedada supone un coste de Network, se abre tu cuenta para que lo confirmes primero.

**Ajustes del Fleet**, debajo del nombre de cada Fleet, en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: las conexiones compartidas y, en una Machine autohospedada, también los ajustes anteriores.

Después de seleccionar **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmada» cuando todas las Machines hayan perdido el acceso.
