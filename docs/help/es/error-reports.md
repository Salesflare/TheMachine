---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine le cuenta al equipo de The Machine qué ha fallado y dónde en el código. Nunca comparte tus mensajes, nombres ni direcciones.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: e0deabf5ef852e6f
---
## Qué son

Cuando algo falla en The Machine, tu Machine envía a nuestro equipo una nota breve y anónima sobre el error para que podamos corregirlo antes de que alguien lo reporte. Está activado de forma predeterminada y necesita [The Machine Network](/network).

## Qué se envía

Solo esto, según el tipo de error:

- el tipo de error, como `KeyError`, y, si el error se produce en el propio servicio de The Machine, el paso que lo encontró;
- si se trata de una sincronización o de una página de la app, el mensaje del error sin ningún dato concreto: números, identificadores, texto entre comillas, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pueda ser un nombre. Si el error se produce en el propio servicio, no se envía ningún mensaje;
- dónde ocurrió en el código propio de The Machine, nunca en una carpeta de tu ordenador;
- la versión de la app, cuántas veces ocurrió y cuándo ocurrió por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué no se envía nunca

Lo que dicen tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces o contraseñas. Ni a qué cuenta o persona se refería.

## De dónde vienen los errores

- trabajo en segundo plano: comprobaciones de mensajes nuevos, preparación de tareas, chat, conexiones y sincronizaciones;
- el panel, en el navegador o en la app, incluidos los errores que te muestra;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuál fue, nunca lo que enviaron;
- tareas fallidas de agentes de programación: solo la herramienta y el tipo de fallo, como que se haya cerrado la sesión o se haya alcanzado el límite de uso, con nuestras propias palabras;
- la breve prueba de tu IA cuando falla: el error de la IA, sin ningún dato concreto;
- la actualización nocturna en tu propio ordenador cuando falla o se retrasa: solo el paso o el motivo.

Una comprobación que se detiene al alcanzar el límite de uso de tu plan de IA no es un error y no se envía: espera a que se restablezca el límite. Tampoco se envía una comprobación que falla porque has cerrado sesión en tu IA: **Te necesita** te pide que vuelvas a iniciar sesión. Lo mismo ocurre si tu proveedor rechaza tu propia clave de API o si tu cuenta se queda sin créditos: **Te necesita** te indica qué tienes que solucionar.

Si Signal, WhatsApp o Telegram deja de funcionar hasta que vuelvas a vincularlo, se cuenta una sola vez cuando deja de funcionar, no en cada sincronización. La tarjeta correspondiente en **Conexiones** te pide que vuelvas a vincularlo.

Un conector que hayas añadido tú (tu propio archivo en `connectors/`) solo envía el nombre de su servicio y la etiqueta de su error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a corregirlo. No envía nada más de su código. La tarjeta de la conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Se envía como máximo un lote cada 10 minutos. Los conservamos durante 30 días.

## Límites de actividad

El trabajo en segundo plano espera cuando se están agotando los límites de tu plan de IA, para dejar espacio a tus propios chats (consulta [Tu modelo de IA](model.md)).

Si los informes de errores están activados, tu Machine también nos indica una vez al día con qué frecuencia ocurre: por cada pausa, la hora, el límite correspondiente, cuánto duró y cuántas tareas quedaron en espera. No nos dice en qué consistían las tareas.

## Desactivarlos

En **Ajustes**, **Seguridad**, desactiva **Enviar informes de errores**. No se registrará ni se enviará nada más, y se borrarán los informes que estuvieran pendientes. Los errores seguirán apareciendo en tu propia Machine, que puede ofrecerte una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
