---
title: Niveles de seguridad
area: security
summary: Un único selector, **Estándar** o **Prudente**, configura tus ajustes de seguridad y privacidad. El administrador de un Fleet de trabajo elige el nivel para el Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 9e607c8503623763
---
## Dos niveles

Abre **Ajustes** y toca **Seguridad**.

- **Estándar**: la configuración predeterminada de hoy. No cambia nada.
- **Prudente**: más estricta, para cuando quieres tener menos información en el móvil y conservar menos.

Un nivel es un punto de partida. Si cambias algún ajuste, el nivel pasa a ser **Personalizado**. Elige un nivel de nuevo para restablecerlos.

## Qué cambia Prudente para ti

- **Texto en las notificaciones** desactivado: una notificación dice «Nueva tarea» o «Lista», no lo que dice la tarea.
- **Ofrecer guardar inicios de sesión** desactivado. Los sitios en los que iniciaste sesión y que guardaste se mantienen hasta que toques **Olvidar todos los inicios de sesión guardados**.
- **Buscar contactos de trabajo**, **Ofrecer compartir aprendizajes** y **Compartir lo que se pregunta a la ayuda** desactivados.
- **Comprobar cuáles de mis contactos tienen una Machine** y **Dejar que me encuentren quienes tienen mi correo** desactivados.
- **Conservar los detalles de Hazlo** desactivado: se conservan durante 30 días, no hasta que los borres.
- **Qué pueden preguntar otras Machines a la mía** configurado como **Desactivado**: no se puede coordinar con otras Machines. Consulta [Amigos y la Network](friends.md#scheduling-with-other-machines).
- En una familia, se te pregunta antes de compartir tus horas disponibles u ocupadas. Con tus amistades, se rechaza el contexto de la reunión.

## El nivel de un Fleet de trabajo

El propietario del Fleet o un administrador lo elige en los ajustes del Fleet: en **Ajustes** › **Cuenta**, pulsa **Fleet**. Todo el mundo en el Fleet puede verlo. Cuando está en Prudente:

- Las respuestas a tus compañeros esperan tu visto bueno, no incluyen nombres y solo tratan sobre personas de tus cuentas de trabajo.
- Las presentaciones y los traspasos también esperan tu visto bueno.
- Graph del equipo comparte los correos de los clientes, sin sus archivos adjuntos.
- Las notificaciones de las tareas de trabajo no muestran el texto.
- No se buscan contactos de trabajo.
- Tu Machine no consulta tus contactos en la Network ni permite que te encuentren por correo, salvo que lo hayas activado tú.
- Todo el mundo vuelve a iniciar sesión cada 7 días.
- Un enlace de invitación solo funciona con el correo al que se envió.

Los miembros pueden elegir una configuración más estricta que la del Fleet, pero no menos estricta. Se conservan sus propias opciones y vuelven a aplicarse si el Fleet vuelve a Estándar.

## Lo mismo en ambos niveles

No se envía nada sin tu visto bueno: ves cada borrador y pulsas Enviar. Hazlo y los agentes de programación funcionan igual. Para iniciar sesión siempre hace falta un código de autenticación o una clave de acceso.
