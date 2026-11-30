---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, correo almacenado cifrado y nada se envía sin tu visto bueno. Resumen breve con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6698377d777a5338
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE, solo para ti y nunca se comparte. También puedes usarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de soporte no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y redacta, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no tenemos IA propia. Tu proveedor trabaja con tu cuenta y según sus condiciones.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, unos pocos consejos generales, nada personal, que se revisan antes de compartirlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se envían el tipo de error y el lugar del código donde ocurre. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho, como tareas abiertas o correos enviados, nunca su contenido, y de cuánto tarda en abrirse el panel, solo los tiempos de carga, por móvil u ordenador, app o navegador.
- Llévate tus datos o bórralos: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores del Fleet lo ven en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las últimas 7 copias diarias, 4 semanales y 3 mensuales, es decir, unos 3 meses. Se eliminan cuando se borra tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de una copia se cifran una vez más con una segunda clave que también guardamos, sellada y que nunca está en la copia de seguridad.

Si también quieres tener tu propia clave, usa **Crear una clave de recuperación**, en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se genera en tu Machine y solo se muestra una vez, así que nunca la vemos. A partir de esa noche, permite abrir la copia de seguridad y sus mensajes sin nosotros.

Son una red de seguridad, así que guarda tu propia copia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche, se envía una copia cifrada a otro disco o a un servidor que elijas, y nosotros no guardamos ninguna copia. La clave de recuperación se muestra una sola vez: imprímela o guárdala fuera de este ordenador. Sin ella, no se puede abrir la copia de seguridad.

Al restaurar, no se vuelve a activar nada que estuviera desactivado después de la copia de seguridad. Si no se puede saber qué ha cambiado desde entonces, las IA conectadas se desactivan, los seguimientos y los aprendizajes quedan pendientes, y el ajuste **Siempre** de un Fleet te pregunta primero (los datos breves pasan a **Nunca**).

También se desactiva lo que se comparte en tu nombre: compartir Team Graph, la Network, Trabajo en el segundo cerebro, lo que pueden preguntar otras Machine, buscar contactos de trabajo y compartir lo que se pregunta en Ayuda. No se elimina nada y Hazlo se queda como lo habías configurado. Lo que se haya mantenido o desactivado aparece por nombre en **Copia de seguridad**, como **Mantener** o **Devolver**.

También puedes exportar **Todo** con una frase de contraseña: guárdalo en otro disco e impórtalo para restaurarlo. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene la configuración predeterminada actual. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede poner el Fleet en modo Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para acceder a un panel alojado, necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de autenticación.

## Conexiones

El artículo de cada conexión explica qué lee y qué puede enviar. Puedes desconectar cualquiera de ellas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. Solo se envía al equipo de The Machine el tema de cada pregunta, nunca tus palabras. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñado el sistema, qué puede y qué no puede ver nuestro personal y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
