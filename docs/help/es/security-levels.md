---
title: Niveles de seguridad
area: security
summary: Un solo selector, Estándar o Prudente, define tus ajustes de seguridad y privacidad. El administrador de un Fleet de trabajo elige el nivel para todo el Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 6b5ff7d5803b6c7b
---
## Dos niveles

Abre **Ajustes** y luego **Seguridad**.

- **Estándar**: los ajustes predeterminados de hoy. No cambia nada.
- **Prudente**: más estricto, para cuando quieres menos información en el móvil y compartir menos.

Un nivel es un punto de partida. Si después cambias algún ajuste, el nivel pasa a **Personalizado**. Elige un nivel de nuevo para restablecer los ajustes.

## Qué cambia Prudente para ti

- **Texto en las notificaciones** desactivado: una notificación dice «Nueva tarea» o «Para revisar», no el contenido de la tarea.
- **Ofrecer guardar inicios de sesión** desactivado. Los sitios con sesión iniciada que guardaste se conservan hasta que pulses **Olvidar todos los inicios de sesión guardados**.
- **Buscar contactos de trabajo**, **Ofrecer compartir aprendizajes** y **Compartir lo que se pregunta a la ayuda** desactivados.
- **Comprobar cuáles de mis contactos tienen una Machine** y **Dejar que me encuentren quienes tienen mi correo** desactivados.
- **Qué pueden preguntar otras Machines a la mía** se establece en **Desactivado**: no se puede coordinar con otras Machines. Consulta [Amigos y la Network](friends.md#scheduling-with-other-machines).
- En una familia, primero se te pregunta si se pueden compartir tus horarios de disponibilidad. Con Amigos, se rechaza el contexto de las reuniones.

Prudente conserva tu historial igual que Estándar: se guarda cómo hizo su trabajo tu Machine hasta que elimines aquello a lo que se refiere. Se protege en el disco de la misma manera.

## Nivel de un Fleet de trabajo

La persona propietaria del Fleet o un administrador elige el nivel en los ajustes del Fleet: en **Ajustes** › **Cuenta**, pulsa **Fleet**. Todas las personas del Fleet lo ven. Cuando está en Prudente:

- Las respuestas a tus compañeros esperan tu visto bueno, no incluyen nombres y solo se refieren a personas de tus cuentas de trabajo.
- Las presentaciones y los traspasos también esperan tu visto bueno.
- Graph del equipo comparte los correos de los clientes sin sus archivos adjuntos.
- Las notificaciones de las tareas de trabajo no muestran el texto.
- No se buscan contactos de trabajo.
- Tu Machine no comprueba tus contactos en Network ni permite que te encuentren por correo, a menos que lo hayas activado tú.
- Todo el mundo vuelve a iniciar sesión cada 7 días.
- Un enlace de invitación solo funciona con el correo al que se envió.

Los miembros pueden aplicar ajustes más estrictos que los del Fleet, pero no menos estrictos. Se conservan sus propios ajustes y vuelven a aplicarse si el Fleet regresa a Estándar.

## Igual en ambos niveles

No se envía nada sin tu visto bueno: ves cada borrador y pulsas **Enviar**. **Hazlo** y los agentes de programación funcionan igual. Para iniciar sesión siempre hace falta un código de autenticación o una clave de acceso.
