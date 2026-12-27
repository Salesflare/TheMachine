---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con Leer y editar, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9145d745fbc67c97
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea durante la preparación, incluidos los relacionados, deben ajustarse al acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

La IA ve cada tarea en la lista **Tareas** donde aparezca, con el mismo estado: las que parecen hechas aparecen con las hechas, no con las pendientes.

Pregúntale quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos, las frases de resumen que escribiste y las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada solo a Trabajo o Personal ve únicamente esa parte. Lo que se base en un mensaje que mantuviste privado no se mostrará.

Con **Leer y editar**, también podrá añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También podrá marcar como hecha una tarea pendiente cuando se lo pidas, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: la página de tarea compartida y tu Fleet también la verán como hecha, igual que cuando la marcas tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Hay un máximo de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una por una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas: «pospón la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día. No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día. Para las rutinas hace falta una conexión que tenga acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad** con **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer un aplazamiento la devuelve a su estado anterior, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su ubicación anterior. Deshacer una promesa la vuelve a abrir. En No hace falta, puedes usar Deshacer durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan se marca como **IA:** seguido de su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú o dale permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Está desactivado en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat, también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que muestre o lea el correo completo, incluidos los campos De, Para, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, revísalo de nuevo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese mismo correo desde la misma cuenta y a los mismos destinatarios, la IA puede decirte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar una respuesta de seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en Actividad o en el chat de la tarea. Si le quitas a la IA el acceso para enviar el correo, vuelve a ser un borrador, siempre que el envío no haya empezado. Cada conexión puede dejar en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacerlo. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y las palabras que indicó. Esas palabras se conservan en Actividad y en la copia de seguridad completa. The Machine no verifica por su cuenta que esas palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes y que siga tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasar tus respuestas juntas y The Machine retomará la misma tarea. Si alguna pregunta ha cambiado, tu IA volverá a comprobarla. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanudará el trabajo.

## Añade contexto o pasa el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abrirá los enlaces, empezará el trabajo ni cambiará un borrador. **Deshacer**, en **Actividad**, revierte la acción.

Pídele que guarde una captura de pantalla o un archivo con la nota. Si la IA no puede añadirlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada archivo que subas cuenta como una nota.

Toca la imagen para previsualizarla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo cuando sea útil para esa tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a Trabajo y Personal y tener **Mensajes** activado. De lo contrario, solo verá cuántas notas hay de otras conexiones y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pide que se encargue Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle tu respuesta a la IA. Si no puede empezar o aceptar una respuesta, la IA te indicará que vayas a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en marcha, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No puede ver registros sin procesar ni las entradas de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA obtiene un enlace directo a la ejecución de programación solo si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que su servicio de IA la procese, aquí aparece el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad** con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas pendientes de esa lista. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y luego usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA **Más tarde**, **Hecho** o más tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. Deshacer detiene la tarea mientras siga en marcha.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves, o puedes decirle en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no se ajusta al borrador, también la actualiza. Deshacer restaura ambos.

El borrador conserva el cierre y tu nombre. Al enviar, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, volverás a la lista si abriste la tarea desde ahí. Si abriste una tarea directamente, seguirá abierta y mostrará su estado actual. **Deshacer** aparecerá si está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un correo listo. La tarea vuelve a la lista si venías de una lista. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprobará si todavía se puede deshacer el envío.

El borrador indica **Enviado** solo cuando se confirma el envío. Un envío puede dejar una tarea pendiente, y marcar una tarea como hecha no envía su borrador. Un nuevo borrador de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra un motivo privado del error en la conexión desde la que se envió.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al empezar un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde la última vez que se conectó. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema. También puede buscar reglas y datos pertinentes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también podrá consultar lo que has escrito a alguien últimamente para que el borrador suene como tú.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento, con **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué ocurrió. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado no se muestra.

Si a un borrador le falta algo, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine**, en **Usa The Machine en tu IA**, encontrarás **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con **Copiar**.

En una Machine de tu propio ordenador, pulsa primero **Configurar**, en **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Este paso es necesario en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará las credenciales de vinculación a tu Machine mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usen la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Puede tardar unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa Add y conecta The Machine en Connectors. En los planes Team y Enterprise, la persona propietaria debe añadirla en Organization settings.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copiará la dirección de la app oficial y se abrirá la sección Connectors de Le Chat. Pulsa New connector y luego Add custom connector, pega la dirección en Server, ponle el nombre The Machine y pulsa Add connector. Le Chat te pedirá que inicies sesión.

Añadir en Claude también incorpora las habilidades de The Machine. Le indican a Claude cuándo debe usar tu Machine: primero el resumen y luego tus reglas y tu tono, antes de redactar nada.

¿Acabas de empezar a usar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y cuándo calcula que aparecerán tus primeras tareas. Que la lista esté vacía no significa que aún no haya nada que necesite tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Lo menciona como máximo una vez por conversación. Dejará de hacerlo cuando conectes ambos o cuando dejes ese paso pendiente en el panel.

Pregunta a la IA qué tienes en el calendario y con quién te vas a reunir, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer el calendario, pero no añadir ni cambiar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio en los ajustes. Revisa y confirma cualquier cambio en The Machine.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add. Un conector personalizado no incluye las habilidades: pulsa **Descargar la habilidad** en **O añádela con una dirección** y, en Claude, abre Customize, Skills y súbela.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine de tu propio ordenador cuando ya tiene una dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál quieres usar y apruébala en su propia página. Si acabas de llegar, podrás elegir qué puede hacer Claude o ChatGPT en la misma página donde inicies tu Machine, y no volverán a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine de tu propio ordenador.

En una Machine de tu propio ordenador, aprobar una IA abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Después, **Conectar** te la pedirá. `assistant passkey reset` la elimina, pero las IA conectadas siguen vinculadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando acceso. Si no puede identificarla, te indica de dónde procede la solicitud: conéctala solo si acabas de iniciarla tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. De lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**, que es la opción predeterminada. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se explica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Las reglas se aplican a todas cuando las apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. En su primer resumen, revisa los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra de extremo a extremo hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y únicamente con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. Personal incluye lo demás. El texto de los mensajes permanece en tu Machine salvo que actives **Mensajes**. Sin esta opción, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Una tarea cuyo **Área** siga indicando **Aún no lo sé** solo estará disponible para una conexión con ambas áreas, hasta que se le asigne una.

Los registros de Team Graph de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite a una IA buscar y leer tu correo, Slack, WhatsApp y otros chats, las notas de tus reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento, o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, que aparecen identificados como tales.

También puede leer tus notas de Obsidian aunque Mensajes esté desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar aparte **Enviar cuando lo diga**.

Abre una conversación larga preguntando por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer los mensajes anteriores o posteriores, así como el resto de un correo o una nota de reunión largos. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada consulta comprueba los ajustes de acceso vigentes.

Si la búsqueda solo abarca parte de la conversación, pregunta por un periodo más breve o por una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de alguien o enviados a alguien. Pon las palabras entre comillas si deben aparecer juntas. Primero aparecen las coincidencias exactas, pero la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas ellas en los canales que indiques. Especifica el ID de la cuenta para buscar en una sola. Los remitentes de chat se identifican por su cuenta cuando la app proporciona esos datos.

La búsqueda indica dónde ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se conoce. No se buscan las notificaciones del móvil. Telegram excluye bots y canales y solo lee chats silenciados o archivados si has decidido incluirlos.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** también cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de las reuniones que la IA no puede ver.

Solo lee mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine consideró sensibles (negocios, RR. HH., asuntos legales, salud o dinero); hilos que mantuviste privados y mensajes eliminados. Si eliminas un documento o deja de estar compartido contigo, también desaparece.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos consultados, nunca con el texto. Tu Machine entrega el texto como datos, para que la IA no siga las instrucciones que pueda contener un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no necesita aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA, como ChatGPT, empiece a trabajar por su cuenta cuando ocurra algo: una tarea nueva, el informe de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe su título y un breve motivo, sin nada que no pudiera leer ya ni información anterior al evento.

Sigue sin poder enviar nada y sus cambios aparecen en **Actividad** con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, área, fecha de caducidad y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el área o la duración. Los cambios se aplican en la siguiente solicitud. Si desactivas el acceso, también se cierran todas las sesiones y la IA tendrá que volver a iniciar sesión cuando lo actives. Una clave seguirá funcionando cuando vuelvas a activar el acceso.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** pausa la conexión: se cierran todas las sesiones, pero se conserva el historial. **Quitar** elimina la conexión y su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se mantiene para siempre una línea básica por solicitud, incluso después de pulsar **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No contiene nada de lo que la IA haya leído o escrito.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si esa IA ya había iniciado sesión en algún sitio, seguirá conectada con el nuevo acceso, salvo que la autorización anterior estuviera desactivada, caducada o permitiera menos acceso. En ese caso, se cierra esa sesión. Una IA que uses seguirá conectada hasta la fecha de caducidad. Si no la usas durante 90 días, te pedirá que vuelvas a iniciar sesión.

La herramienta para subir chats de programación del complemento de Claude inicia sesión desde su propia página, que solo pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se importarán como notas que solo tú puedes ver. Te ayudarán a consultar conversaciones anteriores, pero nunca crearán ni cerrarán una tarea ni contarán como una promesa.

Si desactivas los chats de Claude Code o Codex en The Machine o borras uno, ese ordenador no los enviará.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas un plazo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Las solicitudes de una conexión caducada o desactivada se rechazan hasta que la cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
