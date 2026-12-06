---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine informa al equipo de The Machine de qué ha fallado y en qué parte del código. Nunca envía tus mensajes, nombres ni direcciones.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: cb79f8a995350fdb
---
## Qué son

Cuando algo falla en The Machine, tu Machine envía a nuestro equipo una nota breve y anónima sobre el error, para que podamos solucionarlo antes de que alguien lo reporte. Está activado de forma predeterminada y necesita [The Machine Network](/network).

## Qué se envía

Solo esto, por cada tipo de error:

- el tipo de error, como `KeyError`, y, si es un error del propio servicio de The Machine, el paso en el que se produjo;
- si se trata de un error de sincronización o de la página de la app, su mensaje con todos los datos concretos eliminados: números, identificadores, texto citado, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pudiera ser un nombre. Si el error es del propio servicio, no se envía ningún mensaje;
- dónde ocurrió en el código propio de The Machine, nunca en una carpeta de tu ordenador;
- la versión de la app, cuántas veces ocurrió y cuándo ocurrió por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué nunca se envía

El contenido de tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces o contraseñas. Ni la cuenta o la persona a la que se refería.

## De dónde vienen los errores

- tareas en segundo plano: comprobaciones de mensajes nuevos, preparación de tareas, chat, conexiones y sincronizaciones;
- el panel, en tu navegador o en la app, incluidos los errores que te muestra;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuál fue la solicitud, nunca lo que envió;
- tareas de agentes de programación que fallan: solo la herramienta y el tipo de fallo, como una sesión cerrada o un límite de uso, expresado con nuestras propias palabras;
- la breve prueba de tu IA cuando falla: el error de la IA, sin datos concretos.

Una comprobación que se detiene al alcanzar el límite de uso de tu plan de IA no es un error y no se envía: espera a que se restablezca el límite. Tampoco se considera error si una comprobación falla porque has cerrado sesión en tu IA: **Te necesita** te pide que vuelvas a iniciar sesión.

Cuando Signal, WhatsApp o Telegram deja de funcionar hasta que vuelves a vincularlo, se cuenta una sola vez, cuando se detiene, no en cada sincronización. La tarjeta de esa conexión en **Conexiones** te pide que vuelvas a vincularla.

Un conector que añadas tú (tu propio archivo en `connectors/`) solo envía el nombre de su servicio y la etiqueta del error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a solucionarlo. No envía nada más de su código. La tarjeta de conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Como máximo, se envía un lote cada 10 minutos. Los conservamos durante 30 días.

## Frecuencia

Las tareas en segundo plano esperan cuando los límites de tu plan de IA están a punto de agotarse, para dejar margen para tus propios chats (consulta [Tu modelo de IA](model.md)).

Si los informes de errores están activados, tu Machine también nos indica una vez al día con qué frecuencia ocurrió: por cada pausa, la hora, el límite alcanzado, cuánto duró y cuántas tareas quedaron en espera. No indica qué tareas eran.

## Desactivarlos

En **Ajustes**, ve a **Seguridad** y desactiva **Enviar informes de errores**. No se registra ni se envía nada más, y se elimina lo que estaba pendiente. Los errores siguen apareciendo en tu Machine, que puede ofrecerte una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
