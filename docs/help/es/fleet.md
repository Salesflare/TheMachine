---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para casa. Machines que se ayudan según tus reglas para compartir.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: e602f9cacfacffbb
---
Un Fleet permite que tu Machine colabore con las Machines de tu equipo, tu familia o tus amigos a través de The Machine Network. Todo lo que se comunican está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos si alguien los guarda para descifrarlos más adelante. Las Machines antiguas todavía pueden recibir mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y recibe un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Tareas y planes compartidos cuando todos tienen tiempo, y preguntas a la Machine de los demás. Gratis; las Machines alojadas que forman parte tienen un precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, una a una. Gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando formas parte de un Fleet, con un panel para cada Fleet, seguido de Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen **Qué se comparte**.

## Lo que cuesta, salir y crear un Fleet

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra cuánto cuesta la Machine de cada miembro y el total, quién paga tu Machine y, para el propietario, los datos de facturación del Fleet. **Salir de este Fleet** te permite salir; si eres el propietario, primero tienes que pasar el Fleet a otra persona. **Crear otro Fleet** crea uno nuevo.

En una Machine alojada, estas opciones se abren directamente en la app. Cualquier cambio que modifique lo que paga alguien, como empezar a pagar, pagar tú mismo tu Machine, cambiar la tarjeta, ver facturas, cancelar o salir de un Fleet que paga tu Machine, abre esa sección de tu cuenta. Antes de confirmar, verás el importe. En una Machine autoalojada, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las lecciones que solo tratan sobre cómo trabajas, sin mencionar nada de la empresa, permanecen durante 7 días en **De un trabajo que dejaste**, dentro de Aprendizaje. Puedes mantenerlas o quitarlas. Las que no sean claras se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o usa **Pregunta al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y, si la regla lo indica, primero le pregunta.

Para cualquier otra consulta, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envíe. El borrador solo incluye lo que haya escrito o las reuniones a las que haya asistido. Los correos que solo haya recibido, como un boletín o un mensaje en copia, aparecen como encontrados, pero no generan un borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo Estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es esta persona invitada?») y **quién se ocupa de los correos compartidos**. Solo usa lo que [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o confidenciales. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para desactivar una opción, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, excepto después de restaurar una copia que hayas elegido ejecutar sin un registro en el que Machine pueda confiar. En ese caso, seguirá en **Pregúntame primero** hasta que elijas **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido de Graph del equipo, las opciones de quién conoce a alguien y el contexto de reuniones te preguntarán primero.

Los Fleets con Seguridad Prudente, Amigos y los Fleets familiares siempre te preguntan primero. Las presentaciones personales, los traspasos y las preguntas gratuitas siguen teniendo sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de las conversaciones con clientes que Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de asistencia con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, donde todos los miembros del Fleet pueden verlos. Cada uno queda registrado en **Actividad**. No se pregunta a nadie primero.

- Solo se tienen en cuenta las conversaciones en las que haya escrito alguien del equipo. Nunca las privadas, personales o confidenciales.
- Solo se incluyen patrones que se repiten con varios clientes: un proceso, una herramienta, un estilo de escritura o quién se ocupa de cada cosa. Nunca información sobre un cliente concreto, comentarios sobre tu propio producto, ni nombres, direcciones, números o citas.
- Se descartan los aprendizajes que no sean claros.

Tu Machine utiliza los aprendizajes pertinentes al preparar una tarea de trabajo para esta empresa. Primero tiene en cuenta tus propios datos, reglas y habilidades, y nunca los usa para tareas personales. Si una tarea usa un aprendizaje, lo indica, por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se tramitan desde la bandeja de entrada de asistencia». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier miembro del Fleet puede **Quitar** un aprendizaje. Se elimina para todos y no se vuelve a generar. Para impedirlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con Seguridad Prudente no reciben ningún aprendizaje.

## Resumen del equipo

Elige **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, en **Compartir**. Entonces, tu Machine pide a las Machines de tus compañeros que le envíen cifras y fechas. Lo que necesite tu atención aparecerá en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad durante dos semanas o más, dos personas del equipo escribiendo a los mismos contactos o una reunión compartida.

- Una tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, como un proyecto abierto. Si no hay nada concreto que añadir, se queda como una línea en el resumen y no se convierte en una tarea.
- La empresa y los compañeros enlazan a sus páginas. **Detalles** muestra lo que escribieron (pulsa para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes, solo lo que comparte [Graph del equipo](team-graph.md).
- Si lo que escribió un compañero solo está en su correo, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema, ya rellenada. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen aprende de ello. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se encarga del tema, la tarea se cierra automáticamente. Si la tarea es sobre una empresa para la que ya tienes otra tarea, se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente con lo que [Graph del equipo](team-graph.md) ya comparte, y no responde si el uso compartido de Graph del equipo está desactivado. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni como notificación.

Para desactivarlo, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, en **Compartir**. A partir de entonces, el resumen de tus compañeros indicará que no has respondido.

En un Fleet con Seguridad Prudente, las solicitudes esperan en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores del Fleet configuran y gestionan Stripe e Intercom desde **Conexiones compartidas** en la pestaña Fleet. Los destinatarios tienen acceso de solo lectura y pueden ver quién se lo concedió. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para saber cómo configurarlas y quitarlas.

Comprueba los correos de las cuentas al elegir destinatarios. Las insignias **Administrador** y **Propietario** coinciden con la lista Personas.

## Qué responde tu Machine

Configúralo para cada Fleet en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, un propietario o administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** desde **Gestionar**, en la pestaña Fleet, o desde la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse** en la parte superior de la pestaña Fleet. Un propietario o administrador debe **Aprobar** cada solicitud. **Ahora no** la oculta durante un tiempo. Las cuentas personales de Gmail y Outlook.com nunca cuentan.

Si eliminas a alguien del Fleet, se cerrará su sesión en todas partes.

Para unirte a un Fleet, crear uno o emparejar una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra todos los Fleets que administras, sus miembros, sus roles y las invitaciones. En una Machine alojada, puedes enviar invitaciones, cambiar roles, eliminar miembros y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine autoalojada, verás quién forma parte del Fleet y un enlace a los ajustes del Fleet en tu cuenta, donde puedes gestionar sus miembros e invitaciones.

En una Machine alojada, Gestionar también incluye los ajustes de cada Fleet, con un interruptor para cada opción:

- **Seguridad Prudente**: consulta [Niveles de seguridad](security-levels.md). Al activarla, siempre se te pregunta primero.
- **Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activada, la Machine de un miembro nuevo espera tu visto bueno, incluso en un Fleet gratuito. Si está desactivada, en un Fleet gratuito se inicia de inmediato y se te avisa. Si una Machine tiene un coste, siempre se espera a que confirmes el importe.
- **Inicio de sesión de empresa**: consulta más arriba.

Debajo aparecen estas opciones:

- **Eliminados recientemente**: cada persona que se haya eliminado o haya salido. «Confirmado» significa que su Machine ha eliminado los datos de trabajo y que su sesión está cerrada en todas partes. Hasta entonces, aparece **Pendiente** y el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, cambios de rol, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También indica cada vez que nuestro equipo de asistencia ha leído el informe o los registros de la Machine de un miembro. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

Si tienes una Machine alojada y otra autoalojada, **Tu Machine en él**, en el panel de cada Fleet, te permite elegir cuál responde por ti en ese Fleet. Si añadir una Machine autoalojada implica pagar por Network, se abre tu cuenta para que confirmes el importe primero.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: las conexiones compartidas y, en una Machine autoalojada, también los ajustes anteriores.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmado» cuando todas las Machines han perdido acceso a ella.
