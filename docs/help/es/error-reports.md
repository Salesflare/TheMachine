---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine le cuenta al equipo de The Machine qué ha fallado y en qué parte del código. Nunca comparte tus mensajes, nombres ni direcciones.
covers: error-reports
code: error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 7a625ebd267ef0ac
---
## Qué es

Cuando algo falla en The Machine, tu Machine envía a nuestro equipo una nota breve y anónima sobre el error para que podamos arreglarlo antes de que alguien lo notifique. Está activado de forma predeterminada y necesita [The Machine Network](/network).

## Qué se envía

Solo esto, según el tipo de error:

- el tipo de error, como `KeyError`, y, si se trata de un error en el propio servicio de The Machine, el paso en el que se produjo;
- si se trata de una sincronización o de una página de la app, el mensaje del error sin datos específicos: números, identificadores, texto citado, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pudiera ser un nombre. Si el error se produce en el propio servicio, no se envía ningún mensaje;
- en qué parte del código de The Machine se produjo, nunca una carpeta de tu ordenador;
- la versión de la app, cuántas veces ocurrió y cuándo ocurrió por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué no se envía nunca

El contenido de tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces ni contraseñas. Tampoco a qué cuenta o persona se refería.

## De dónde vienen los errores

- tareas en segundo plano: comprobaciones de mensajes nuevos, preparación de tareas, chat, conexiones y sincronizaciones;
- el panel, en tu navegador o en la app, incluidos los errores que te haya mostrado;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuáles son, nunca lo que enviaban;
- trabajos del agente de programación que fallan: solo la herramienta y el tipo de fallo, como una sesión cerrada o un límite de uso, expresado con nuestras propias palabras;
- la prueba breve de tu IA cuando falla: el error de la IA, sin datos específicos;
- la actualización nocturna en tu propio ordenador cuando falla o se queda atrás: solo el paso o el motivo.

Una comprobación que se detiene al alcanzar el límite de uso de tu plan de IA no es un error y no se envía: espera a que se restablezca el límite. Tampoco se envía una comprobación que falla porque has cerrado la sesión de tu IA: **Te necesita** te pide que vuelvas a iniciar sesión. Ni una que falla porque tu proveedor rechaza tu propia clave de API o porque la cuenta se ha quedado sin créditos: **Te necesita** te indica qué tienes que solucionar.

Si Signal, WhatsApp o Telegram se detiene hasta que vuelvas a vincularlo, se cuenta una sola vez, cuando se detiene, no en cada sincronización. La tarjeta correspondiente en **Conexiones** te pide que vuelvas a vincularlo.

Un conector que hayas añadido tú (tu propio archivo en `connectors/`) solo envía el nombre de su servicio y la etiqueta del error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a solucionarlo. No envía nada más de su código. La tarjeta de la conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Se envía como máximo un lote cada 10 minutos. Los conservamos durante 30 días.

## Ritmo

Las tareas en segundo plano esperan cuando se acerca el límite de tu plan de IA, para dejar espacio a tus propios chats (consulta [Tu modelo de IA](model.md)).

Si los informes de errores están activados, tu Machine también nos indica una vez al día con qué frecuencia ha ocurrido: por cada pausa, la hora, el límite alcanzado, cuánto ha durado y cuántas tareas han esperado. No indica de qué eran esas tareas.

## Desactivarlo

En **Ajustes**, **Seguridad**, desactiva **Enviar informes de errores**. No se registra ni se envía nada más, y se elimina lo que estuviera pendiente. Los errores siguen apareciendo en tu Machine, que puede ofrecerte una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
