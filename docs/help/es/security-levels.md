---
title: Niveles de seguridad
area: security
summary: Un único selector, Estándar o Prudente, configura tus opciones de seguridad y privacidad. El administrador de un Fleet de trabajo elige una opción para el Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: df722642c7fc2ef1
---
## Dos niveles

Abre **Ajustes** y luego **Seguridad**.

- **Estándar**: los valores predeterminados actuales. No cambia nada.
- **Prudente**: más estricto, para cuando quieres tener menos cosas en el móvil y compartir menos.

Un nivel es un punto de partida. Si cambias cualquier ajuste después, el nivel pasa a ser **Personalizado**. Elige un nivel otra vez para restablecer los ajustes.

## Qué cambia Prudente para ti

- **Texto en las notificaciones** desactivado: una notificación dice «Nueva tarea» o «Lista», no el contenido de la tarea.
- **Ofrecer guardar inicios de sesión** desactivado. Los sitios en los que has iniciado sesión y que guardaste se mantienen hasta que pulses **Olvidar todos los inicios de sesión guardados**.
- **Buscar contactos de trabajo**, **Ofrecer compartir aprendizajes** y **Compartir lo que se pregunta a la ayuda** desactivados.
- **Comprobar cuáles de mis contactos tienen una Machine** y **Dejar que me encuentren quienes tienen mi correo** desactivados.
- **Qué pueden preguntar otras Machines a la mía** se establece en **Desactivado**: no se pueden coordinar horarios con otras Machines. Consulta [Amigos y la Network](friends.md#scheduling-with-other-machines).
- En una Familia, primero se te pregunta antes de compartir tus horarios de disponibilidad. Con Amigos, se rechaza el contexto de la reunión.

Prudente conserva tu historial igual que Estándar: se mantiene el registro de cómo ha trabajado tu Machine hasta que elimines aquello al que corresponde. Se protege en el disco de la misma manera.

## Nivel de un Fleet de trabajo

El propietario o un administrador del Fleet lo elige en los ajustes del Fleet: ve a **Ajustes** › **Cuenta** y pulsa **Fleet**. Todos los miembros del Fleet pueden verlo. Cuando está en Prudente:

- Las respuestas a tus compañeros esperan tu visto bueno, sin nombres y solo sobre personas de tus cuentas de trabajo.
- Las presentaciones y los traspasos también esperan tu visto bueno.
- Graph del equipo comparte los correos de los clientes sin sus archivos adjuntos.
- Las notificaciones de las tareas de trabajo no muestran texto.
- No se buscan contactos de trabajo.
- Tu Machine no comprueba tus contactos en la Network ni permite que te encuentren por correo, a menos que lo hayas activado tú.
- Todos tienen que volver a iniciar sesión cada 7 días.
- Un enlace de invitación solo funciona con el correo al que se envió.

Los miembros pueden aplicar una configuración más estricta que la del Fleet, pero no una más permisiva. Se conservan sus propias opciones y vuelven a aplicarse si el Fleet vuelve a Estándar.

## Lo mismo en ambos niveles

No se comparte nada sin tu aprobación. **Hazlo** y los agentes de programación funcionan igual. Para iniciar sesión, siempre hace falta un código de autenticación o una clave de acceso.
