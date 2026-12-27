---
title: Seguridad y privacidad
area: security
summary: Tu propia Machine privada, el correo guardado cifrado y nada se envía sin tu visto bueno. Un resumen breve con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 27660a1192017cc5
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE, solo para ti y nunca se comparte. O puedes usarla en tu propio ordenador.
- No leemos tu correo: los mensajes se guardan cifrados y nuestras herramientas de asistencia no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y redacta, y tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no entrenamos modelos de IA. Tu proveedor funciona con tu cuenta y según sus condiciones. Si eliges IA incluida, funciona en Microsoft Azure OpenAI. Las solicitudes también pueden procesarse fuera de la UE.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, algunos consejos generales, nada personal, que se revisan antes de enviarse. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se envían el tipo de error y el lugar del código donde ocurre. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho, como las tareas que has abierto o los correos que has enviado, nunca su contenido; la hora en que usaste The Machine por última vez y atendiste una tarea por última vez; cuánto tarda en abrirse el panel, solo los tiempos de carga, en móvil u ordenador, app o navegador; y cuánto tarda el trabajo propio de tu Machine, unos pocos datos al día sobre la frecuencia y la duración, y solo una estimación de si gestiona pocos o muchos mensajes.
- Llévatelo contigo o elimínalo: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores del Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se guarda en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando borras tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de cada copia se cifran de nuevo con una segunda clave que también guardamos, sellada, y que nunca se incluye en la copia.

Si también quieres tener tu propia clave, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y solo se muestra una vez, así que nunca la vemos. A partir de esa noche, te permite abrir la copia de seguridad y sus mensajes sin nosotros.

Al restaurar una Machine alojada, también se mantiene eliminado o desactivado todo lo que borraste o desactivaste después de la copia de seguridad. Tu Machine guarda un breve registro, sin contenido, junto a las copias, y la restauración lo aplica antes de iniciar tu Machine.

Ese registro no incluye los últimos 30 minutos antes de que se perdiera un servidor, una restauración limitada, que el equipo de asistencia puede elegir si no se puede usar el registro por completo, ni las conexiones eliminadas después de un cambio de clave.

Las copias de seguridad son una red de seguridad, así que guarda una copia propia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Trasladar a otro ordenador](moving.md).

Si usas tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se envía una copia cifrada a otro disco o servidor que elijas, y nosotros no guardamos ninguna copia. La clave de recuperación se muestra una sola vez: imprímela o guárdala fuera de este ordenador. Sin ella, no se puede abrir la copia de seguridad.

Si una copia nocturna falla, por ejemplo, porque el disco está desconectado, se vuelve a intentar unas horas más tarde. Si pasan tres días sin una copia de seguridad, recibirás una tarea llamada **Hay que revisar la copia de seguridad**, con el motivo.

Las nuevas claves de recuperación tienen 14 grupos de cuatro caracteres. Las claves existentes de nueve grupos siguen funcionando.

Una restauración nunca recupera lo que borraste o desactivaste después de la copia de seguridad. Si no puede saber qué cambió después de la copia, se detiene, explica el motivo y no cambia nada. Si falla o se detiene a mitad del proceso, revierte todo lo que había aplicado. Después de un fallo o un corte de electricidad, la restauración te lo indica: aparta la carpeta de datos y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplica todo lo que aún se pueda considerar fiable, pero puede que vuelvan algunas cosas que borraste desde entonces. Por eso, las IA conectadas se desactivan, las tareas de seguimiento y los aprendizajes quedan pendientes, y un Fleet te pide confirmación antes de aplicar **Siempre**; los datos breves pasan a **Nunca**.

También se desactiva lo que se comparte en tu nombre: compartir en Graph del equipo, la Network, Trabajo en el segundo cerebro, lo que pueden preguntar otras Machines, buscar contactos de trabajo y compartir lo que se pregunta a Ayuda. No se elimina nada y Hazlo se mantiene tal como lo configuraste. En **Copia de seguridad** se muestra por nombre lo que se conservó o se desactivó: **Mantener** o **Devolver** cada elemento.

También puedes exportar **Todo** con una frase de contraseña, guardarlo en otro disco e importarlo para restaurar. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los valores predeterminados actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede poner el Fleet en modo Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para abrir un panel alojado necesitas una clave de acceso, o iniciar sesión con Google o Microsoft y usar un código de autenticación.

¿Tienes un dispositivo nuevo y la clave de acceso está en tu móvil? Pulsa **Usar tu clave de acceso**, elige tu móvil en la ventana que se abre y escanea el código. Después podrás añadir una clave de acceso para el nuevo dispositivo.

¿No tienes el móvil contigo? Abre **¿No tienes el móvil contigo? Recibe un enlace por correo** y pulsa **Enviarme un enlace por correo**. Abre el enlace en el nuevo dispositivo para añadir allí una clave de acceso. Solo funciona una vez, durante 15 minutos y después de iniciar sesión con Google o Microsoft en ese dispositivo. Puedes recibir un máximo de 3 por hora y te enviaremos un correo cada vez que añadas una clave de acceso de esta forma.

¿Has perdido la app de autenticación? Inicia sesión con Google o Microsoft. En la página donde se te pide el código, abre **¿Has perdido la app de autenticación?** y pulsa **Enviarme un enlace por correo**. Funciona de la misma forma. La app de autenticación que ya usabas seguirá funcionando hasta que pulses **Quitar la app de autenticación** en la página de tu cuenta, en **Seguridad**.

## Conexiones

El artículo de cada conexión explica qué datos lee y qué puede enviar. Puedes desconectarlas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. El equipo de The Machine solo recibe el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más

- [Seguridad](/security): cómo está diseñada, qué puede y qué no puede ver nuestro personal, y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
