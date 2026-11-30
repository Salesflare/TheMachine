---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado cifrado y nada se envía sin tu visto bueno. Un resumen breve con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 05bbc8a2f16d036d
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE, solo para ti y sin compartirla con nadie. También puedes usarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de soporte no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y prepara borradores, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no tenemos una IA propia. Tu proveedor trabaja con tu cuenta y según sus condiciones.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando compartimos algunos consejos generales, nada personal, y los revisamos antes de enviarlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se registra el tipo de error y dónde se ha producido en el código. Nunca se incluyen tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho, como tareas abiertas o correos enviados, nunca su contenido, y de cuánto tarda en abrirse el panel, solo el tiempo de carga, tanto en el móvil como en el ordenador, en la app o en el navegador.
- Llévate tus datos o elimínalos: exporta todo desde **Ajustes** › **General**, o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores del Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada crea una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando borras tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de una copia también se cifran con una segunda clave que guardamos nosotros, protegida y que nunca se incluye en la copia.

Si quieres tener tu propia clave, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y solo se muestra una vez, así que nunca la vemos. A partir de esa noche, permite abrir la copia y sus mensajes sin nosotros.

Las copias son una red de seguridad, así que guarda tu propia copia de todo lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o servidor que elijas. Nosotros no guardamos ninguna copia. La clave de recuperación se muestra una sola vez: imprímela o guárdala en otro lugar, fuera de este ordenador. Sin ella, no podrás abrir la copia.

Al restaurar, no se vuelven a activar las opciones que desactivaste después de la copia de seguridad. En **Copia de seguridad** verás, por nombre, las opciones que se conservaron tal como estaban en la copia: elige **Mantener** o **Devolver** para cada una.

También puedes exportar **Todo** con una frase de contraseña: guárdalo en otro disco e impórtalo para restaurarlo. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene las opciones predeterminadas actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos información. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede poner el Fleet en modo Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para acceder al panel de una Machine alojada necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de una app de autenticación.

## Conexiones

El artículo de cada conexión explica qué información lee y qué puede enviar. Puedes desconectarlas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. Al equipo de The Machine solo se le envía el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñada, qué puede y qué no puede ver nuestro personal y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
