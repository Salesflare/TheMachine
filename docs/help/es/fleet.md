---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para tu hogar. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: fb342153e5bf35f5
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, familia o amistades a través de The Machine Network. Lo que se comunican está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768) para proteger los mensajes nuevos por si alguien los guarda para descifrarlos más adelante. Las Machines más antiguas aún pueden recibir mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: para tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y consulta un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todo el mundo está disponible, pueden compartir tareas y planes, y hacer preguntas a la Machine de los demás. Es gratis; las Machines alojadas que forman parte tienen precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, una por una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando ya formas parte de un Fleet, con un panel para cada Fleet y, después, Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen **Qué se comparte**.

## Coste, salida y creación de un Fleet

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra cuánto cuesta la Machine de cada miembro y el total, quién paga tu Machine y, para el propietario, los datos de facturación del Fleet. **Salir de este Fleet** te permite salir; si eres el propietario, primero tienes que pasar el Fleet a otra persona. **Crear otro Fleet** inicia uno nuevo.

En una Machine alojada, estas opciones se abren directamente en la app. Cualquier cambio que afecte a lo que paga alguien (empezar a pagar, pagar tu propia Machine, la tarjeta, las facturas, cancelar o salir de un Fleet que paga tu Machine) abre el paso correspondiente de tu cuenta, donde puedes confirmar primero el importe. En una Machine autoalojada, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Los aprendizajes que solo tratan de cómo trabajas y no mencionan nada de la empresa quedan 7 días en **De un trabajo que dejaste**, en Aprendizaje: puedes conservarlos o eliminarlos. Los que no están claros se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o usa **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero de equipo responde según sus propias reglas para compartir y, si la regla lo indica, primero le pregunta.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero de equipo recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envíe. El borrador solo tiene en cuenta lo que escribió o las reuniones en las que participó. Los correos que solo recibió, como un boletín o un correo en copia, aparecen como encontrados, pero no generan ningún borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo Estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros de equipo: **quién conoce a alguien**, **contexto de reuniones** («¿quién es esta persona invitada?») y **quién se ocupa de los correos compartidos**. Solo usa lo que el [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para detener una de estas respuestas, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, excepto después de que elijas restaurar sin un registro en el que Machine pueda confiar: en ese caso, sigue en **Pregúntame primero** hasta que uses **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido del Graph del equipo, las preguntas sobre quién conoce a alguien y el contexto de reuniones te las consultan primero.

Los Fleets de trabajo con Seguridad Prudente, Amigos y los Fleets familiares siguen preguntándote primero. Las presentaciones, los traspasos y las preguntas gratuitas mantienen sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que el Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todas las personas del Fleet, y cada uno queda registrado en **Actividad**. No se pregunta a nadie primero.

- Solo se tienen en cuenta las conversaciones en las que alguien de tu equipo escribió. Nunca las privadas, personales o sensibles.
- Solo se incluye lo que se repite con varios clientes: un proceso, una herramienta, un estilo de redacción o quién se ocupa de cada cosa. Nunca algo sobre un solo cliente, comentarios sobre tu propio producto ni nombres, direcciones, números o citas.
- Se descartan los aprendizajes que no están claros.

Tu Machine usa los aprendizajes pertinentes al preparar una tarea de trabajo para esta empresa. Tus propios datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Las tareas que usan uno lo indican, por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se tramitan desde la bandeja de entrada de soporte». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje: desaparece para todo el mundo y no se vuelve a crear. Para impedirlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con Seguridad Prudente no reciben ninguno.

## Resumen del equipo

Elige **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, en **Compartir**. Entonces tu Machine pide a las Machines de tus compañeros de equipo cifras y fechas. Lo que requiere tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa que lleva dos semanas o más sin actividad, dos personas del equipo que escriben a los mismos contactos o una reunión compartida.

- Una tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, por ejemplo, un proyecto abierto. Si no hay nada concreto que decir, se queda como una línea del resumen y no se convierte en tarea.
- La empresa y los compañeros de equipo enlazan a sus páginas. **Detalles** muestra lo que escribieron (pulsa para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes, solo las que comparte el [Graph del equipo](team-graph.md).
- Si lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema, con el texto ya preparado. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen lo tiene en cuenta. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se hace cargo, la tarea se cierra automáticamente. Si una tarea trata de una empresa para la que ya tienes otra, se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero de equipo que tenga activado el resumen del equipo le pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente solo con lo que ya comparte el [Graph del equipo](team-graph.md), y no responde si está desactivado el uso compartido del Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni como notificación.

Para detenerlo, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, en **Compartir**. Entonces, el resumen de tus compañeros indicará que no has respondido.

En un Fleet con Seguridad Prudente, las solicitudes quedan pendientes en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores del Fleet configuran y gestionan Stripe e Intercom en **Conexiones compartidas**, en la pestaña Fleet. Las personas destinatarias tienen acceso de solo lectura y pueden ver quién se lo concedió. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para configurarlas y eliminarlas.

Comprueba los correos de las cuentas al elegir a las personas destinatarias. Las insignias **Administrador** y **Propietario** coinciden con la lista de Personas.

## Qué responde tu Machine

Configúralo para cada Fleet, en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros de equipo se unan con su cuenta de empresa. En un Fleet de trabajo alojado, el propietario o un administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en **Gestionar**, en la pestaña Fleet, o en la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse** en la parte superior de su pestaña Fleet, y el propietario o un administrador tendrá que **Aprobar** cada solicitud. **Ahora no** lo oculta durante un tiempo. Las cuentas personales de Gmail y Outlook.com nunca cuentan.

Al quitar a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras: sus miembros, sus roles y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar roles, quitarlas y responder a solicitudes para unirse, todo desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine autoalojada, muestra quién forma parte del Fleet y un enlace a los ajustes de ese Fleet en tu cuenta, donde puedes gestionar sus miembros e invitaciones.

En una Machine alojada, Gestionar también incluye los ajustes de cada Fleet, con un interruptor para cada opción:

- **Seguridad Prudente**: consulta [Niveles de seguridad](security-levels.md). Al activarla, se te pregunta primero.
- **Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activada, la Machine de un nuevo miembro espera a que des el visto bueno, incluso en un Fleet gratis. Si está desactivada, en un Fleet gratis se inicia de inmediato y se te avisa. Una Machine de pago siempre espera a que confirmes el importe.
- **Inicio de sesión de empresa**: consulta la información anterior.

Debajo aparecen estas opciones:

- **Eliminados recientemente**: cada persona a la que se quitó o que se fue. «Confirmado» significa que su Machine eliminó los datos de trabajo y que se cerró su sesión en todas partes. Hasta entonces, aparece **Pendiente** y se indica el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, roles, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También muestra cada vez que nuestro equipo de soporte leyó el informe de la Machine de un miembro o sus registros. Nunca muestra el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

Si tienes una Machine alojada y otra autoalojada, **Tu Machine en él**, en el panel de cada Fleet, permite elegir cuál responde por ti en ese Fleet. Si al añadir una Machine autoalojada se genera un coste de Network, se abre tu cuenta para que lo confirmes primero.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: las conexiones compartidas y, en una Machine autoalojada, también los ajustes anteriores.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmado» cuando todas las Machines han perdido el acceso.
