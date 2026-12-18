---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, correo almacenado cifrado y nada se envía sin tu visto bueno. Aquí tienes un resumen y enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3a29681b14f71494
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE, solo para ti y nunca se comparte. También puedes ejecutarla en tu propio ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de soporte no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y redacta, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no entrenamos modelos de IA. Tu proveedor trabaja con tu cuenta y según sus condiciones. Si eliges IA incluida, funciona en Microsoft Azure OpenAI en la UE.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, compartimos algunos consejos generales, nada personal, y los revisamos antes de enviarlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se envía el tipo de error y el lugar del código donde se produce. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuentos de uso en una Machine alojada: recuentos diarios de lo que hiciste (como tareas abiertas o correos enviados), nunca su contenido; la hora de tu último uso de The Machine y de la última tarea que gestionaste; y la rapidez con que se abre tu panel (solo tiempos de carga, desde el móvil o el ordenador, en la app o el navegador).
- Llévatelo o elimínalo: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos cada acceso: cada vez que nuestro equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores del Fleet pueden verlo en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada crea una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se guarda en Microsoft Azure, en los Países Bajos (UE). Se conservan las 7 copias diarias, las 4 semanales y las 3 mensuales más recientes, es decir, unos 3 meses. Se eliminan cuando eliminas tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave aparte de las copias de seguridad. Los mensajes de una copia se cifran una vez más con una segunda clave que también guardamos, sellada y que nunca está en la copia de seguridad.

Si también quieres tener tu propia clave, usa **Crear una clave de recuperación** en **Copia de seguridad**, dentro de **Ajustes** › **General** › **Exportar**. Se genera en tu Machine y solo se muestra una vez, así que nunca la vemos. A partir de esa noche, permite abrir tu copia de seguridad y sus mensajes sin nuestra ayuda.

Al restaurar una Machine alojada, también se mantienen eliminados los elementos que borraste o desactivaste después de la copia de seguridad. Tu Machine conserva un registro breve, sin contenido, junto a las copias de seguridad, y la restauración lo aplica antes de iniciar tu Machine.

Ese registro no incluye los últimos 30 minutos antes de que se perdiera un servidor, una restauración restringida (que soporte puede elegir cuando no se puede usar todo el registro) ni las conexiones eliminadas tras un cambio de clave.

Las copias son una red de seguridad, así que guarda tu propia copia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o servidor que tú eliges, y nosotros no tenemos ninguna copia. La clave de recuperación se muestra una vez: imprímela o guárdala fuera de este ordenador. Sin ella no se puede abrir la copia de seguridad.

Las nuevas claves de recuperación tienen 14 grupos de cuatro caracteres. Las claves existentes con nueve grupos siguen funcionando.

Una restauración nunca recupera lo que eliminaste o desactivaste después de la copia de seguridad. Si no puede determinar qué cambió desde entonces, se detiene, explica el motivo y no cambia nada. Si falla o se detiene a mitad del proceso, deshace todo lo que había aplicado. Después de un bloqueo o un corte de luz, la restauración te lo indica: aparta la carpeta de datos y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplicará todo lo que aún sea fiable, pero podrían reaparecer algunas cosas que eliminaste después. Por eso, las IA conectadas se desactivan, los seguimientos y aprendizajes quedan pendientes y **Siempre**, en un Fleet, te pregunta primero (los datos breves se asignan a **Nunca**).

También se desactiva lo que compartes: compartir el Graph del equipo, la Network, el trabajo en el segundo cerebro, las preguntas que pueden hacer otras instancias de Machine, buscar contactos de trabajo y compartir las preguntas que recibe Ayuda. No se elimina nada y Hazlo se mantiene tal como lo configuraste. Lo que se conserva o se desactiva aparece en **Copia de seguridad**, con su nombre: cada elemento indica **Mantener** o **Devolver**.

También sirve exportar **Todo** con una frase de contraseña: guarda el archivo en otro disco e impórtalo para restaurar. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene los valores predeterminados actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede poner el Fleet en modo Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para abrir un panel alojado necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de autenticación.

¿Estrenas dispositivo y tienes la clave de acceso en el móvil? Pulsa **Usa tu clave de acceso**, elige tu móvil en la ventana que se abre y escanea el código. Después, puedes añadir una clave de acceso para el nuevo dispositivo.

¿No tienes el móvil? Abre **¿No tienes el móvil? Recibe un enlace por correo** y pulsa **Envíame un enlace**. Abre el enlace en el nuevo dispositivo para añadir una clave de acceso. El enlace solo funciona una vez, durante 15 minutos y después de iniciar sesión con Google o Microsoft en ese dispositivo. Puedes recibir como máximo 3 por hora y recibirás un correo cada vez que añadas una clave de acceso de esta forma.

## Conexiones

El artículo de cada conexión explica qué lee y qué puede enviar. Puedes desconectarlas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

Ayuda funciona en tu propia Machine y no puede ver tus datos. Solo se envía al equipo de The Machine el tema de cada pregunta, nunca tus palabras. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñada, qué puede y qué no puede ver nuestro personal, y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
