---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, correo almacenado de forma cifrada y nada se envía sin tu visto bueno. Resumen breve y enlaces.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 9de80724663bf7ae
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE, solo para ti y nunca se comparte. También puedes ejecutarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de asistencia no pueden abrirlos.
- Nada se envía sin tu visto bueno: lee y prepara borradores, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no entrenamos modelos de IA. Tu proveedor trabaja con tu cuenta y según sus condiciones. Si eliges la IA incluida, funciona en Microsoft Azure OpenAI. Las solicitudes también pueden procesarse fuera de la UE.
- Aprendizajes para el equipo, a menos que los desactives: de vez en cuando, se comparten algunos consejos generales y votos sobre consejos. Antes se eliminan los nombres, las direcciones, los números y las fechas, lo mejor posible. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se envía el tipo de error y el lugar del código donde se produjo. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Una Machine alojada envía cifras de uso diarias: qué has hecho (por ejemplo, tareas abiertas o correos enviados), nunca su contenido; la hora de tu último uso de The Machine y de la última vez que gestionaste una tarea; cuánto tarda en abrirse el panel (solo los tiempos de carga, desde un móvil o un ordenador, en la app o el navegador); y cuánto tarda el trabajo que hace tu Machine (unas pocas cifras al día: con qué frecuencia y cuánto tarda, y solo una estimación aproximada de si contiene pocos o muchos mensajes). También envía los nombres de los ajustes que no tienen el valor predeterminado, nunca lo que hayas escrito o elegido. En los interruptores, el nombre indica si están activados o desactivados. Solo conservamos la lista más reciente.
- Llévatelo o bórralo: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que nuestro equipo lee el informe o los registros de tu Machine alojada. Los propietarios y administradores de Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando se elimina tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave por separado de las copias de seguridad. Los mensajes de las copias se cifran de nuevo con una segunda clave que también guardamos, sellada y fuera de la copia de seguridad.

Si también quieres tener tu propia clave, usa **Crear una clave de recuperación**, en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y se muestra una sola vez, así que nunca la vemos. Desde esa noche, puedes usarla para abrir la copia de seguridad y sus mensajes sin nuestra ayuda.

Al restaurar una Machine alojada, también se mantienen eliminados o desactivados los elementos que quitaste o desactivaste después de la copia de seguridad. Tu Machine guarda un breve registro de esos cambios, sin contenido, junto a las copias de seguridad, y lo aplica antes de iniciarse.

Ese registro no cubre los últimos 30 minutos antes de que se pierda un servidor, una restauración restringida, que el equipo de asistencia puede elegir cuando no se puede usar el registro por completo, ni las conexiones eliminadas tras un cambio de clave.

Las copias son una red de seguridad, así que guarda una copia propia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Trasladar a otro ordenador](moving.md).

Si usas tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se envía una copia cifrada a otro disco o servidor que elijas. Nosotros no guardamos ninguna copia. Verás una clave de recuperación una sola vez: imprímela o guárdala en otro lugar, fuera de este ordenador. Sin ella, no se puede abrir la copia de seguridad.

Si una copia falla, por ejemplo, porque el disco está desconectado, se vuelve a intentar unas horas más tarde. Si pasan tres días sin una copia de seguridad, recibirás una tarea llamada **Hay que revisar la copia de seguridad**, con el motivo.

Las nuevas claves de recuperación tienen 14 grupos de cuatro caracteres. Las claves anteriores, con nueve grupos, siguen funcionando.

Al restaurar, nunca se recupera lo que eliminaste o desactivaste después de la copia de seguridad. Si no se puede determinar qué cambió después, la restauración se detiene, explica el motivo y no cambia nada. Si falla o se interrumpe a mitad, revierte todo lo que había aplicado. Después de un cierre inesperado o un corte de electricidad, la restauración te lo indica: mueve la carpeta de datos a otro lugar y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplicará lo que aún se pueda conservar, pero podrían volver algunos elementos que eliminaste desde entonces. Por eso, las IA conectadas estarán desactivadas, los seguimientos quedarán pendientes y el **Siempre** de un Fleet te preguntará primero (los datos breves irán a **Nunca**).

También se desactiva todo lo que comparte información por ti: compartir en Graph del equipo, la Network, Trabajo en el segundo cerebro, lo que pueden pedir otras Machines, buscar contactos de trabajo y todo lo que incluye **Ayudar a mejorar The Machine**. No se elimina nada y Hazlo se mantiene como lo configuraste. En **Copia de seguridad** se indica qué hacer con cada elemento, por su nombre: **Mantener** o **Devolver**.

También puedes restaurar importando una exportación de **Todo** protegida con una frase de contraseña. Guárdala en otro disco. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los ajustes predeterminados actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede configurar el Fleet como Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para abrir el panel de una Machine alojada, necesitas una llave de acceso o iniciar sesión con Google o Microsoft y usar un código de una app de autenticación.

¿Tienes un dispositivo nuevo y la llave de acceso está en tu móvil? Pulsa **Usar tu llave de acceso**, elige tu móvil en la ventana que se abre y escanea el código. Después, puedes añadir una llave de acceso para el dispositivo nuevo.

¿No tienes el móvil contigo? Abre **¿No tienes el móvil contigo? Recibe un enlace por correo** y pulsa **Enviarme un enlace por correo**. Abre el enlace en el dispositivo nuevo para añadir una llave de acceso. Solo se puede usar una vez, durante 15 minutos, y después de iniciar sesión en ese dispositivo con Google o Microsoft. Puedes recibir un máximo de 3 por hora. Cada vez que añadas una llave de acceso de este modo, recibirás un correo.

¿Has perdido la app de autenticación? Inicia sesión con Google o Microsoft. En la página donde se te pide el código, abre **¿Has perdido la app de autenticación?** y pulsa **Enviarme un enlace por correo**. Funciona igual. La app de autenticación anterior seguirá funcionando hasta que pulses **Quitar app de autenticación** en la página de tu cuenta, en **Seguridad**.

## Conexiones

El artículo de cada conexión explica qué lee y qué puede enviar. Puedes desconectarlas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. El equipo de The Machine solo recibe el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñada, qué puede ver y qué no puede ver nuestro personal, y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
