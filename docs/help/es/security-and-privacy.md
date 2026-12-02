---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado cifrado y nada se envía sin tu visto bueno. La versión breve, con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 22b1bb1dad73d878
---
## En resumen

- Tu Machine: si está alojada, funciona en la nube de la UE, solo para ti y nunca se comparte. También puedes usarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de asistencia no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y prepara borradores, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no tenemos IA propia. Tu proveedor trabaja con tu cuenta y según sus condiciones.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, se comparten algunos consejos generales, nada personal, y se revisan antes de enviarlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se comparte el tipo de error y el lugar del código donde se produce. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho, como tareas abiertas o correos enviados, nunca su contenido, y el tiempo que tarda en abrirse tu panel, solo los tiempos de carga, tanto en móvil como en ordenador y en la app o el navegador.
- Llévate tus datos o elimínalos: exporta todo desde **Ajustes** › **General**, o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores de Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando eliminas tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de una copia se cifran una vez más con una segunda clave que también guardamos, sellada y fuera de la copia de seguridad.

Si también quieres guardar una clave propia, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y se muestra una sola vez, así que nunca la vemos. A partir de esa noche, te permite abrir la copia de seguridad y sus mensajes sin nosotros.

Al restaurar una Machine alojada, también se mantienen eliminados los datos que borraste o desactivaste después de la copia de seguridad. Tu Machine guarda un breve registro, sin contenido, junto a las copias de seguridad, y la restauración lo aplica antes de iniciar tu Machine.

Ese registro no incluye los últimos 30 minutos antes de que se perdiera un servidor, una restauración restringida, que el equipo de asistencia puede elegir cuando no es posible usar todo el registro, ni las conexiones eliminadas después de un cambio de clave.

Las copias son una red de seguridad, así que guarda una copia propia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

Si usas tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o servidor que elijas. Nosotros no guardamos ninguna copia. La clave de recuperación se muestra una sola vez: imprímela o guárdala en otro lugar, fuera de este ordenador. Sin ella, no se puede abrir la copia de seguridad.

Una restauración nunca recupera lo que hayas eliminado o desactivado después de la copia de seguridad. Si no puede determinar qué ha cambiado desde entonces, se detiene, explica el motivo y no cambia nada. Si falla o se detiene a mitad del proceso, revierte todos los cambios que haya aplicado. Si se produce un fallo o un corte de luz, la restauración te lo indica: aparta la carpeta de datos y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplica todo lo que aún se puede considerar fiable, pero es posible que vuelvan algunos elementos que hayas eliminado desde entonces. Por eso, las IA conectadas se desactivan, los seguimientos y los aprendizajes quedan pendientes hasta que los revises, y **Siempre** en un Fleet te pregunta primero; los datos breves pasan a **Nunca**.

También se desactiva todo lo que se comparte en tu nombre: compartir Graph del equipo, la Network, el trabajo en el segundo cerebro, lo que pueden preguntar otras Machines, buscar contactos de trabajo y compartir lo que se pregunta a Ayuda. No se elimina nada y Hazlo se mantiene como lo configuraste. Lo que se ha conservado o desactivado aparece en **Copia de seguridad**, con su nombre: **Mantener** o **Devolver** cada elemento.

También puedes exportar **Todo** con una frase de contraseña: guarda el archivo en otro disco e impórtalo para restaurarlo. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los valores predeterminados actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede configurar el Fleet como Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para abrir un panel alojado, necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de autenticación.

## Conexiones

El artículo de cada conexión explica qué lee y qué puede enviar. Puedes desconectarlas en cualquier momento. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. Solo se envía al equipo de The Machine el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñada, qué puede y qué no puede ver nuestro equipo y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
