---
title: Fleets
area: fleet
summary: Una Fleet de trabajo para tu equipo y una Fleet familiar para casa. Machines que se ayudan entre sí según tus reglas para compartir.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 95072f762532d382
---
Una Fleet permite que tu Machine trabaje con las Machine de tu equipo, familia o amigos a través de The Machine Network. Lo que se comunican está cifrado de extremo a extremo, y tu Machine solo responde según tus reglas.

Con la versión 2 del formato de mensajes de Network, las Machine usan un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768) para proteger los mensajes nuevos si alguien los guarda para descifrarlos más adelante. Las Machine antiguas aún pueden recibir mensajes con la versión 1, que solo usa X25519.

## Tipos de Fleet

- **Fleet de trabajo**: tu equipo. Pasa trabajo, pregunta quién conoce a alguien, consigue presentaciones y consulta un resumen del equipo.
- **Fleet familiar**: hasta 6 personas. Cuando todos tienen tiempo, pueden compartir tareas y planes, y hacer preguntas a la Machine de los demás. Es gratis; las Machine alojadas que forman parte de ella tienen precio familiar. Consulta [Familia](family.md).
- **Amigos**: cualquier persona de The Machine, una por una. Es gratis. Consulta [Amigos](friends.md).

## La pestaña Fleet

En una Machine alojada, siempre está ahí. En tu ordenador, aparece cuando formas parte de una Fleet. Tiene un panel para cada Fleet, seguido de Amigos, Network, Compartir y Actividad. Los propietarios y administradores también tienen **Gestionar**, y una Fleet de trabajo que comparte su Graph tiene **Qué se comparte**.

## Cuánto cuesta, cómo salir y cómo crear otra Fleet

Debajo del nombre de cada Fleet, **Lo que cuesta** muestra cuánto cuesta la Machine de cada miembro y el total, quién paga el coste de tu Machine y, al propietario, los datos de facturación de la Fleet. **Salir de este Fleet** te permite salir; si eres propietario, primero tienes que transferirla a otra persona. **Crear otro Fleet** crea uno nuevo. ¿Todavía no formas parte de una Fleet? **Crear un Fleet** está en **Amigos**.

En una Machine alojada, se abren directamente en la app, y al crear una Fleet nueva pasas directamente a invitar a personas.

Cualquier cambio que afecte a lo que paga alguien (empezar a pagar, pagar tú el coste de tu Machine, cambiar la tarjeta, consultar facturas, cancelar o salir de una Fleet que paga tu Machine) abre el paso correspondiente de tu cuenta, donde puedes confirmar el importe. En una Machine autoalojada, se abre tu cuenta en una pestaña nueva para que inicies sesión.

Cuando sales de una Fleet de trabajo, tu Machine elimina los datos de trabajo de esa empresa y lo que aprendió de ellos. Las cuentas de tus otras empresas se mantienen, al igual que cualquier cuenta sobre la que no tenga certeza. El correo que recibes indica cuáles son.

También se elimina lo que llegó desde las cuentas de esa empresa que desconectaste antes, pero solo cuando tu Machine tiene claro que todo procede de esa cuenta. No puede confirmarlo en el caso de las cuentas que conectaste antes de finales de diciembre de 2026, así que se conserva lo que importaron. El correo no las indica.

Las lecciones que solo traten sobre tu forma de trabajar y no mencionen nada de la empresa quedan durante 7 días en **De un trabajo que dejaste**, en Aprendizaje. Puedes conservarlas o eliminarlas. Las que no sean seguras se eliminan con el resto.

## Pregunta a tu Fleet

Pregunta «¿quién conoce a alguien en Acme?» desde la pestaña Fleet, o selecciona **Preguntar al Fleet** en una organización de [Graph](graph.md). La Machine de cada compañero responde según sus propias reglas para compartir y les pregunta primero cuando así lo indican las reglas.

Para cualquier otra cosa, usa **Pregunta lo que quieras** en el panel de tu Fleet de trabajo. Cada compañero recibe un borrador de respuesta basado en sus propias cuentas de trabajo, y no se envía nada hasta que lo comparta. El borrador solo tiene en cuenta lo que escribió o las reuniones a las que asistió. Los correos que solo recibió, como un boletín o un mensaje en copia, aparecen como encontrados, pero no generan ningún borrador.

## Respuestas automáticas en una Fleet de trabajo

En una Fleet de trabajo Estándar, tu Machine responde automáticamente a tres tipos de preguntas de tus compañeros: **quién conoce a alguien**, **contexto de reuniones** («¿quién es esta persona invitada?») y **quién se ocupa de los correos compartidos**. Solo usa lo que el [Graph del equipo](team-graph.md) ya comparte con tu equipo, nunca conversaciones privadas, personales o sensibles. Cada respuesta aparece en la pestaña Fleet, en **Actividad**.

Para detener una respuesta, configúrala como **Nunca** en **Compartir**. Una regla guardada como **Pregúntame primero** funciona como **Siempre**, salvo después de que elijas restaurar sin un registro en el que la Machine pueda confiar. En ese caso, seguirá en **Pregúntame primero** hasta que elijas **Mantener** o **Devolver** en **Copia de seguridad**. Mientras esté desactivado el uso compartido del Graph del equipo, las preguntas sobre quién conoce a alguien y el contexto de reuniones te consultan primero.

Las Fleets de trabajo con Seguridad Prudente, Amigos y Familia siempre te consultan primero. Las presentaciones, los traspasos y las preguntas gratuitas siguen teniendo sus propias reglas.

## Aprendizajes del equipo

Tu Machine anota cómo trabaja tu equipo a partir de conversaciones con clientes que el Graph del equipo ya comparte, como máximo una vez al día. Por ejemplo: «Las solicitudes de reembolso se responden desde la bandeja de entrada de soporte con la plantilla de reembolso». Se muestran en el panel de tu Fleet de trabajo, en **Aprendizajes del equipo**, para todos los miembros de la Fleet, y cada uno queda registrado en **Actividad**. No se pregunta a nadie antes.

- Solo se incluyen conversaciones en las que alguien de tu equipo haya escrito. Nunca conversaciones privadas, personales o sensibles.
- Solo se incluye lo que se repite con varios clientes: un proceso, una herramienta, un estilo de redacción o quién se ocupa de cada cosa. Nunca algo sobre un cliente concreto, comentarios sobre tu propio producto, ni nombres, direcciones, números o citas.
- Se descartan los aprendizajes sobre los que no haya certeza.

Tu Machine usa los aprendizajes pertinentes al preparar una tarea de trabajo para esta empresa. Tus propios datos, reglas y habilidades tienen prioridad, y las tareas personales nunca los usan. Si una tarea usa un aprendizaje, lo indica. Por ejemplo: «Se ha usado un aprendizaje del equipo: los reembolsos se envían desde la bandeja de entrada de soporte». Pulsa **Quitar** para eliminarlo de toda la Fleet.

Cualquier persona de la Fleet puede **Quitar** un aprendizaje: desaparece para todos y no se vuelve a generar. Para impedirlo, desactiva **Ayudar a mejorar The Machine** en **Ajustes**, **Seguridad**. Las Fleets de trabajo Prudentes no reciben aprendizajes.

## Resumen del equipo

Selecciona **Diario** o **Semanal** para **Resumen del equipo** en la pestaña Fleet, en **Compartir**. A continuación, tu Machine pide a las Machine de tus compañeros recuentos y fechas. Lo que requiera tu atención aparece en Tareas, en Trabajo: un cliente que espera a un compañero, una empresa sin actividad desde hace dos semanas o más, dos personas del equipo que escriben a los mismos contactos o una reunión compartida.

- La tarea indica quién tiene que responder, desde cuándo, qué pidió y qué está en juego, como un proyecto abierto. Si no hay nada concreto que decir, aparece como una línea del resumen, no como una tarea.
- La empresa y los compañeros tienen enlaces a sus páginas. **Detalles** muestra lo que escribieron (púlsalo para leerlo), qué está en juego, quién del equipo está en contacto y sus conversaciones más recientes. Solo muestra lo que comparte el [Graph del equipo](team-graph.md).
- Si lo que escribieron solo está en el correo de un compañero, la tarea indica a quién preguntar.
- **Preguntar al equipo** les envía una pregunta sobre el tema, ya redactada. Sus respuestas aparecen en la tarea.
- **No hace falta** la cierra y el resumen aprende de ello. Solo vuelve a aparecer si hay algo nuevo.
- Cuando alguien responde o se encarga del tema, la tarea se cierra automáticamente. Si ya tienes una tarea para esa empresa, se añade a ella.

## Solicitudes de resumen del equipo

Cada mañana, un compañero que haya activado el resumen del equipo pide a tu Machine recuentos y fechas. En una Fleet de trabajo, tu Machine responde automáticamente solo con lo que ya comparte el [Graph del equipo](team-graph.md), y no responde si está desactivado el uso compartido del Graph del equipo. Cada respuesta aparece en la pestaña Fleet, en **Actividad**, nunca como tarea ni notificación.

Para dejar de responder, desactiva **Compartir mis datos del resumen con el equipo** en la pestaña Fleet, en **Compartir**. A partir de entonces, el resumen de tus compañeros indicará que no has respondido.

En una Fleet con Seguridad Prudente, las solicitudes aparecen para que las revises en la pestaña Fleet, en **Solicitudes de resumen del equipo**. Puedes elegir **Compartir una vez**, **Compartir siempre**, **Rechazar** o **Nunca**. No se comparte nada hasta que elijas una opción, y las solicitudes sin respuesta caducan.

## Graph del equipo

En una Fleet de trabajo, el trabajo con clientes se comparte con tu equipo después de que lo revises. Consulta [Graph del equipo](team-graph.md).

## Conexiones compartidas

Los propietarios y administradores de la Fleet configuran y gestionan Stripe e Intercom en **Conexiones compartidas**, en la pestaña Fleet. Los destinatarios tienen acceso de solo lectura y pueden ver quién se lo concedió. Consulta [Stripe](stripe.md) e [Intercom](intercom.md) para saber cómo configurarlas y eliminarlas.

Comprueba los correos de las cuentas al elegir destinatarios. Las insignias **Administrador** y **Propietario** coinciden con la lista de Personas.

## Qué responde tu Machine

Configúralo para cada Fleet en el panel Compartir. Consulta [Reglas para compartir](sharing-rules.md). **Ajustes** incluye un acceso directo: **Reglas de Fleet**.

## Inicio de sesión de empresa

Permite que tus compañeros se unan con su cuenta de empresa. En una Fleet de trabajo alojada, un propietario o administrador que haya iniciado sesión con Google Workspace o Microsoft 365 puede activar **Inicio de sesión de empresa** en **Gestionar**, en la pestaña Fleet, o en la página Cuenta.

Los compañeros que inicien sesión con el dominio de esa empresa verán **Solicitar unirse** en la parte superior de la pestaña Fleet. Un propietario o administrador debe **Aprobar** cada solicitud. **Ahora no** la oculta durante un tiempo. Las cuentas personales de Gmail y Outlook.com nunca cuentan.

Si eliminas a alguien de la Fleet, se cerrará su sesión en todas partes.

Para unirte a una Fleet, crear una o vincular una Machine en tu propio ordenador, consulta [Planes y facturación](plans-and-billing.md) y [Amigos y la Network](friends.md).

## Para propietarios y administradores

**Gestionar**, en la pestaña Fleet, muestra cada Fleet que administras, sus miembros, sus roles y las invitaciones. En una Machine alojada, puedes invitar a personas, cambiar roles, eliminarlas y responder a solicitudes para unirse desde ahí. Si un cambio afecta al precio, se abre tu cuenta para que lo confirmes primero. En una Machine autoalojada, se muestra quién forma parte de la Fleet y un enlace a sus ajustes en tu cuenta, donde puedes gestionar sus miembros e invitaciones.

En una Machine alojada, Gestionar también incluye los ajustes de cada Fleet, con un interruptor para cada opción:

- **Seguridad Prudente**: consulta [Niveles de seguridad](security-levels.md). Si la activas, se te preguntará primero.
- **Preguntarme antes de iniciar la Machine de un miembro**, para el propietario: si está activado, la Machine de cada nuevo miembro espera a que des tu visto bueno, incluso en una Fleet gratuita. Si está desactivado, en una Fleet gratuita se inicia de inmediato y se te avisa. Si la Machine tiene un coste, siempre espera a que confirmes el importe.
- **Inicio de sesión de empresa**: consulta la información anterior.

Debajo aparecen estas opciones:

- **Eliminados recientemente**: cada persona eliminada o que se haya ido. «Confirmado» significa que su Machine eliminó los datos de trabajo y se cerró su sesión en todas partes. Hasta entonces, aparece **Pendiente** y el motivo.
- **Actividad**: quién hizo qué y cuándo: invitaciones, incorporaciones, eliminaciones, cambios de rol, Machine alojadas, facturación, conexiones compartidas y aprobaciones. También registra cada vez que nuestro equipo de soporte lee el informe de una Machine de un miembro o sus registros. Nunca incluye el contenido de los mensajes. **Descargar CSV** lo exporta. Se conserva durante 12 meses.

Si tienes una Machine alojada y otra autoalojada, **Tu Machine en él**, en el panel de cada Fleet, te permite elegir cuál responde por ti en esa Fleet. Si añadir una Machine autoalojada genera un coste de Network, se abre tu cuenta para que lo confirmes primero.

**Siguiente propietario**, en Gestionar, permite preguntarle una vez al propietario quién se hará cargo de la Fleet si elimina su cuenta.

**Ajustes del Fleet**, debajo del nombre de cada Fleet en su panel y en **Gestionar**, abre los ajustes anteriores para los propietarios y administradores de una Machine alojada. Para los miembros y en tu ordenador, abre los ajustes de esa Fleet en tu cuenta.

Después de **Dejar de compartir**, una conexión compartida muestra «Eliminada, confirmada» cuando todas las Machine hayan perdido acceso.
