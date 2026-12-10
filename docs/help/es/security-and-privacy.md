---
title: Seguridad y privacidad
area: security
summary: Tu Machine privada, el correo almacenado cifrado y nada se envía sin tu visto bueno. La versión breve, con enlaces.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: a66fc66804b48b27
---
## En resumen

- Tu propia Machine: si está alojada, funciona en la nube de la UE, solo para ti y nunca se comparte. O puedes ejecutarla en tu ordenador.
- No leemos tu correo: los mensajes se almacenan cifrados y nuestras herramientas de soporte no pueden abrirlos.
- No se envía nada sin tu visto bueno: lee y prepara borradores, pero tú decides qué se envía. Consulta [Hazlo](do-it.md).
- No se usa para entrenar IA: no tenemos IA propia. Tu proveedor trabaja con tu cuenta y según sus condiciones.
- Aprendizajes para el equipo, salvo que los desactives: de vez en cuando, algunos consejos generales, nada personal, que se revisan antes de enviarlos. Consulta [Compartir aprendizajes](share-learnings.md).
- Informes de errores, salvo que los desactives: cuando algo falla, se envían el tipo de error y el lugar del código donde ocurre. Nunca tus mensajes, nombres ni direcciones. Consulta [Informes de errores](error-reports.md).
- Recuento de uso en una Machine alojada: recuentos diarios de lo que has hecho, como tareas abiertas o correos enviados, nunca su contenido, y la velocidad a la que se abre tu panel (solo tiempos de carga, desde el móvil o el ordenador, en la app o el navegador).
- Llévate tus datos o bórralos: exporta todo desde **Ajustes** › **General** o elimina tu Machine y sus copias de seguridad con un solo botón. Consulta [Cancelar o eliminar](cancel-and-delete.md).
- Registramos nuestros accesos: cada vez que el equipo consulta el informe o los registros de tu Machine alojada. Los propietarios y administradores de Fleet lo ven en **Actividad**. Consulta [Fleets](fleet.md).

## Copias de seguridad

Una Machine alojada hace una copia de seguridad de tus datos cada noche. La copia se cifra en tu Machine antes de salir de ella y se almacena en Microsoft Azure, en los Países Bajos (UE). Se guardan las 7 últimas copias diarias, las 4 semanales y las 3 mensuales, es decir, unos 3 meses. Se eliminan cuando se elimina tu Machine.

¿Podemos abrirlas? Sí, para restaurar una Machine que ha fallado: guardamos la clave por separado de las copias de seguridad. Los mensajes de una copia se cifran de nuevo con una segunda clave que también guardamos, protegida y nunca incluida en la copia de seguridad.

Si quieres tener también tu propia clave, usa **Crear una clave de recuperación** en **Copia de seguridad**, en **Ajustes** › **General** › **Exportar**. Se crea en tu Machine y solo se muestra una vez, así que nunca la vemos. A partir de esa noche, permite abrir tu copia de seguridad y sus mensajes sin nuestra ayuda.

Al restaurar una Machine alojada también se mantienen eliminados los datos que borraste o desactivaste después de la copia de seguridad. Tu Machine guarda un breve registro de esos cambios, sin contenido, junto a las copias de seguridad, y la restauración lo aplica antes de iniciar tu Machine.

Ese registro no incluye los últimos 30 minutos antes de que se perdiera un servidor, una restauración restringida (que elige el equipo de soporte cuando no se puede usar el registro por completo) ni las conexiones eliminadas después de un cambio de clave.

Las copias de seguridad son una red de seguridad. Guarda tu propia copia de lo que no quieras perder: **Todo**, en **Ajustes** › **General** › **Exportar**. Consulta [Pasar a otro ordenador](moving.md).

En tu propio ordenador, activa **Copia de seguridad** en **Ajustes** › **General** › **Exportar**. Cada noche se guarda una copia cifrada en otro disco o servidor que elijas. Nosotros no guardamos ninguna copia. La clave de recuperación se muestra una vez: imprímela o guárdala en otro lugar, fuera de este ordenador. Sin ella, no se puede abrir la copia de seguridad.

Las claves de recuperación nuevas tienen 14 grupos de cuatro caracteres. Las claves existentes con nueve grupos siguen funcionando.

Una restauración nunca recupera lo que borraste o desactivaste después de la copia de seguridad. Si no puede determinar qué ha cambiado desde entonces, se detiene, explica el motivo y no cambia nada. Si falla o se detiene a medias, deshace todos los cambios que haya aplicado. Si se produce un fallo del sistema o un corte de luz, la restauración te lo indica: aparta la carpeta de datos y vuelve a restaurar.

Para restaurar de todos modos, añade `--restricted`. Se aplica todo lo que todavía se puede considerar fiable, pero podrían recuperarse algunos datos que hayas eliminado desde entonces. Por eso, las IA conectadas quedan desactivadas, los seguimientos y aprendizajes quedan pendientes hasta que los revises, y una opción **Siempre** de Fleet te pregunta primero (los datos breves pasan a **Nunca**).

También se desactiva lo que compartes: compartir en Graph del equipo, la Network, Trabajo en el segundo cerebro, lo que pueden preguntar otras Machines, buscar contactos de trabajo y compartir qué se pregunta a Ayuda. No se elimina nada y Hazlo se mantiene como lo habías configurado. Lo que se ha conservado o desactivado aparece en **Copia de seguridad**, con su nombre: **Mantener** o **Devolver** cada elemento.

También puedes restaurar importando una exportación de **Todo** protegida con una frase de contraseña. Guárdala en otro disco. Consulta [Primeros pasos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveles de seguridad

**Estándar** mantiene las opciones predeterminadas actuales. **Prudente** no muestra texto en las notificaciones, no guarda los inicios de sesión y comparte menos. Conserva todo tu historial, igual que Estándar. El administrador de un Fleet de trabajo puede poner Fleet en modo Prudente. Consulta [Niveles de seguridad](security-levels.md).

## Inicio de sesión

Para acceder al panel de una Machine alojada, necesitas una clave de acceso o iniciar sesión con Google o Microsoft y usar un código de autenticación.

¿Tienes un dispositivo nuevo y la clave de acceso está en tu móvil? Pulsa **Usar tu clave de acceso**, elige tu móvil en la ventana que se abre y escanea el código. Después, puedes añadir una clave de acceso para el nuevo dispositivo.

¿No tienes el móvil contigo? Abre **¿No tienes el móvil contigo? Recibe un enlace por correo** y pulsa **Enviarme un enlace por correo**. Abre el enlace en el nuevo dispositivo para añadir allí una clave de acceso. Solo funciona una vez, durante 15 minutos y después de iniciar sesión con Google o Microsoft en ese dispositivo. Puedes recibir como máximo 3 por hora y te llegará un correo cada vez que añadas una clave de acceso de esta forma.

## Conexiones

El artículo de cada conexión explica qué datos lee y qué puede enviar. Puedes desconectar cualquiera de ellas cuando quieras. Consulta [Conexiones](connections.md).

## Ayuda

La ayuda funciona en tu propia Machine y no puede ver tus datos. Al equipo de The Machine solo se le envía el tema de cada pregunta, nunca lo que escribes. Consulta [Pedir ayuda](help-chat.md#what-the-team-sees).

## Más información

- [Seguridad](/security): cómo está diseñado el sistema, qué puede y qué no puede ver nuestro equipo y cómo buscamos problemas.
- [Aviso de privacidad](/privacy) y [condiciones de tratamiento de datos](/dpa).
- ¿Has encontrado un problema de seguridad? Consulta la [política de seguridad](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
