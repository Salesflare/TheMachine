---
title: Informes de errores
area: security
summary: Cuando algo falla, tu Machine le indica al equipo de The Machine qué ha fallado y dónde en el código. Nunca envía tus mensajes, nombres ni direcciones.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 43c733744b51931a
---
## Qué se envía

Cuando algo falla en The Machine, tu Machine envía a nuestro equipo una nota breve y anónima sobre el error para que podamos solucionarlo antes de que alguien lo notifique. Está activado por defecto y necesita [The Machine Network](/network).

## Qué se envía

Solo esto, por cada tipo de error:

- el tipo de error, como `KeyError`, y, si el error se produce en el propio servicio de The Machine, el paso en el que ocurrió;
- si se produce al sincronizar o en una página de la app, el mensaje sin ningún dato específico: números, identificadores, texto entre comillas, direcciones de correo, enlaces, rutas de archivos, claves y cualquier palabra que pudiera ser un nombre. Si el error se produce en el propio servicio, no se envía ningún mensaje;
- dónde ocurrió en el código propio de The Machine, nunca en una carpeta de tu ordenador;
- la versión de la app, cuántas veces ocurrió y cuándo ocurrió por primera y última vez.

Por ejemplo: `IndexError.fault_event`, en `machine/faults.py:fault_event:246`, versión `05b17ee6ac79`, 1 vez.

## Qué no se envía nunca

El contenido de tus mensajes, tareas, borradores o chats. Nombres, direcciones de correo, números de teléfono, enlaces o contraseñas. De qué cuenta o persona se trataba.

## De dónde vienen los errores

- tareas en segundo plano: comprobaciones de mensajes nuevos, preparación de tareas, chats, conexiones y sincronizaciones;
- el panel, en tu navegador o en la app, incluidos los errores que te muestra;
- solicitudes del panel que fallan o agotan el tiempo de espera: cuál, nunca lo que enviaron;
- tareas de agentes de programación que fallan: solo la herramienta y el tipo de fallo;
- la prueba breve de tu IA cuando falla: el error de la IA, sin ningún dato específico.

Una comprobación que se detiene al alcanzar el límite de uso de tu plan de IA no es un error y no se envía: espera a que se restablezca el límite. Tampoco se envía una que falla porque tu IA ha cerrado sesión: **Te necesita** te pide que vuelvas a iniciar sesión.

Un conector que hayas añadido tú (tu propio archivo en `connectors/`) solo envía el nombre de su servicio y la etiqueta del error, como `notes` y `notes_http: HTTP unauthorized`, para que podamos ayudarte a solucionarlo. No envía nada más de su código. La tarjeta de conexión muestra el error completo.

Los errores repetidos se cuentan, pero no se vuelven a enviar. Se envía como máximo un lote cada 10 minutos. Los conservamos durante 30 días.

## Ritmo de envío

Las tareas en segundo plano esperan cuando se acerca el límite de tu plan de IA, para dejar espacio para tus propios chats (consulta [Tu modelo de IA](model.md)).

Si los informes de errores están activados, tu Machine también nos indica una vez al día con qué frecuencia ocurrió: por cada pausa, la hora, el límite alcanzado, cuánto duró y cuántas tareas esperaron. No indica en qué consistían las tareas.

## Desactivarlos

En **Ajustes**, **Seguridad**, desactiva **Enviar informes de errores**. No se registra ni se envía nada más, y se elimina lo que estuviera pendiente. Los errores seguirán apareciendo en tu propia Machine, que puede ofrecerte una solución.

Consulta [Seguridad y privacidad](security-and-privacy.md).
