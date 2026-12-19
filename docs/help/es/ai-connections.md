---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con **Leer y editar**, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 70190d8851e51543
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea al prepararse, incluidos los relacionados, deben ajustarse al acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Verá cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregúntale quién te debe algo todavía, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se resolvió una promesa. Una conexión limitada al trabajo o a lo personal solo ve esa parte, y no verá nada basado en un mensaje que mantuviste privado.

Con **Leer y editar**, también podrá añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcar una tarea como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede marcar un máximo de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué pasa con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre el trabajo y lo personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona igual que su botón en la app, con un máximo de 20 al día. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como que no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un máximo de 20 al día. Para las rutinas, la conexión debe tener acceso tanto al trabajo como a lo personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Al deshacer un aplazamiento, la tarea vuelve a aparecer; al deshacer un cambio de nombre, recupera el título anterior; y al deshacer un traslado, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a abrirse. La opción **No hace falta** se puede deshacer durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer no retira lo que una página de tarea compartida o tu Fleet ya haya visto. Nunca fusionan, eliminan ni comparten registros. Lo que guardan se marca con **IA:** y su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú o dale permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, abre **Apps**, pulsa **Cambiar** en la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat, también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo completo, incluidos el remitente, el destinatario, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, revísalo otra vez o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede mostrarte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar otro mensaje.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en Actividad o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, volverá a ser un borrador siempre que el envío no haya empezado. Cada conexión puede dejar en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Las notificaciones de Telegram enlazan a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que indicó. Esas palabras se conservan en Actividad y en la copia de seguridad completa. The Machine no verifica por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes para seguir tus instrucciones.

## Añadir contexto o pasar trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, empieza a trabajar ni modifica un borrador. **Deshacer**, en **Actividad**, revierte la acción.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso al trabajo y a lo personal, con **Mensajes** activado. De lo contrario, solo verá cuántas notas hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pide que se la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle tu respuesta a la IA. Si un trabajo no puede empezar o aceptar una respuesta, la IA te lleva a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si se está ejecutando un trabajo de programación, cómo fue la última preparación o si funcionó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve registros sin procesar ni entradas de herramientas. Puede llevarte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a la ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a su servicio de IA, aquí muestra el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, cada una con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también incluye tareas de **Esperando a otros**. Pulsa ese encabezado para mostrar en el resultado las demás tareas en espera. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y luego usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA **Más tarde**, **Hecho** u otras tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te estará esperando en The Machine; no se envía nada. **Deshacer** la detiene mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes indicar en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no encaja con el borrador, también la actualiza. **Deshacer** revierte ambos cambios.

El borrador de correo conserva la despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que tengas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador nuevo antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una tarea directamente, se queda abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios al abrir una tarea o volver al chat.

En ChatGPT, pulsa **Enviar** en un correo listo. Si venías de una lista, volverás a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si aún queda tiempo para deshacer el envío.

El borrador solo indica **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea pendiente, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo en la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra un motivo privado del error en la conexión que envió el correo.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al empezar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos pertinentes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que has escrito últimamente a alguien, para que el borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento, y puedes usar **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado no se comparte.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, la IA lo recibe de nuevo para que lo corrija primero. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machines, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, en **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Tu Machine configura después su dirección segura automáticamente. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, el propietario la añade en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo estarán listas tus primeras tareas, aproximadamente. Que la lista esté vacía en ese momento no significa que aún no haya nada que necesite tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlo, en **Conexiones**. Lo menciona como máximo una vez por conversación. Dejará de hacerlo cuando conectes ambos o descartes ese paso en el panel.

Pregúntale a la IA qué tienes en el calendario y con quién te vas a reunir, o di «léeme mi resumen» para escuchar una versión breve del resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregúntale qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajuste. Tendrás que revisar y confirmar cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu forma de expresarte. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y sube el archivo.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y, una vez que tenga su dirección, a una Machine instalada en tu propio ordenador.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. Si acabas de llegar, eliges qué puede hacer Claude o ChatGPT en la misma página en la que inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página del panel, así que ese navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una llave de acceso. Al pulsar **Conectar**, se te pedirá esa llave. `assistant passkey reset` la elimina; las IA conectadas no se desvinculan. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando el acceso. Si no puede identificarla, te indica de dónde viene la solicitud: conéctala solo si acabas de iniciarla tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin enviar nada.

## Cambiar o añadir una IA

Puedes cambiar de IA, pero tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y la duración. Una IA nueva nunca hereda esas opciones de otra. Su primer resumen consulta los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: usa una misma dirección para todo el mundo y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca almacena su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, y únicamente con el acceso que elegiste. En **Ajustes**, **Apps**, las IA que se hayan conectado mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. El trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas del trabajo, las empresas, los proyectos y el resumen del equipo de tu Fleet de trabajo. Lo personal incluye el resto. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Sin esta opción, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, que se identifican como tales.

Puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives, ya sea en la página de conexión o más adelante en **Ajustes**, **Apps**. **Mensajes** permite que la IA lea. Para enviar un borrador aprobado, hace falta activar por separado **Enviar cuando lo diga**.

Pídele a la IA que busque en una app o cuenta concreta, entre ciertas fechas o mensajes de una persona o dirigidos a ella. Pon entre comillas las palabras que deban aparecer juntas. Primero aparecen las coincidencias exactas, seguidas de las menos precisas. La IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas en los canales que hayas indicado. Menciona el ID de la cuenta para buscar en una sola. Los remitentes de chat coinciden según la identidad de su cuenta, si la app la proporciona.

La búsqueda indica dónde se ha buscado y hasta qué fecha se han leído datos de la cuenta, si se sabe. No busca en las notificaciones del móvil. Telegram excluye los bots y canales, y solo lee los chats silenciados o archivados si decides incluirlos.

Las notas de reuniones son las que has añadido a una reunión, las que ha escrito The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de reuniones que la IA no pueda ver.

Solo lee los mensajes de su ámbito. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine considera delicados (negocios, RR. HH., asuntos legales, salud y dinero), hilos que mantuviste privados y mensajes eliminados. Si se elimina un documento o deja de estar compartido contigo, también deja de estar disponible.

Cada lectura aparece en su **Actividad** con el número de mensajes y los hilos, nunca con el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph de una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como que no hace falta no queda pendiente de aprobación: no cambia nada en Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se active por su cuenta cuando ocurre algo: una tarea nueva, el resumen de una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces el título y un breve motivo, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes** y **Apps** para ver una sola vez cada IA que se ha conectado, junto con su acceso, ámbito, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. Los cambios se aplican en la siguiente llamada. Si pones el acceso en **Desactivado**, también finalizan todas las sesiones iniciadas, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Las claves vuelven a funcionar al reactivarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Al desactivar el acceso, impides que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las llamadas, incluidas las rechazadas. **Desactivar ahora** la pausa: finalizan todas las sesiones iniciadas, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada llamada durante 90 días. Una línea básica por llamada se guarda para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de llamada fue, el resultado y el acceso que tenía. No incluye nada de lo que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que la anterior estuviera desactivada, hubiera caducado o tuviera menos acceso. En esos casos, la sesión finaliza. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las llamadas, incluidas las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
