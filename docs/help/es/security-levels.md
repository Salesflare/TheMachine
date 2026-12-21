---
title: Niveles de seguridad
area: security
summary: Un interruptor, Estándar o Prudente, configura tus ajustes de seguridad y privacidad. El administrador de un Fleet de trabajo elige un nivel para el Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: 6010c104c76304f6
---
## Dos niveles

Abre **Ajustes** y, después, **Seguridad**.

- **Estándar**: los ajustes predeterminados de hoy. No cambia nada.
- **Prudente**: más estricto, para cuando quieres menos información en el móvil y compartir menos.

Un nivel es un punto de partida. Si después cambias algún ajuste, el nivel pasa a ser **Personalizado**. Elige un nivel de nuevo para restablecer los ajustes.

## Qué cambia Prudente para ti

- **Texto en las notificaciones** desactivado: una notificación dice «Nueva tarea» o «Lista», no muestra el texto de la tarea.
- **Ofrecer guardar inicios de sesión** desactivado. Los sitios en los que has iniciado sesión y que guardaste permanecen así hasta que pulses **Olvidar todos los inicios de sesión guardados**.
- **Buscar contactos de trabajo**, **Ofrecer compartir aprendizajes** y **Compartir lo que se pregunta a la ayuda** desactivados.
- **Comprobar cuáles de mis contactos tienen una Machine** y **Dejar que me encuentren quienes tienen mi correo** desactivados.
- **Qué pueden preguntar otras Machines a la mía** configurado como **Desactivado**: no se pueden coordinar horarios con otras Machines. Consulta [Amigos y la Network](friends.md#scheduling-with-other-machines).
- En una familia, se te pregunta antes de compartir tus horarios de disponibilidad. Con amigos, se rechaza el contexto de las reuniones.

Prudente conserva tu historial igual que Estándar: la forma en que tu Machine ha hecho su trabajo se mantiene hasta que elimines aquello a lo que se refiere, y queda protegida en el disco de la misma manera.

## El nivel de un Fleet de trabajo

El propietario del Fleet o un administrador lo elige en los ajustes del Fleet: en **Ajustes** › **Cuenta**, pulsa **Fleet**. Todos los miembros del Fleet pueden verlo. Si es Prudente:

- Las respuestas a tus compañeros esperan tu visto bueno, no incluyen nombres y solo tratan sobre personas de tus cuentas de trabajo.
- Las presentaciones y los traspasos también esperan tu visto bueno.
- El Graph del equipo comparte los correos de clientes sin sus archivos adjuntos.
- Las notificaciones de las tareas de trabajo no muestran texto.
- No se buscan contactos de trabajo.
- Tu Machine no comprueba tus contactos en la Network ni permite que te encuentren por correo, a menos que lo hayas activado tú.
- Todos vuelven a iniciar sesión cada 7 días.
- Un enlace de invitación solo funciona con el correo al que se envió.

Los miembros pueden ser más estrictos que el Fleet, pero no menos. Se conservan sus propios ajustes y se restablecen si el Fleet vuelve a Estándar.

## Lo mismo en ambos niveles

Nada se comparte sin tu aprobación. Hazlo y los agentes de programación funcionan igual. Para iniciar sesión, siempre hace falta un código de autenticación o una clave de acceso.
