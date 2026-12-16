---
title: Conectar otras IA
area: connections
summary: Permite que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con el acceso Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 2ad296f9dfe735eb
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pide a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Verán cada tarea en la misma lista de **Tareas** que tú, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregunta quién te debe algo, qué prometiste o qué se ha resuelto últimamente. Si preguntas por una persona, verán los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verán lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se resolvió una promesa. Una conexión que solo tenga acceso a Trabajo o Personal verá solo esa parte. Tampoco verá nada basado en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También pueden marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Pueden marcar hasta 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una, empezando por la más urgente y con el borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, si se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona igual que su botón en la app, con un máximo de 20 al día por acción. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un máximo de 20 al día por acción. Para las rutinas hace falta una conexión que tenga acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad** con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, volverá a estar pendiente, igual que con **Deshacer** en la app. Si deshaces una tarea pospuesta, volverá a aparecer como antes; si deshaces un cambio de nombre, se restablecerá el título anterior; y si deshaces un movimiento, volverá a su sitio. Si deshaces una promesa, volverá a estar pendiente. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer un cambio no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** seguido de su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Los borradores esperan hasta que los leas y pulses Enviar tú. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con las opciones **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que pedirle a la IA que lo haga: se aplican los mismos límites y cada cambio aparece en **Actividad** con la opción **Deshacer**.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. Puedes deshacerlo para detenerla mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine reescribe solo el texto del borrador y te muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y sigues siendo tú quien pulsa Enviar. Si deshaces el cambio, recuperas el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y ofrece **Deshacer**. Las acciones que realices tú en la tarjeta no cuentan para el límite diario de la IA.

En ChatGPT, un borrador de correo listo aparece en la tarjeta con la opción **Enviar**. Solo se envía cuando la pulsas, y tienes unos segundos para **Deshacer**. La IA no puede enviarlo por su cuenta. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Estamos probando esta función: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Al empezar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que les has escrito últimamente a otras personas para que los borradores suenen como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acuerdes en el chat. Los datos se guardan de inmediato y puedes deshacerlo desde **Actividad**. Las reglas guían el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. No cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá nada que hayas mantenido privado.

Si a un borrador le falta algo por completar, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** están **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tu Machine está en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que aparezca el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Necesitas hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admita la versión 2 del protocolo de vinculación, enviará a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y, a continuación, pulsa Connect. En los planes Team y Enterprise, un propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregunta a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído en la primera consulta y cuándo calcula que estarán listas tus primeras tareas. Si la lista está vacía en ese momento, no significa que aún no haya nada que requiera tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Solo lo menciona una vez por conversación. Dejará de hacerlo cuando conectes ambos o descartes ese paso en el panel.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**, y luego abre Customize y Skills en Claude para subirla.

Si prefieres usar una dirección en Claude, abre Customize y Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, a continuación, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y, a continuación, pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, a continuación, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y selecciona OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir el uso de servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y aprueba la conexión en su propia página. ¿Es tu primera vez? En la misma página en la que inicias tu Machine, eliges qué puede hacer Claude o ChatGPT, y no te lo volverá a preguntar. Con una dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que esté en tu propio ordenador.

Si tu Machine está en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas permanecen. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está solicitando acceso. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige lo que puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder; de lo contrario, tendrá acceso a ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin darle acceso.

## Cambiar de IA o añadir otra

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Cuando apruebes una regla, se aplicará a todas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y la duración. Una IA nueva no hereda estas opciones de otra. Su primer resumen abarca los últimos 7 días.

Tus chats en Claude o ChatGPT permanecen en esa app. No se transfieren a la otra.

La IA con la que chateas y la IA que usa tu Machine son cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página, y únicamente con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo abarca las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal abarca todo lo demás. El texto de los mensajes permanece en tu Machine a menos que actives **Mensajes**. Sin esa opción, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos y chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA y los identifica como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Busca por palabras clave cuando no se pueda buscar por significado o tarde demasiado.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se envían: los códigos de un solo uso y los enlaces de inicio de sesión; los hilos vinculados a un tablero o proyecto **Solo tú**; los hilos que The Machine haya considerado sensibles (negocios, RR. HH., asuntos legales, salud o dinero); los hilos que hayas mantenido privados; y los mensajes eliminados. Los documentos eliminados o que ya no se hayan compartido contigo tampoco están disponibles.

Cada lectura aparece en su **Actividad** e indica cuántos mensajes y qué hilos se han leído, nunca su contenido. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que una IA con acceso **Leer y editar** haga en tu Graph esperan a que des el visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere confirmación: no modifica tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando sucede algo: aparece una tarea nueva, se prepara el resumen de una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes** y **Apps** para ver cada IA conectada, una sola vez, junto con sus permisos, área, fecha de finalización y último uso. Desde ahí también puedes activar y desactivar **Mensajes**. Pulsa **Cambiar** para modificar sus permisos, el área a la que accede o la duración. Los cambios se aplican en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave vuelve a funcionar cuando se reactiva el acceso.

Si hay una búsqueda esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, las respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no puedan comprobarse con los nuevos ajustes permanecerán en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** pone la conexión en pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** elimina la conexión y su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, también después de **Quitar**: cuándo fue, qué conexión se usó, qué tipo de solicitud era, el resultado y los permisos que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, a menos que los anteriores estuvieran desactivados, hubieran caducado o permitieran menos acceso. En esos casos, la sesión se cierra. Una IA que uses seguirá conectada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Protege tu cuenta

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza el acceso de una conexión desactivada o caducada hasta que la cambies. Tu Machine solo conserva una huella de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
