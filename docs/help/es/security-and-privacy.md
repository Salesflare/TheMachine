---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado cifrado y nada se envía sin tu visto bueno. La versión breve, con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 10533321a0215d3b
---
## En resumen

- Tu propia Machine: si está alojada, se ejecuta en la nube de la UE, solo para ti y nunca se comparte. O puedes ejecutarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de asistencia no pueden abrirlos.
- Nada se envía sin tu visto bueno: lee y redacta borradores; tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no tenemos IA propia. Tu proveedor trabaja con tu cuenta y según sus condiciones.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, algunas sugerencias generales, nada personal, que se revisan antes de enviarse. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se indica el tipo de error y dónde se produjo en el código. Nunca incluyen tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho (por ejemplo, tareas abiertas o correos enviados), nunca su contenido, y el tiempo que tarda en abrirse tu panel (solo tiempos de carga, en móvil u ordenador, con la app o el navegador).
- Llévate tus datos o elimínalos: exporta todo desde **Ajustes** › **General**, o elimina tu Machine y sus copias de seguridad con un botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores del Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada crea una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando se elimina tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de una copia se cifran una vez más con una segunda clave que también guardamos, sellada y que nunca está en la copia de seguridad.

Si también quieres tener una clave propia, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y se muestra una sola vez, así que nunca la vemos. A partir de esa noche, te permite abrir la copia de seguridad y sus mensajes sin nosotros.

Al restaurar una Machine alojada también se mantienen eliminados los datos que eliminaste o desactivaste después de la copia de seguridad. Tu Machine guarda un breve registro, sin contenido, junto a las copias de seguridad, y la restauración lo aplica antes de que se inicie tu Machine.

Ese registro no incluye los últimos 30 minutos antes de que se pierda un servidor, una restauración restringida (que elige el equipo de asistencia cuando no se puede usar todo el registro) ni las conexiones eliminadas después de un cambio de clave.

Las copias son una red de seguridad, así que guarda tu propia copia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o servidor que elijas, y nosotros no tenemos ninguna copia. La clave de recuperación se muestra una sola vez: imprímela o guárdala en otro lugar que no sea este ordenador. Sin ella, no se puede abrir la copia de seguridad.

Una restauración nunca recupera lo que eliminaste o desactivaste después de la copia de seguridad. Si no puede saber qué ha cambiado desde entonces, se detiene, explica el motivo y no cambia nada. Si falla o se interrumpe a mitad del proceso, deshace todo lo que había aplicado. Si se produce un fallo o un corte de luz, la restauración te lo indica: aparta la carpeta de datos y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplica todo lo que todavía se pueda verificar, pero puede que reaparezcan algunos datos que hayas eliminado desde entonces. Por eso, las IA conectadas quedan desactivadas, las acciones de seguimiento y los aprendizajes quedan pendientes y **Siempre** en un Fleet te pregunta primero (los datos breves pasan a **Nunca**).

También se desactiva lo que compartes: compartir en Team Graph, la Network, el trabajo en el segundo cerebro, lo que pueden pedir otras Machines, buscar contactos de trabajo y compartir lo que se pregunta a Ayuda. No se elimina nada y Hazlo se mantiene como lo configuraste. En **Copia de seguridad** se indica por nombre qué se ha conservado o desactivado: **Mantener** o **Devolver** cada elemento.

También puedes exportar **Todo** con una frase de contraseña: guarda la exportación en otro disco e impórtala para restaurar. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los valores predeterminados actuales. **Prudente** no muestra texto en las notificaciones, no guarda inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede configurar el Fleet como Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para abrir un panel alojado, necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de autenticación.

¿Tienes un dispositivo nuevo y la clave de acceso está en tu móvil? Pulsa **Usar tu clave de acceso**, elige tu móvil en la ventana que se abre y escanea el código. Después, puedes añadir una clave de acceso para el nuevo dispositivo.

¿No tienes el móvil contigo? Abre **¿No tienes el móvil contigo? Recibe un enlace por correo** y pulsa **Enviarme un enlace por correo**. Abre el enlace en el nuevo dispositivo para añadir allí una clave de acceso. Solo se puede usar una vez, durante 15 minutos, y únicamente después de iniciar sesión con Google o Microsoft en ese dispositivo. Puedes recibir como máximo 3 por hora y se envía un correo cada vez que se añade una clave de acceso de esta manera.

## Conexiones

El artículo de cada conexión indica qué datos lee y qué puede enviar. Puedes desconectar cualquiera de ellas cuando quieras: consulta [Conexiones](connections.md).

## Ayuda

Ayuda se ejecuta en tu propia Machine y no puede ver tus datos. Solo se envía al equipo de The Machine el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñada, qué puede y qué no puede ver nuestro personal y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
