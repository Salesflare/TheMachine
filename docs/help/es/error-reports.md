---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine le cuenta al equipo de The Machine qué ha fallado y en qué parte del código. Nunca comparte tus mensajes, nombres ni direcciones.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: da0ef0291f378c40
---
## Qué es

Cuando algo falla en The Machine, tu Machine envía al equipo una nota breve y anónima sobre el error para que podamos solucionarlo antes de que alguien lo reporte. Está activado de forma predeterminada y necesita [The Machine Network](/network).

## Qué se envía

Solo esto, según el tipo de error:

- el tipo de error, como `KeyError`, y, si el error se produce en el propio servicio de The Machine, el paso en el que ha ocurrido;
- si se trata de una sincronización o de la página de la app, el mensaje sin los datos específicos: números, identificadores, texto entre comillas, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pueda ser un nombre. Si el error se produce en el propio servicio, no se envía ningún mensaje;
- en qué parte del código de The Machine ha ocurrido, nunca en una carpeta de tu ordenador;
- la versión de la app, cuántas veces ha ocurrido y cuándo ocurrió por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué no se envía nunca

El contenido de tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces ni contraseñas. Tampoco a qué cuenta o persona se refería.

## De dónde vienen los errores

- tareas en segundo plano: comprobaciones de mensajes nuevos, preparación de tareas, chat, conexiones y sincronizaciones;
- el panel, en tu navegador o en la app, incluidos los errores que te haya mostrado;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuál ha fallado, nunca lo que ha enviado;
- tareas de agentes de programación que fallan: solo la herramienta y el tipo de error, como una sesión cerrada o un límite de uso, expresado con nuestras propias palabras;
- la prueba rápida de tu IA cuando falla: el error de la IA, sin los datos específicos;
- la actualización nocturna en tu propio ordenador cuando falla o se retrasa: solo el paso o el motivo.

Si una comprobación se detiene porque se ha alcanzado el límite de uso de tu plan de IA, no es un error y no se envía: espera a que se restablezca el límite. Tampoco se envía si falla porque tu IA ha cerrado la sesión: **Te necesita** te pide que vuelvas a iniciar sesión.

Si Signal, WhatsApp o Telegram deja de funcionar hasta que vuelvas a vincularlo, se cuenta una sola vez cuando se detiene, no en cada sincronización. La tarjeta correspondiente en **Conexiones** te pide que vuelvas a vincularlo.

Si añades un conector propio, es decir, un archivo tuyo en `connectors/`, solo se envían el nombre del servicio y la etiqueta del error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a solucionarlo. No se envía nada más de su código. La tarjeta de conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Se envía como máximo un lote cada 10 minutos. Los conservamos durante 30 días.

## Ritmo de trabajo

El trabajo en segundo plano se pausa cuando se acerca el límite de tu plan de IA, para dejar espacio a tus propios chats (consulta [Tu modelo de IA](model.md)).

Si los informes de errores están activados, tu Machine también nos indica una vez al día cuántas veces ha ocurrido: por cada pausa, la hora, qué límite se ha alcanzado, cuánto ha durado y cuántas tareas han quedado esperando. No indica qué tareas eran.

## Desactivarlos

En **Ajustes**, **Seguridad**, desactiva **Enviar informes de errores**. No se registra ni se envía nada más y se elimina lo que estuviera pendiente. Los errores siguen apareciendo en tu Machine, que puede ofrecer una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
