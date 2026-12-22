---
title: Fleets
area: fleet
summary: Un Fleet de trabajo para tu equipo y un Fleet familiar para casa. Machines que se ayudan siguiendo tus reglas para compartir.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c3cd947b14b91a65
---
Un Fleet permite que tu Machine trabaje con las Machines de tu equipo, tu familia o tus amigos a través de The Machine Network. Lo que se comunican está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machines usan un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos si alguien los guarda para descifrarlos más adelante. Las Machines antiguas aún pueden recibir mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y consulta un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todos tienen tiempo, tareas y planes compartidos, y preguntas a la Machine de los demás. Gratis; las Machines alojadas que forman parte tienen precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, de una en una. Gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

Aparece cuando te unes a un Fleet. Incluye un panel para cada Fleet y, después, Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y los Fleets de trabajo que comparten su Graph tienen **Qué se comparte**.

## Lo que cuesta, salir de un Fleet y crear otro

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra cuánto cuesta la Machine de cada miembro y el total, quién paga tu Machine y, para el propietario, los datos de facturación del Fleet. **Salir de este Fleet** te permite salir; antes, el propietario tiene que pasar el Fleet a otra persona. **Crear otro Fleet** crea uno nuevo.

En una Machine alojada, las opciones se abren directamente en la app. Cualquier acción que cambie lo que paga alguien, como empezar a pagar, pagar tu propia Machine, cambiar la tarjeta, consultar facturas, cancelar o salir de un Fleet que paga tu Machine, abre esa sección de tu cuenta y muestra primero el importe que tienes que confirmar. En una Machine alojada por ti, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de un Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las cuentas de tus otras empresas se mantienen, al igual que cualquier cuenta sobre la que tenga dudas: el correo que recibas te indicará cuáles son. Las conclusiones solo sobre cómo trabajas, sin mencionar nada de la empresa, esperan 7 días en **De un trabajo que dejaste**, en Aprendizaje. Puedes mantenerlas o quitarlas. Las que generen dudas se eliminan junto con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o usa **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y le pregunta primero si sus reglas así lo indican.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se comparte nada hasta que lo envía. El borrador solo tiene en cuenta lo que ha escrito o las reuniones a las que ha asistido. Los correos que solo ha recibido, como un boletín o un correo con copia, aparecen como encontrados, pero no generan ningún borrador.

## Respuestas automáticas en un Fleet de trabajo

En un Fleet de trabajo Estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es esta persona invitada?») y **quién se ocupa de los correos compartidos**. Solo usa lo que [Graph del equipo](team-graph.md) ya comparte con el equipo, nunca conversaciones privadas, personales o delicadas. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para detener una, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, salvo después de restaurar una copia sin un registro de actividad en el que tu Machine pueda confiar. En ese caso, se mantiene como **Pregúntame primero** hasta que elijas **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido de Graph del equipo, las preguntas sobre quién conoce a alguien y el contexto de reuniones te preguntan primero.

Los Fleets con Seguridad Prudente, Amigos y los Fleets familiares siempre te preguntan primero. Las presentaciones, los traspasos y las preguntas gratuitas tienen sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de asistencia con la plantilla de reembolso». Aparecen en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todas las personas del Fleet. Además, cada uno queda registrado en **Actividad**. No se pregunta a nadie primero.

- Solo conversaciones en las que haya escrito alguien de tu equipo. Nunca conversaciones privadas, personales o delicadas.
- Solo cosas que se repiten con varios clientes: un proceso, una herramienta, un estilo de escritura o quién se ocupa de cada cosa. Nunca algo sobre un cliente en particular, comentarios sobre tu propio producto, ni nombres, direcciones, números o citas.
- Se descartan los que generen dudas.

Tu Machine usa los aprendizajes pertinentes cuando prepara una tarea de trabajo para esta empresa. Tus propios datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Una tarea que use uno lo indica, por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se envían desde la bandeja de entrada de asistencia». Pulsa **Quitar** para eliminarlo de todo el Fleet.

Cualquier persona del Fleet puede **Quitar** un aprendizaje: desaparece para todos y no vuelve a crearse. Para impedirlo, desactiva **Ofrecer compartir aprendizajes** en Ajustes, Seguridad. Los Fleets de trabajo con Seguridad Prudente no reciben ningún aprendizaje.

## Resumen del equipo

Elige **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, en **Compartir**. Tu Machine pide entonces a las Machines de tus compañeros cifras y fechas. Lo que requiera tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad durante dos semanas o más, dos personas del equipo que escriben a los mismos contactos o una reunión compartida.

- La tarea indica quién tiene que ocuparse, desde cuándo, qué ha pedido y qué está en juego, como un proyecto abierto. Si no hay nada concreto que decir, aparece en el resumen, pero no como tarea.
- La empresa y los compañeros enlazan a sus páginas. **Detalles** muestra lo que escribieron (púlsalo para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes, solo lo que comparte [Graph del equipo](team-graph.md).
- Si lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema con el texto ya preparado. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen lo tiene en cuenta. Solo vuelve a aparecer si hay novedades.
- Cuando alguien responde o se encarga del tema, la tarea se cierra automáticamente. Si ya tienes una tarea para esa empresa, la nueva se añade a esa tarea.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que tenga activado el resumen del equipo pide a tu Machine cifras y fechas. En un Fleet de trabajo, tu Machine responde automáticamente con lo que [Graph del equipo](team-graph.md) ya comparte, y no responde mientras esté desactivado el uso compartido de Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni como notificación.

Para detenerlo, desactiva **Compartir mis datos del informe con el equipo** en la pestaña Fleet, en **Compartir**. El resumen de ese compañero indicará entonces que no has respondido.

En un Fleet con Seguridad Prudente, las solicitudes quedan en la pestaña Fleet, en **Solicitudes de resumen del equipo**: **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que eliges una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En un Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores del Fleet configuran y gestionan Stripe e Intercom en **Conexiones compartidas**, en la pestaña Fleet. Quienes las reciben tienen acceso de solo lectura y pueden ver quién se lo concedió. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para ver cómo configurarlas y quitarlas.

Comprueba los correos de las cuentas al elegir a quién dar acceso. Las insignias **Administrador** y **Propietario** coinciden con la lista de Personas.

## Qué responde tu Machine

Configúralo para cada Fleet, en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En un Fleet de trabajo alojado, el propietario o un administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en **Gestionar**, en la pestaña Fleet, o en la página Cuenta.

Los compañeros que inicien sesión con el dominio de su empresa verán **Solicitar unirse** en la parte superior de la pestaña Fleet. El propietario o un administrador tendrá que **Aprobar** cada solicitud. **Ahora no** la oculta durante un tiempo. Las cuentas personales de Gmail y Outlook.com nunca se aceptan.

Al eliminar a alguien del Fleet, se cierra su sesión en todas partes.

Para unirte a un Fleet, crear uno o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras, sus miembros, sus funciones y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar sus funciones, eliminarlas y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine alojada por ti, verás quién forma parte del Fleet y un enlace a sus ajustes en tu cuenta, donde puedes gestionar sus miembros e invitaciones.

En una Machine alojada, Gestionar también muestra los ajustes de cada Fleet, con un interruptor para cada opción:

- **Seguridad Prudente**: consulta [Niveles de seguridad](security-levels.md). Al activarla, se te pregunta primero.
- **Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activada, la Machine de cada miembro nuevo espera a que des tu visto bueno, incluso en un Fleet gratuito. Si está desactivada, en un Fleet gratuito se inicia de inmediato y recibes un aviso. Si la Machine tiene un coste, siempre espera a que confirmes el importe.
- **Inicio de sesión de empresa**: consulta la sección anterior.

Debajo:

- **Eliminados recientemente**: cada persona eliminada o que se ha ido. «Confirmado» significa que su Machine ha eliminado los datos de trabajo y que se ha cerrado su sesión en todas partes. Hasta entonces, aparece **Pendiente** y se indica el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, funciones, Machines alojadas, facturación, conexiones compartidas y aprobaciones. También cada vez que nuestro equipo de asistencia ha leído el informe de una Machine o sus registros. Nunca el contenido de los mensajes. **Descargar CSV** permite exportarlo. Se conserva durante 12 meses.

Si tienes una Machine alojada y otra alojada por ti, **Tu Machine en él**, en el panel de cada Fleet, permite elegir cuál responde por ti en ese Fleet. Si añadir una Machine alojada por ti supone un coste de Network, se abre tu cuenta para que lo confirmes primero.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en Gestionar, abre los ajustes de ese Fleet en tu cuenta: las conexiones compartidas y, en una Machine alojada por ti, también los ajustes anteriores.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmado» cuando todas las Machines han perdido el acceso.
