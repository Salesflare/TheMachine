---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado cifrado y nada se envía sin tu visto bueno. Resumen breve, con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: e86d26184149753c
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE solo para ti, nunca se comparte. También puedes usarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de soporte no pueden leerlos.
- Nada se envía sin tu visto bueno: lee y redacta, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no entrenamos modelos de IA. Tu proveedor funciona con tu cuenta y según sus condiciones. Si eliges Included AI, funciona en Microsoft Azure OpenAI. Las solicitudes también pueden procesarse fuera de la UE.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, algunos consejos generales, nada personal, que se revisan antes de compartirlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se indica el tipo de error y dónde se produjo en el código. Nunca incluyen tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Datos de uso en una Machine alojada: recuentos diarios de lo que has hecho (como tareas abiertas o correos enviados), nunca su contenido; la hora de tu último uso de The Machine y de la última tarea que gestionaste; la velocidad a la que se abre tu panel (solo tiempos de carga, en móvil u ordenador, en la app o el navegador), y la velocidad a la que trabaja tu Machine (unos pocos datos al día: con qué frecuencia y durante cuánto tiempo, y solo una estimación de si contiene pocos o muchos mensajes).
- Llévate tus datos o bórralos: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores de Fleets lo ven en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando borras tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de una copia se cifran una vez más con una segunda clave que también guardamos sellada y que nunca se incluye en la copia.

Si también quieres tener una clave propia, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se genera en tu Machine y se muestra una sola vez, así que nunca la vemos. A partir de esa noche, sirve para abrir la copia y sus mensajes sin que intervengamos.

Al restaurar una Machine alojada también se mantienen eliminados o desactivados los elementos que borraste o desactivaste después de la copia. Tu Machine conserva un breve registro, sin contenido, junto a las copias, y la restauración lo aplica antes de que tu Machine se inicie.

Ese registro no incluye los últimos 30 minutos antes de que se perdiera un servidor, una restauración restringida (que elige el equipo de soporte cuando no se puede usar todo el registro) ni las conexiones eliminadas después de un cambio de clave.

Las copias son una red de seguridad, así que guarda tu propia copia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Trasladar a otro ordenador](moving.md).

Si usas tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se envía una copia cifrada a otro disco o servidor que elijas, y nosotros no guardamos ninguna. La clave de recuperación se muestra una sola vez: imprímela o guárdala fuera de este ordenador. Sin ella, no se puede abrir la copia.

Si una copia falla, por ejemplo porque el disco está desconectado, se vuelve a intentar unas horas más tarde. Si pasan tres días sin una copia de seguridad, recibirás una tarea, **Hay que revisar la copia de seguridad**, con el motivo.

Las nuevas claves de recuperación tienen 14 grupos de cuatro. Las claves anteriores, con nueve grupos, siguen funcionando.

Una restauración nunca recupera lo que borraste o desactivaste después de la copia. Si no puede saber qué cambió después de hacerla, se detiene, explica el motivo y no cambia nada. Si falla o se detiene a medias, revierte todo lo que había aplicado. Si se produce un fallo o un corte de luz, la restauración te lo indica: mueve la carpeta de datos a otro sitio y vuelve a restaurarla.

Para restaurar de todos modos, añade `--restricted`. Se aplicará lo que aún sea fiable, pero puede que reaparezca parte de lo que hayas borrado desde entonces. Por eso, las IA conectadas se desactivan, los seguimientos y aprendizajes quedan pendientes y el **Siempre** de un Fleet te pregunta primero (los datos breves pasan a **Nunca**).

También se desactiva lo que se comparte contigo: compartir el Graph del equipo, la Network, el trabajo en el segundo cerebro, lo que pueden preguntar otras Machines, buscar contactos de trabajo y compartir lo que se pregunta a Help. No se borra nada y Hazlo se mantiene como lo configuraste. Lo que se ha conservado o desactivado aparece en **Copia de seguridad**, con su nombre: **Mantener** o **Devolver** cada elemento.

También puedes restaurar con una exportación de **Todo** protegida con una frase de contraseña: guárdala en otro disco e impórtala para restaurar. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los ajustes predeterminados actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede hacer que el Fleet sea Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para acceder a un panel alojado necesitas una passkey o iniciar sesión con Google o Microsoft y usar un código de autenticación.

¿Tienes un dispositivo nuevo y una passkey en el móvil? Pulsa **Usar tu passkey**, elige tu móvil en la ventana que se abre y escanea el código. Después podrás añadir una passkey para el dispositivo nuevo.

¿No tienes el móvil contigo? Abre **¿No tienes el móvil contigo? Recibe un enlace por correo** y pulsa **Enviarme un enlace por correo**. Abre el enlace en el dispositivo nuevo para añadir allí una passkey. Solo funciona una vez, durante 15 minutos, y únicamente después de iniciar sesión con Google o Microsoft en ese dispositivo. Puedes recibir como máximo 3 por hora y recibirás un correo cada vez que se añada una passkey de esta forma.

## Conexiones

El artículo de cada conexión explica qué lee y qué puede enviar. Puedes desconectarlas cuando quieras: consulta [Conexiones](connections.md).

## Ayuda

Help funciona en tu propia Machine y no puede ver tus datos. Al equipo de The Machine solo le llega el tema de cada pregunta, nunca lo que escribes. Consulta [Pide ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está construido el producto, qué puede ver nuestro equipo y qué no, y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones del tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
