---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e7903a9f3a54d172
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea durante la preparación, incluidos los mensajes relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregunta quién todavía te debe algo, qué prometiste o qué se resolvió últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión con acceso solo a Trabajo o Personal solo ve esa parte. También quedan fuera las cosas que se basan en un mensaje que mantuviste privado.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o una empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También pueden marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: la página de tarea compartida y tu Fleet también la mostrarán como hecha, igual que cuando la marcas tú. La tarea indica qué IA la ha marcado, para que veas que no has sido tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y pueden marcar como hechas un máximo de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día por acción. Para las rutinas hace falta una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a aparecer; al deshacer un cambio de nombre, recupera el título anterior, y al deshacer un cambio de área, vuelve a la anterior. Al deshacer una promesa, vuelve a abrirse. La opción **Deshacer** para **No hace falta** está disponible durante 5 minutos, igual que en la app.

Igual que en la app, **Deshacer** no puede retirar lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:**, con su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú mismo o permite que una IA conectada envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones, tanto las nuevas como las existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo entero, incluidos De, Para, asunto, mensaje, firma y cualquier respuesta citada. Luego di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya ha respondido a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede indicarte cuándo lo hizo y enlazar la tarea anterior si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, puedes pedirle a la IA que lo deshaga o usar **Deshacer** en **Actividad** o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, vuelve a ser un borrador siempre que el envío no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que indicó. Esas palabras permanecen en **Actividad** y en la copia de seguridad completa. The Machine no verifica por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes para seguir tus instrucciones.

## Responder a sus preguntas

Cuando una tarea necesite una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede enviar tus respuestas juntas y The Machine retoma la misma tarea. Si una pregunta ha cambiado, tu IA vuelve a comprobarlo. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reinicia el trabajo.

## Añadir contexto o pasar trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la lee la próxima vez que prepara esa tarea. No abre los enlaces, empieza el trabajo ni modifica un borrador. **Deshacer**, en **Actividad**, revierte la acción.

Pídele que guarde una captura de pantalla o un archivo con la nota. Si la IA no puede adjuntarlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB, o un PDF, archivo de texto o de Office de hasta 10 MB. Cada archivo que subas cuenta como una nota.

Pulsa la imagen para verla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo si le sirve para esta tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a Trabajo y Personal, con **Mensajes** activado. De lo contrario, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídele que use Claude Code. Con **Leer y editar**, la IA utiliza las mismas instrucciones y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes responderle a la IA. Si no puede empezar o aceptar una respuesta, la IA te dirige a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en curso, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve los registros sin procesar ni las entradas de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a la ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que responda su servicio de IA, aquí se muestra el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecho**, **Posponer**, **No hace falta** y **Abrir en The Machine** en cada una. Los botones hacen lo mismo que pedirle una acción a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas pendientes que falten. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y luego usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA **Más tarde**, **Hecho** u otras tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. **Deshacer** la detiene mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece opciones para hacer cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no encaja con el borrador, también la actualiza. **Deshacer** restaura ambos.

El borrador conserva la despedida y tu nombre. Al enviar, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo has escrito. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un correo listo para enviar. Si venías de una lista, vuelves a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía estás a tiempo de deshacer el envío.

El borrador solo muestra **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea pendiente, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta muestra el motivo privado del error solo en la conexión que envió el correo.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Lo que aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Con **Mensajes** activado, también puede consultar lo que has escrito a alguien últimamente para que el borrador suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento y puedes usar **Deshacer** en **Actividad**. Una regla guía el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Con **Mensajes** activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantengas privado queda fuera.

Si a un borrador le falta algo por rellenar, menciona un archivo que no está adjunto o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA solicita la misma tarea o el mismo borrador dos veces seguidas, recibirás solo uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine**, en **Usa The Machine en tu IA**, aparecen **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine que esté en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa Add y conecta The Machine en Connectors. En los planes Team y Enterprise, el propietario debe añadirla en Organization settings.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copia la dirección de la app oficial y se abre Connectors en Le Chat. Pulsa New connector y luego Add custom connector. Pega la dirección en Server, ponle el nombre The Machine y pulsa Add connector. Después, Le Chat te pedirá que inicies sesión.

Al añadir The Machine en Claude, también se incluyen sus habilidades. Le indican a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo aparecerán tus primeras tareas. Que la lista esté vacía no significa que todavía no haya nada que necesite tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlos, en **Conexiones**. Lo menciona como máximo una vez por conversación. Dejará de hacerlo cuando hayas conectado ambos o hayas apartado ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién vas a reunirte, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer el calendario, pero no añadir ni modificar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajustes. Tú revisas y confirmas cualquier cambio en The Machine.

Para usar una dirección en Claude en su lugar, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add. Un conector personalizado no incluye las habilidades: pulsa **Descargar la habilidad**, debajo de **O añádela con una dirección**, y luego, en Claude, abre Customize, Skills y súbela.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en su propia página. Si es la primera vez, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA que estén en un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que esté en tu propio ordenador.

En una Machine que esté en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas se mantienen. Todavía no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está solicitando la conexión. Si no puede identificarla, indica de dónde procede la solicitud: conecta solo si acabas de iniciarla tú.

Elige lo que puede hacer, **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder; de lo contrario, podrá ver ambas. Luego elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazarla sin enviar nada.

## Cambiar de IA o añadir otra

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Un dato que guardes desde una IA estará disponible para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen abarca los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esas apps. No se transfieren.

La IA con la que chateas y la IA que utiliza tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube retransmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo retransmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas a través de la app oficial muestran **App oficial**.

## Qué puede ver

Una conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas del trabajo, las empresas, los proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Si no lo haces, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite a una IA buscar y leer tus correos, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

Si se trata de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, marcados como tales.

También puede leer tus notas de Obsidian con **Mensajes** desactivado. **Mensajes** está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. **Mensajes** permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Para abrir una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer mensajes anteriores o posteriores, así como el resto de un correo largo o una nota de reunión. También puede seguir una fuente desde una tarea o desde la página de una persona o una empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si la búsqueda solo abarca parte de la conversación, pregunta por un periodo más corto o por una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre ciertas fechas o en mensajes de una persona o dirigidos a ella. Pon entre comillas las palabras que deban aparecer juntas. Los resultados exactos aparecen antes que los menos precisos, y la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas esas conexiones en los canales que hayas indicado. Indica el ID de la cuenta para buscar en una sola. En los chats, los remitentes se identifican por su cuenta cuando la app proporciona esos datos.

La búsqueda indica dónde ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se conoce. No se buscan las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee los chats silenciados o archivados si has elegido incluirlos.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto de **Solo tú**; hilos que The Machine ha considerado sensibles (acuerdos, RR. HH., asuntos legales, salud o dinero); hilos que mantuviste privados; y mensajes eliminados. Los documentos eliminados o que ya no se compartan contigo también dejan de estar disponibles.

Cada lectura aparece en **Actividad** con el número de mensajes y los hilos consultados, nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph que haga una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no espera: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando ocurre algo: una tarea nueva, el informe de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una explicación breve, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Al desactivar un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, área, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar el acceso, el área o la duración. La próxima solicitud usará esos ajustes. Si pones el acceso en **Desactivado**, también finalizan todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives. Una clave vuelve a funcionar al reactivarlo.

Si hay una búsqueda esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejan de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** pausa la IA: finalizan todas las sesiones y se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, también después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No contiene nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, sigue conectada con el nuevo acceso, salvo que la anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, la sesión finaliza. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

La herramienta para subir chats de programación del complemento de Claude inicia sesión en su propia página, que solo pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: los chats de Claude Code y Codex de ese ordenador se importan como notas que solo tú puedes ver. Te ayudan a repasar lo ocurrido, pero nunca crean ni cierran tareas ni cuentan como promesas.

Si los chats de Claude Code o Codex están desactivados en The Machine, o has borrado un chat allí, ese ordenador no los envía.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos), y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, también las rechazadas. Las conexiones que hayan caducado o estén desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
