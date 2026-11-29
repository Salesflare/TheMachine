---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado cifrado y nada se envía sin tu visto bueno. La versión breve, con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: d9b5b42e4b951fdb
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE solo para ti, nunca se comparte. También puedes ejecutarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de asistencia no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y redacta, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no tenemos IA propia. Tu proveedor trabaja con tu cuenta y según sus condiciones.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, compartimos algunos consejos generales, nada personal, que revisamos antes de enviarlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se incluye el tipo de error y dónde se produjo en el código. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: el recuento diario de lo que has hecho, como tareas abiertas o correos enviados, nunca su contenido, y cuánto tarda en abrirse tu panel (solo los tiempos de carga, desde el móvil o el ordenador, en la app o el navegador).
- Llévate tus datos o bórralos: exporta todo desde **Ajustes** › **General**, o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe de tu Machine alojada o sus registros. Los propietarios y administradores de un Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada crea una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando borras tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que haya fallado: guardamos la clave por separado de las copias de seguridad. Los mensajes de una copia se cifran una vez más con una segunda clave que también guardamos sellada y que nunca se incluye en la copia.

Si también quieres tener tu propia clave, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y se muestra una sola vez, así que nunca la vemos. A partir de esa noche, te permite abrir la copia de seguridad y sus mensajes sin nosotros.

Las copias son una red de seguridad, así que guarda una copia propia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o en un servidor que elijas. Nosotros no tenemos ninguna copia. La clave de recuperación se muestra una sola vez: imprímela o guárdala en otro sitio, fuera de este ordenador. Sin ella, no se puede abrir la copia de seguridad.

También puedes exportar **Todo** con una frase de contraseña: guarda el archivo en otro disco e impórtalo para restaurar tus datos. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene la configuración predeterminada actual. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede poner el Fleet en modo **Prudente**. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para abrir el panel de una Machine alojada, necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de una aplicación de autenticación.

## Conexiones

En el artículo de cada conexión se explica qué lee y qué puede enviar. Puedes desconectarlas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. El equipo de The Machine solo recibe el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está creada, qué puede y qué no puede ver nuestro equipo y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
