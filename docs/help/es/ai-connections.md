---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 4827f09f4344dd23
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las instrucciones de MCP también pueden mostrarlas como comandos de barra diagonal. Cada mensaje que lea durante la preparación, incluidos los relacionados, debe ajustarse al acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea en la lista de **Tareas** donde la tengas, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las abiertas.

Pregúntale quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Si preguntas por una persona, verá los datos y las frases de resumen que escribiste, y las promesas de la página de esa persona.

Con **Mensajes** activado, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se resolvió una promesa. Una conexión limitada solo a Trabajo o Personal verá esa parte y nada basado en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó para que sepas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Además, solo puede marcar 20 al día como máximo.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día por acción. No hace falta, Renombrar y Mover se marcan como cambios, así que la app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día por acción. Las rutinas requieren una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad** con **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a estar abierta, igual que con **Deshacer** en la app. Deshacer una tarea pospuesta la recupera, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su sitio. Deshacer una promesa vuelve a abrirla. Puedes deshacer No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Las IA nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** y seguido de su nombre. Tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador espera a que lo apruebes. Pulsa **Enviar** tú, o permite que una IA conectada envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Está desactivado en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo entero, incluidos el remitente, el destinatario, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no puede mostrarse completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede mostrarte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en Actividad o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, vuelve a ser un borrador siempre que el envío no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos sobre cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar el envío aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que comunicó. Esas palabras permanecen en Actividad y en la copia de seguridad completa. The Machine no verifica por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes para que siga tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregúntale a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede enviar tus respuestas juntas y The Machine retoma la misma tarea. Si una pregunta ha cambiado, tu IA vuelve a comprobarlo. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reinicia el trabajo.

## Añade contexto o pasa el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, no empieza el trabajo ni modifica un borrador. **Deshacer**, en **Actividad**, revierte la acción.

Pídele que guarde una captura de pantalla o un archivo con la nota. Si la IA no puede adjuntarlo, sigue su enlace y selecciona **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un PDF, archivo de texto o de Office de hasta 10 MB. Cada archivo subido cuenta como una nota.

Toca la imagen para previsualizarla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo si resulta útil para esta tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a Trabajo y Personal, con **Mensajes** activado. De lo contrario, solo verá cuántas notas hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídele que use Claude Code. Con **Leer y editar**, la IA utiliza el mismo resumen y ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle la respuesta a la IA. Si no puede empezar o recibir una respuesta, la IA te indica que vayas a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en curso, cómo fue la última preparación o si ha funcionado un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve registros sin procesar ni datos de entrada de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a la ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que responda su servicio de IA, aquí aparece el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Al pulsar un botón, se hace lo mismo que al pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad** con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas que falten de esa sección. Los recuentos indican cuántas tareas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y después usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA las tareas de **Más tarde**, **Hecho** o más tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. Deshacer detiene el proceso mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres modificar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no encaja con el borrador, también la actualiza. Deshacer restaura ambos.

El borrador de correo conserva el cierre y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta busca cambios al abrir una tarea o volver al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. Si venías de una lista, la tarea vuelve a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía estás a tiempo de deshacer el envío.

El borrador indica **Enviado** solo cuando se confirma el envío. El envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del error en la conexión que hizo el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Con **Mensajes** activado, también puede ver lo que has escrito últimamente a alguien para que el borrador que le envíe suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que decidas en el chat. Los datos se guardan de inmediato, y puedes usar **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Con **Mensajes** activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido privado queda fuera.

Si a un borrador le falta algo, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine que tengas en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Necesitas hacer esto con cualquiera de las dos opciones. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine sus credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

Tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, el propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y aproximadamente cuándo estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que no haya nada que necesite tu atención.

Si aún no has conectado el correo o el calendario, la IA lo sabe y puede indicarte dónde conectarlos en **Conexiones**. Solo lo menciona una vez por conversación. Deja de hacerlo cuando conectes ambos o descartes ese paso en el panel.

Pregúntale a la IA qué hay en tu calendario y con quién tienes reuniones, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer tu calendario, pero no añadir ni modificar eventos.

Pregúntale a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajustes. Revisas y confirmas cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero el resumen, y luego tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar**, junto a **Habilidad de Claude**. En Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y después Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y después Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine que tengas en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y apruébala en su propia página. ¿Es la primera vez? Elige lo que Claude o ChatGPT puede hacer en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. La opción **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, elimina de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine que tengas en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde esté tu Machine y añade una clave de acceso. Después, **Conectar** te la pedirá. `assistant passkey reset` la elimina; las IA conectadas siguen vinculadas. Todavía no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA solicita la conexión. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazarla sin darle acceso.

## Cambia de IA o añade otra

Puedes cambiar de IA, pero tu Machine sigue siendo la misma. Usa varias IA a la vez o cámbiate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos permisos de otra. El primer resumen consulta los últimos 7 días.

Tus chats de Claude o ChatGPT permanecen en esas apps. No se transfieren.

La IA con la que chateas y la IA que ejecuta tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Si no lo haces, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Team Graph de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF, páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, indicados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Abre una conversación larga preguntando por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer mensajes anteriores o posteriores, así como el resto de un correo largo o de una nota de reunión. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si una búsqueda solo abarca parte de una conversación, pregunta por un intervalo de fechas más corto o por una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Primero aparecen las coincidencias exactas, pero la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas las conexiones de los canales que hayas indicado. Indica el ID de la cuenta para buscar en una sola. Los remitentes de chats se identifican por su cuenta cuando la app proporciona esa información.

La búsqueda indica dónde se realizó y hasta qué fecha se leyeron los datos de la cuenta, si se sabe. No busca notificaciones del móvil. Telegram excluye los bots y canales, y solo lee los chats silenciados o archivados si los has incluido.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** también cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee mensajes de su ámbito. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine considera confidenciales (negocios, RR. HH., asuntos legales, salud y dinero), hilos que hayas mantenido privados y mensajes eliminados. También desaparecen los documentos eliminados o que ya no se compartan contigo.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph de una IA con **Leer y editar** quedan pendientes de tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando sucede algo: una tarea nueva, un informe de reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Sigue sin poder enviar nada, y sus cambios aparecen en **Actividad** con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada, una sola vez, con sus permisos, ámbito, fecha de caducidad y último uso. Puedes activar o desactivar **Mensajes** desde ahí mismo. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. La próxima solicitud usará los nuevos ajustes. El acceso **Desactivado** también finaliza todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo reactives. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Al desactivar el acceso, impides que se compartan tus datos en esas respuestas. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes permanecen en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** la pausa: finalizan todas las sesiones, pero se conserva su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo se hizo, qué conexión la realizó, el tipo de solicitud, el resultado y los permisos que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva autorización sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la autorización anterior estuviera desactivada, caducada o tuviera menos permisos. En esos casos, se cerrará esa sesión. Una IA que uses seguirá conectada hasta la fecha de caducidad; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre y elige los permisos y la duración (1 año, salvo que elijas menos). Después, pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
