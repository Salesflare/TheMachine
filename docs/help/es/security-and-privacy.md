---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado de forma cifrada y nada se envía sin tu visto bueno. Aquí tienes un resumen y enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 62cc22a181888392
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE solo para ti, nunca se comparte. También puedes ejecutarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de asistencia no pueden abrirlos.
- Nada se envía sin tu visto bueno: lee y prepara borradores, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no entrenamos modelos de IA. Tu proveedor trabaja con tu cuenta y según sus condiciones. Si eliges la IA incluida, funciona en Microsoft Azure OpenAI. Las solicitudes también pueden procesarse fuera de la UE.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando se comparten algunos consejos generales, nada personal, y se revisan antes de enviarlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se envían el tipo de error y el lugar del código donde se produjo. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho, como tareas abiertas o correos enviados, nunca su contenido; la hora en que usaste The Machine por última vez y gestionaste una tarea por última vez; y cuánto tarda en abrirse tu panel, solo los tiempos de carga, en móvil u ordenador, en la aplicación o en el navegador.
- Llévatelo o elimínalo: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Se registra nuestro acceso: cada vez que el equipo lee el informe o los registros de tu Machine alojada. Quienes tengan o administren un Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se guarda en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando eliminas tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave por separado de las copias de seguridad. Los mensajes incluidos en una copia se cifran una vez más con una segunda clave que también guardamos, sellada y fuera de la copia de seguridad.

Si también quieres tener tu propia clave, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y solo se muestra una vez, así que nunca la vemos. A partir de esa noche, podrás usarla para abrir la copia de seguridad y sus mensajes sin nosotros.

Al restaurar una Machine alojada también se mantienen las eliminaciones y desactivaciones que hiciste después de la copia de seguridad. Tu Machine guarda un breve registro, sin contenido, junto a las copias, y lo aplica antes de iniciarse tras la restauración.

Ese registro no incluye los últimos 30 minutos antes de que se perdiera un servidor, una restauración restringida, que el equipo de asistencia puede elegir si no se puede usar el registro por completo, ni las Conexiones eliminadas después de un cambio de clave.

Las copias son una red de seguridad, así que guarda por tu cuenta lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o servidor que elijas, y nosotros no tenemos ninguna copia. La clave de recuperación solo se muestra una vez: imprímela o guárdala fuera de este ordenador. Sin ella no se puede abrir la copia de seguridad.

Si una copia falla, por ejemplo, porque el disco está desconectado, se vuelve a intentar unas horas después. Si pasan tres días sin una copia de seguridad, recibes una tarea llamada **Hay que revisar la copia de seguridad**, con el motivo.

Las nuevas claves de recuperación tienen 14 grupos de cuatro caracteres. Las claves anteriores, con nueve grupos, siguen funcionando.

Al restaurar, nunca se recupera lo que eliminaste o desactivaste después de la copia de seguridad. Si no se puede determinar qué cambió después de la copia, el proceso se detiene, explica el motivo y no cambia nada. Si falla o se detiene a medias, revierte todo lo que haya aplicado. Si se produce un fallo o un corte de electricidad, la restauración te lo indica: aparta la carpeta de datos y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplicará lo que aún se pueda considerar seguro, pero es posible que se recuperen algunas cosas que hayas eliminado desde entonces. Por eso, las IA conectadas estarán desactivadas, las tareas de seguimiento y los aprendizajes quedarán pendientes y, en un Fleet, la opción **Siempre** te pedirá confirmación primero. Los datos breves se enviarán a **Nunca**.

También se desactivará lo que se comparte en tu nombre: compartir Graph del equipo, la Network, el trabajo en el segundo cerebro, lo que otras Machines pueden preguntar, buscar contactos de trabajo y compartir lo que se pregunta a Help. No se elimina nada y Hazlo se mantiene tal como lo configuraste. Lo que se conservó o desactivó aparece en **Copia de seguridad**, con su nombre y la opción **Mantener** o **Devolver**.

También puedes exportar **Todo** con una frase de contraseña: guárdalo en otro disco e impórtalo para restaurar. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los valores predeterminados de hoy. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. Quien administre un Fleet de trabajo puede configurarlo como Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para acceder a un panel alojado necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de una aplicación de autenticación.

¿Tienes un dispositivo nuevo y la clave de acceso está en tu móvil? Pulsa **Usar tu clave de acceso**, elige tu móvil en la ventana que se abre y escanea el código. Después podrás añadir una clave de acceso para el dispositivo nuevo.

¿No tienes el móvil? Abre **¿No tienes el móvil? Recibe un enlace por correo** y pulsa **Enviarme un enlace por correo**. Abre el enlace en el dispositivo nuevo para añadir allí una clave de acceso. Solo se puede usar una vez, durante 15 minutos, y después de iniciar sesión con Google o Microsoft en ese dispositivo. Puedes recibir un máximo de 3 por hora y se te enviará un correo cada vez que añadas una clave de acceso de esta manera.

## Conexiones

El artículo de cada conexión explica qué lee y qué puede enviar. Puedes desconectar cualquiera de ellas cuando quieras: consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. El equipo de The Machine solo recibe el tema de cada pregunta, nunca tus palabras. Consulta [Pide ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñada, qué puede y qué no puede ver nuestro equipo y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
