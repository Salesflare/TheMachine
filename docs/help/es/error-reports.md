---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine le cuenta al equipo de The Machine qué ha fallado y dónde en el código. Nunca comparte tus mensajes, nombres ni direcciones.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 14aa05877f25473b
---
## Qué son

Cuando algo falla en The Machine, tu Machine envía al equipo una breve nota anónima sobre el error para que podamos solucionarlo antes de que alguien lo informe. Esta opción está activada de forma predeterminada y necesita [The Machine Network](/network).

## Qué se envía

Solo estos datos, según el tipo de error:

- el tipo de error, como `KeyError`, y, si se trata de un error del propio servicio de The Machine, el paso que ha fallado;
- si se trata de una sincronización o de una página de la app, el mensaje, sin datos específicos: números, identificadores, texto entrecomillado, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pueda ser un nombre. Si el error se produce en el propio servicio, no se envía ningún mensaje;
- dónde ha ocurrido en el código propio de The Machine, nunca en una carpeta de tu ordenador;
- la versión de la app, cuántas veces ha ocurrido y cuándo ha ocurrido por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué no se envía nunca

El contenido de tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces o contraseñas. Ni la cuenta ni la persona de la que se trataba.

## De dónde vienen los errores

- tareas en segundo plano: comprobar si hay mensajes nuevos, preparar tareas, chats, conexiones y sincronizaciones;
- el panel, en el navegador o en la app, incluidos los errores que te muestra;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuál ha fallado, nunca lo que ha enviado;
- tareas del agente de programación que fallan: solo la herramienta y el tipo de error;
- la breve prueba de tu IA cuando falla: el error de la IA, sin datos específicos.

Una comprobación que se detiene al alcanzar el límite de uso de tu plan de IA no es un error y no se envía: espera hasta que se restablezca el límite. Tampoco se envía si falla porque has cerrado sesión en tu IA: **Te necesita** te pide que vuelvas a iniciar sesión.

Si Signal, WhatsApp o Telegram deja de funcionar hasta que vuelvas a vincularlo, solo se cuenta una vez, cuando deja de funcionar, no en cada sincronización. La tarjeta correspondiente en **Conexiones** te pide que lo vuelvas a vincular.

Un conector que hayas añadido tú (tu propio archivo en `connectors/`) solo envía el nombre del servicio y la etiqueta del error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a solucionarlo. No envía nada más de su código. La tarjeta de conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Se envía como máximo un lote cada 10 minutos. Los conservamos durante 30 días.

## Ritmo

Las tareas en segundo plano se pausan cuando se están agotando los límites de tu plan de IA, para dejar margen para tus propios chats (consulta [Tu modelo de IA](model.md)).

Si tienes activados los informes de errores, tu Machine también nos indica una vez al día con qué frecuencia ha ocurrido: por cada pausa, la hora, qué límite se ha alcanzado, cuánto ha durado y cuántas tareas han quedado en espera. No nos dice de qué tareas se trata.

## Desactivarlos

En **Ajustes**, **Seguridad**, desactiva **Enviar informes de errores**. No se registra ni se envía nada más, y se elimina lo que estaba pendiente. Los errores siguen apareciendo en tu Machine, que puede ofrecerte una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
