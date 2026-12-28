---
title: Niveles de seguridad
area: security
summary: Un solo selector, Estándar o Prudente, configura tus ajustes de seguridad y privacidad. El administrador de un Fleet de trabajo elige el nivel para el Fleet.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: a5ed90dccee60108
---
## Dos niveles

Abre **Ajustes** y después **Seguridad**.

- **Estándar**: la configuración predeterminada actual. No cambia nada.
- **Prudente**: más estricto, para cuando quieres tener menos cosas en el móvil y compartir menos.

Un nivel es un punto de partida. Si después cambias algún ajuste, el nivel pasa a mostrar **Personalizado**. Vuelve a elegir un nivel para restablecerlos. Estándar nunca vuelve a activar el aprendizaje ni los temas de la ayuda para el equipo de The Machine: solo tú puedes hacerlo con **Ayudar a mejorar The Machine**.

## Qué cambia Prudente para ti

- **Texto en las notificaciones**: **Desactivado**. Una notificación dice «Nueva tarea» o «Lista», no lo que dice la tarea.
- **Ofrecer guardar inicios de sesión**: **Desactivado**. Los inicios de sesión que guardaste se conservan hasta que pulses **Olvidar todos los inicios de sesión guardados**.
- **Buscar contactos de trabajo**: **Desactivado**. No se comparten aprendizajes ni temas de la ayuda con el equipo de The Machine.
- **Comprobar cuáles de mis contactos tienen una Machine** y **Dejar que me encuentren quienes tienen mi correo**: **Desactivado**.
- **Qué pueden preguntar otras Machines a la mía**: **Desactivado**. No se pueden programar reuniones con otras Machines. Consulta [Amigos y la Network](friends.md#scheduling-with-other-machines).
- En una familia, te pregunta antes de compartir tus horas libres y ocupadas. Con amigos, el contexto de las reuniones se rechaza.

Prudente conserva tu historial igual que Estándar: la forma en que tu Machine hizo su trabajo se mantiene hasta que elimines aquello a lo que se refiere, protegida en el disco de la misma manera.

## El nivel de un Fleet de trabajo

El propietario del Fleet o un administrador lo elige en los ajustes del Fleet: en **Ajustes** › **Cuenta**, pulsa **Fleet**. Todos los miembros del Fleet lo ven. Cuando está en Prudente:

- Las respuestas a tus compañeros de equipo esperan tu visto bueno, no incluyen nombres y solo hablan de personas de tus cuentas de trabajo.
- Las presentaciones y los traspasos también esperan tu visto bueno.
- El Graph del equipo comparte los correos de clientes sin sus archivos adjuntos.
- Las notificaciones de las tareas de trabajo no muestran texto.
- No se buscan contactos de trabajo.
- Tu Machine no comprueba tus contactos en la Network ni permite que te encuentren por correo, a menos que lo hayas activado tú.
- Todos vuelven a iniciar sesión cada 7 días.
- Un enlace de invitación solo funciona con el correo al que se envió.

Los miembros pueden elegir ajustes más estrictos que los del Fleet, pero no menos estrictos. Se conservan sus propias elecciones y vuelven a aplicarse si el Fleet regresa a Estándar.

## Igual en ambos

No se envía nada sin tu visto bueno. Hazlo y los agentes de programación funcionan igual. Para iniciar sesión siempre hace falta un código de autenticación o una llave de acceso.
