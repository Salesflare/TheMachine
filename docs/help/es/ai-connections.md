---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 05f4faa7722b5145
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído durante la preparación, incluidos los relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, faltan o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ve cada tarea en la lista de **Tareas** donde aparece, con el mismo estado: las que parecen hechas aparecen entre las hechas, no entre las abiertas.

Pregúntale quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo cómo se resolvió una promesa. Una conexión con acceso solo al trabajo o a lo personal solo ve esa parte. No verá nada que se base en un mensaje que mantuviste en privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o una empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «Marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede marcar como hechas un máximo de 20 al día.

Di «vamos a revisar mis tareas» para repasarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando se lo pidas: «Pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y se puede usar un máximo de 20 veces al día. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que la app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como innecesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y se puede usar un máximo de 20 veces al día. Para las rutinas, la conexión debe tener acceso al trabajo y a lo personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a abrirse, igual que al pulsar **Deshacer** en la app. Si deshaces una tarea pospuesta, vuelve a aparecer; si deshaces un cambio de nombre, se restaura el título anterior; y si deshaces un cambio de ubicación, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a abrirse. Puedes deshacer **No hace falta** durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Las IA nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** y lleva su nombre. Tu Machine lo considera una afirmación de la IA, nunca una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú o da permiso a una IA conectada para enviar un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, abre **Apps**, pulsa **Cambiar** en la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones nuevas y existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo completo, incluidos el remitente, los destinatarios, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede decirte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos antes de enviarse. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en **Actividad** o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, vuelve a ser un borrador, siempre que el envío no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y lo que esta dijo. Ese texto permanece en **Actividad** y en la copia de seguridad completa. The Machine no verifica por su cuenta que esas palabras vinieran de ti, así que activa esta opción solo para una IA en la que confíes para seguir tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede devolver tus respuestas juntas y The Machine retoma la misma tarea. Si la pregunta ha cambiado, la IA vuelve a comprobarlo. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanuda el trabajo.

## Añade contexto o encarga el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1.500 caracteres cada una, incluidos los enlaces. La nota aparece en el chat de la tarea con el nombre de la IA. The Machine la lee la próxima vez que prepara esa tarea. No abre los enlaces, inicia el trabajo ni cambia un borrador. **Deshacer**, en **Actividad**, revierte la acción.

Una conexión de IA puede leer las notas que guardó mientras siga teniendo acceso a la tarea. Para leer las notas de otras conexiones, necesita acceso al trabajo y a lo personal, con **Mensajes** activado. Si no, solo verá cuántas notas hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídeselo a Claude Code. Con **Leer y editar**, la IA usa el mismo informe y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle tu respuesta a la IA. Si no se puede iniciar un trabajo o responder a una pregunta, la IA te dirige a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para comprobar si hay un trabajo de programación en curso, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve los registros sin procesar ni las entradas de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA recibe un enlace directo a la ejecución de programación solo si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que la atienda su servicio de IA, aquí aparece el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Cada botón hace lo mismo que pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en los resultados las tareas pendientes de esa sección. El recuento indica cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y luego usa la opción «Mostrar aquí» de la app de chat para volver a la lista breve. Pídele a la IA **Más tarde**, **Hecho** o más tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare queda pendiente en The Machine. No se envía nada. Puedes deshacerlo para detenerlo mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en «Más») ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no coincide con el borrador, también la actualiza. Al deshacer, se restauran ambos.

El borrador de correo conserva el cierre y tu nombre. Al enviar, se añade por separado el bloque de firma que hayas configurado. Si indicas una frase exacta, The Machine la conserva tal como la escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, seguirá abierta y mostrará su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un correo listo. La tarea vuelve a la lista si venías de allí. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía se puede deshacer.

El borrador solo indica **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo en la misma tarea tiene su propio estado. Si la confirmación tarda más, pulsa **Volver a comprobar**. La tarjeta solo muestra el motivo del fallo en privado en la conexión que envió el correo.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un informe breve: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde la última vez que te atendió. Cuando sabe qué le has pedido, puede consultar un informe centrado solo en ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que escribiste a alguien últimamente para que el borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acuerdes en el chat. Los datos se guardan al momento, y puedes usar **Deshacer** en **Actividad**. Una regla guía el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó al final. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste en privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no está adjunto o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA solicita la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** aparecen la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Puedes copiar cada una con **Copiar**.

En una Machine que tengas en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos maneras. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine sus credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

Después, tu Machine configura por sí sola su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, una persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y aproximadamente cuándo estarán tus primeras tareas. Si la lista está vacía, no significa que todavía no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y te indica dónde conectarlo en **Conexiones**. Lo menciona una sola vez como máximo en una conversación. Dejará de hacerlo cuando conectes ambos o apartes ese paso del panel.

Pregunta a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el informe» para escuchar una versión breve del resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio en los ajustes. Revisa y confirma todos los cambios en The Machine.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el informe y, antes de redactar nada, tus reglas y tu forma de expresarte. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que primero tenga que permitirlo una persona administradora.

La app oficial se conecta a una Machine alojada en la nube y a una Machine en tu propio ordenador cuando esta tiene una dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. ¿Es la primera vez? Eliges lo que Claude o ChatGPT pueden hacer en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine que tengas en tu propio ordenador, al aprobar una IA se abre la página del panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina, pero las IA conectadas siguen vinculadas. Todavía no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA solicita acceso. Si no puede identificarla, indica de dónde procede la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que haya en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebes.

Para cada IA, vuelve a elegir el acceso, qué puede ver, **Mensajes** y la duración. Una IA nueva nunca hereda estas opciones de otra. Su primer informe incluye los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA en la que funciona tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: todos usan la misma dirección y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca almacena su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. El trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. Lo personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no, la IA solo ve el remitente, el asunto y la fecha de los mensajes de una tarea.

Los registros de Team Graph de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, tus chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (documentos de Google, Sheets y Slides, archivos de Word, PDF, páginas de Notion).

En un documento o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado, hace falta activar por separado **Enviar cuando lo diga**.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de una persona o dirigidos a ella. Pon entre comillas las palabras que deban aparecer juntas. Los resultados exactos aparecen antes que los menos precisos. La IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas esas conexiones en los canales que indiques. Especifica el ID de la cuenta para buscar en una sola. En los chats, los remitentes se identifican por su cuenta cuando la app proporciona esa información.

La búsqueda indica dónde se realizó y hasta qué fecha se leyeron los mensajes de la cuenta, si se sabe. No se buscan las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee los chats silenciados o archivados si los incluyes.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** también cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine ha considerado confidenciales (negocios, recursos humanos, asuntos legales, salud y dinero), hilos que mantuviste en privado y mensajes eliminados. También deja de estar disponible un documento eliminado o que ya no se haya compartido contigo.

Cada lectura aparece en **Actividad** con el número de mensajes y los hilos correspondientes, nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones que aparezcan en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como innecesaria no requiere tu aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar por su cuenta cuando ocurre algo: una tarea nueva, un informe para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Al desactivar un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA que se haya conectado, junto con su acceso, área, fecha de finalización y último uso. Puedes activar y desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para cambiar el acceso, el área o la duración. Los siguientes usos aplicarán los cambios. Si desactivas el acceso con **Desactivado**, también finalizan todas las sesiones. La IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave seguirá funcionando cuando lo reactives.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Al desactivar el acceso, impides que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** enumera todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: finaliza todas las sesiones, pero conserva su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Para siempre queda una línea básica por solicitud, incluso después de pulsar **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si esa IA ya tenía sesiones iniciadas, se mantienen con el nuevo acceso, salvo que la autorización anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, las sesiones finalizan. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que iniciar sesión otra vez.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Las solicitudes de una conexión caducada o desactivada se rechazan hasta que cambies su estado. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
