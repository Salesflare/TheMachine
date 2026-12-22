---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a347fee16fbe064a
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes de equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que muestre tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las solicitudes MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea durante la preparación, incluidos los mensajes relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Verá cada tarea en el mismo lugar que aparece en tu lista de **Tareas**, y con el mismo estado: las que parezcan hechas estarán con las tareas hechas, no con las abiertas.

Pregúntale quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las líneas de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión que solo tenga acceso a Trabajo o Personal verá solo esa parte. También quedará fuera lo que se base en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

Si se lo pides, también puede marcar como hecha una tarea abierta, por ejemplo, «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Hay un límite de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una por una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un límite de 20 al día por acción. No hace falta, Renombrar y Mover se registran como cambios, así que tu app de IA puede pedirte confirmación primero.

También puede marcar una promesa como cumplida o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un límite de 20 al día por acción. Para las rutinas, la conexión debe tener acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, donde puedes **Deshacerlo**. Al deshacer una tarea marcada como hecha, se vuelve a abrir, igual que al usar **Deshacer** en la app. Si deshaces un aplazamiento, vuelve a aparecer; si deshaces un cambio de nombre, se recupera el título anterior; y si deshaces un traslado, vuelve a su ubicación anterior. Al deshacer una promesa, se vuelve a abrir. Puedes deshacer «No hace falta» durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que una página de tarea compartida o tu Fleet ya hayan visto. Nunca fusionan, eliminan ni comparten registros. Lo que guardan se marca como **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú, o da permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Está desactivado en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat, también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que muestre o lea el correo completo, incluidos el remitente, el destinatario, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta durante los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese mismo correo desde la misma cuenta y a los mismos destinatarios, la IA puede indicarte cuándo lo hizo y enlazar la tarea anterior si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en Actividad o en el chat de la tarea. Si quitas a la IA el permiso para enviar el correo, este vuelve a ser un borrador siempre que el envío no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas** en Notificaciones controla dónde se te avisa de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que comunicó. Esas palabras permanecen en Actividad y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes para seguir tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregúntale a tu IA qué falta y responde en el mismo chat. Con **Leer y editar**, puede pasar tus respuestas juntas y The Machine retoma la misma tarea. Si una pregunta ha cambiado, tu IA vuelve a comprobarlo. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanuda el trabajo.

## Añade contexto o pasa trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1.500 caracteres cada una, incluidos los enlaces. La nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, inicia el trabajo ni modifica un borrador. **Deshacer** en **Actividad** revierte el cambio.

Pídele que guarde una captura de pantalla o un archivo con la nota. Si la IA no puede pasárselo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada archivo que subas cuenta como una nota.

Toca la imagen para previsualizarla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo si le resulta útil para esa tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer las notas de otras conexiones, necesita acceso a Trabajo y Personal, con **Mensajes** activado. De lo contrario, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídele que se la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle la respuesta a la IA. Si no puede empezar o aceptar una respuesta, la IA te dirige a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si se está ejecutando un trabajo de programación, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve los registros sin procesar ni las entradas de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

Una IA recibe un enlace directo a la ejecución de programación solo si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Cuando una tarea esté esperando a su servicio de IA, aquí mostrará el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, donde puedes **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas pendientes que falten. El recuento indica cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA **Más tarde**, **Hecho** u otras tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. Deshacer detiene la tarea mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no coincide con el borrador, también la actualiza. Deshacer revierte ambos cambios.

El borrador conserva la despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, esta permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. Si venías de una lista, volverás a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía se puede deshacer el envío.

El borrador solo muestra **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo en la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del error a la conexión que envió el correo.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen solo de ese tema. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que has escrito últimamente a alguien para que el borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que resolváis en el chat. Los datos se guardan al instante y aparecen en **Actividad**, donde puedes **Deshacerlos**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué ocurrió. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido privado queda fuera.

Si a un borrador le falta algo, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine**, en **Usa The Machine en tu IA**, aparecen **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar** debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Esto es necesario con cualquiera de las dos opciones. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admita la versión 2 del protocolo de vinculación, enviará a tu Machine la credencial de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Tu Machine configurará automáticamente su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa Add y conecta The Machine en Connectors. En los planes Team y Enterprise, una persona propietaria debe añadirla en Organization settings.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copiará la dirección oficial de la app y se abrirá Connectors en Le Chat. Pulsa New connector y luego Add custom connector, pega la dirección en Server, ponle el nombre The Machine y pulsa Add connector. Le Chat te pedirá que inicies sesión.

Añadir en Claude también incluye las habilidades de The Machine. Le indican a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu forma de expresarte.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y aproximadamente cuándo aparecerán tus primeras tareas. Que la lista esté vacía en ese momento no significa que no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y te indica dónde conectarlo en **Conexiones**. Solo lo menciona una vez por conversación. Dejará de hacerlo cuando conectes ambos o apartes ese paso en el panel.

Pregúntale a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregúntale a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio en los ajustes. Revisa y confirma cualquier cambio en The Machine.

Para usar una dirección en Claude, abre Customize y luego Connectors, pulsa + Add y después Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add. Un conector personalizado no incluye las habilidades: pulsa **Descargar la habilidad** debajo de **O añádela con una dirección** y, en Claude, abre Customize, Skills y súbela.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Instalar.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y selecciona OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. ¿Es la primera vez? En la misma página donde inicias tu Machine, eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde esté instalada tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas permanecen conectadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está solicitando el acceso. Si no puede identificarla, muestra el origen de la solicitud: conéctala solo si acabas de iniciar este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. De lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica más arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos permisos de otra. Su primer resumen revisa los últimos 7 días.

Tus chats en Claude o ChatGPT permanecen en esa app. No se transfieren.

La IA con la que chateas y la IA que ejecuta tu Machine son cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca guarda lo que dicen.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página y con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen de equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Sin esta opción, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que conserva tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento, o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta e indica la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian aunque Mensajes esté desactivado. Mensajes está desactivado hasta que lo actives en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Para abrir una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer mensajes anteriores o posteriores, así como el resto de un correo largo o de una nota de reunión. También puede seguir una fuente de una tarea o de la página de una persona o empresa. Cada lectura comprueba los ajustes de acceso vigentes.

Si la búsqueda solo abarca una parte de la conversación, pregunta por un intervalo de fechas más breve o por una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre unas fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Primero se muestran las coincidencias exactas y luego las menos precisas. La IA también puede encontrar mensajes por su significado.

Si varias conexiones usan la misma dirección de correo, la búsqueda incluye todas las que haya en los canales que indiques. Para buscar solo en una, indica el ID de la cuenta. En los chats, los remitentes se identifican por su cuenta cuando la app proporciona esos datos.

La búsqueda indica dónde ha buscado y hasta qué fecha se habían leído los datos de la cuenta, si se sabe. No busca en las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee los chats silenciados o archivados si has elegido incluirlos.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto de **Solo tú**, hilos que The Machine haya considerado sensibles (negocios, recursos humanos, asuntos legales, salud o dinero), hilos que hayas mantenido privados y mensajes eliminados. También desaparecen los documentos eliminados o que ya no se hayan compartido contigo.

Cada lectura aparece en **Actividad** con el número de mensajes y los hilos consultados, nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph que haga una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se ponga en marcha por su cuenta cuando ocurre algo: una tarea nueva, un informe para una reunión del día siguiente o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibirá el título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, donde puedes **Deshacer**. Al desactivar un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, una sola vez, con sus permisos, área, fecha de vencimiento y último uso. Desde ahí puedes activar o desactivar **Mensajes**. Pulsa **Cambiar** para modificar sus permisos, el área o la duración. Los cambios se aplican en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives otra vez. Una clave vuelve a funcionar al reactivarla.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de enviar las respuestas. Al desactivar el acceso, impides que esas respuestas compartan tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Cada solicitud deja una línea básica que se conserva para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y los permisos que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva aprobación sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos: en esos casos, se cerrará la sesión. Una IA que uses seguirá conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

El cargador de chats de programación del complemento de Claude inicia sesión en su propia página, donde solo te pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** en esa opción y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se añadirán como notas que solo tú puedes ver. Te ayudarán a consultar lo ocurrido, pero nunca crearán ni cerrarán tareas ni contarán como promesas.

Si los chats de Claude Code o Codex están desactivados en The Machine o has borrado allí un chat, ese ordenador no los envía.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Las conexiones desactivadas o caducadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
