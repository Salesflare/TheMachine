---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine le cuenta al equipo de The Machine qué ha fallado y en qué parte del código. Nunca envía tus mensajes, nombres ni direcciones.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 8b0d806689c08c28
---
## Qué son

Cuando algo falla en The Machine, tu Machine envía a nuestro equipo una nota breve y anónima sobre el error para que podamos solucionarlo antes de que alguien lo notifique. Esta opción está activada de forma predeterminada y necesita [The Machine Network](/network).

## Qué se envía

Solo esto, según el tipo de error:

- el tipo de error, como `KeyError`, y, si el error se produce en el propio servicio de The Machine, el paso que lo ha provocado;
- si se trata de una sincronización o de una página de la app, el mensaje del error sin datos específicos: números, identificadores, texto entre comillas, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pueda ser un nombre. Los errores del propio servicio no incluyen ningún mensaje;
- en qué parte del código de The Machine se ha producido, nunca una carpeta de tu ordenador;
- la versión de la app, cuántas veces ha ocurrido y cuándo ocurrió por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué nunca se envía

El contenido de tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces o contraseñas. Ni la cuenta ni la persona a la que se refería.

## De dónde vienen los errores

- tareas en segundo plano: comprobaciones de mensajes nuevos, preparación de tareas, chats, conexiones y sincronizaciones;
- el panel, en el navegador o en la app, incluidos los errores que te muestra;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuál ha fallado, nunca qué datos ha enviado;
- trabajos del agente de programación que fallan: solo la herramienta y el tipo de fallo, como que se haya cerrado la sesión o se haya alcanzado el límite de uso, explicado con nuestras propias palabras;
- la breve prueba de tu IA cuando falla: el error de la IA, sin datos específicos;
- la actualización nocturna en tu propio ordenador cuando falla o se queda atrás: solo el paso o el motivo.

Si una comprobación se detiene al alcanzar el límite de uso de tu plan de IA, no es un error y no se envía: espera a que se restablezca el límite. Tampoco se envía si falla porque has cerrado sesión en tu IA: **Te necesita** te pide que vuelvas a iniciar sesión. Si falla porque tu proveedor ha rechazado tu propia clave de API o porque tu cuenta se ha quedado sin crédito, tampoco se envía: **Te necesita** te indica qué debes solucionar.

Si Signal, WhatsApp o Telegram deja de funcionar hasta que vuelvas a vincularlo, se cuenta una sola vez cuando se detiene, no en cada sincronización. La tarjeta correspondiente en **Conexiones** te pide que vuelvas a vincularlo.

Si añades un conector por tu cuenta (un archivo tuyo en `connectors/`), solo se envían el nombre del servicio y la etiqueta del error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a solucionarlo. No se envía nada más de su código. La tarjeta de la conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Se envía como máximo un lote cada 10 minutos. Los conservamos durante 30 días.

## Ritmo

Las tareas en segundo plano se pausan cuando quedan pocos usos de los límites de tu plan de IA, para dejar espacio a tus propios chats (consulta [Tu modelo de IA](model.md)).

Mientras se envían informes de errores, tu Machine también nos indica una vez al día con qué frecuencia ha ocurrido: por cada pausa, la hora, qué límite se alcanzó, cuánto duró y cuántas tareas quedaron en espera. No indica cuáles eran esas tareas.

## Desactivarlos

En **Ajustes**, **Seguridad**, desactiva **Ayudar a mejorar The Machine**. También se dejan de enviar los [aprendizajes, votos](share-learnings.md) y los temas de la ayuda. No se registra ni se envía nada más, y se elimina lo que estuviera pendiente. Los errores siguen apareciendo en tu Machine, que puede ofrecer una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
