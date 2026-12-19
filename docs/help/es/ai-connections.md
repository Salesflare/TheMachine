---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 41d7e3dd9e77d005
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Cada mensaje que lea la preparación, incluidos los mensajes relacionados, debe ajustarse al acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

La IA ve cada tarea en la lista de **Tareas** donde aparece, con el mismo estado: las que parecen hechas se muestran con las tareas hechas, no con las pendientes.

Pregúntale quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregúntale por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión solo de Trabajo o Personal verá únicamente esa parte, y no verá nada que se base en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también podrá añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También podrá marcar como hecha una tarea pendiente cuando se lo pidas, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: una página de tarea compartida y tu Fleet también la mostrarán como hecha, igual que cuando la marcas tú. La tarea indica qué IA la ha marcado para que veas que no has sido tú. No podrá marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Hay un límite de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas de una en una, en el orden de **Para ti**, con cada borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal cuando se lo pidas, por ejemplo: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un límite de 20 al día por acción. No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como algo que no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un límite de 20 al día por acción. Las rutinas necesitan una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, se vuelve a abrir, igual que con **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a aparecer; al deshacer un cambio de nombre, recupera el título anterior; y al deshacer un cambio de área, vuelve a la anterior. Al deshacer una promesa, se vuelve a abrir. En No hace falta, puedes deshacer la acción durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. La IA nunca combina, elimina ni comparte registros. Lo que guarda aparece marcado con **IA:** y su nombre, y tu Machine lo trata como una afirmación de la IA, nunca como una instrucción tuya.

Un borrador espera a que lo apruebes. Pulsa **Enviar** tú misma o dale permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, entra en **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones nuevas y existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo completo, incluidos el remitente, los destinatarios, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya ha respondido a ese correo exacto, desde la misma cuenta y a los mismos destinatarios, la IA puede indicarte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en Actividad o en el chat de la tarea. Si le quitas a la IA el acceso para enviar el correo, vuelve a ser un borrador siempre que el envío aún no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas** en Notificaciones controla dónde recibes avisos de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que ha indicado. Esas palabras se conservan en Actividad y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes y que siga tus instrucciones.

## Responder a sus preguntas

Cuando una tarea necesita una respuesta, pregunta a tu IA qué falta y responde en el mismo chat. Con **Leer y editar**, puede devolver juntas tus respuestas y The Machine retoma la misma tarea. Si una pregunta ha cambiado, la IA vuelve a comprobarlo. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanudará el trabajo.

## Añadir contexto o pasar trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, inicia el trabajo ni modifica un borrador. **Deshacer** en **Actividad** revierte la acción.

Pídele que guarde una captura de pantalla o un archivo con la nota. Si la IA no puede adjuntarlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada archivo que subas cuenta como una nota.

Toca la imagen para verla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo cuando sea útil para esta tarea. Los archivos privados no se incluyen en los correos salientes.

Una IA conectada puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a Trabajo y Personal y tener **Mensajes** activado. Si no, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pide que la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle tu respuesta a la IA. Si no puede iniciarse o recibir una respuesta, la IA te dirige a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en curso, cómo ha ido la última preparación o si se ha completado un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve registros sin procesar ni entradas de herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a la ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Una tarea que está esperando a su servicio de IA muestra aquí el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver las tareas pendientes de otros que falten en el resultado. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y usa la opción Mostrar aquí de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pide a la IA **Más tarde**, **Hecho** o más tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine, no se envía nada. Puedes deshacerlo para detenerla mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no se ajusta al borrador, también la actualiza. Deshacer restaura ambos.

El borrador de correo conserva el cierre y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas una frase exacta, The Machine la conserva tal como la escribiste. Vuelve a leer el nuevo borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, volverás a la lista si abriste la tarea desde allí. Si abriste una sola tarea, seguirá abierta y mostrará su estado actual. **Deshacer** estará disponible si corresponde. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un correo listo. Si llegaste desde una lista, volverás a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía queda tiempo para deshacer el envío.

El borrador indica **Enviado** solo cuando se confirma el envío. Un envío puede dejar la tarea pendiente, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra un motivo privado del fallo en la conexión desde la que se envió.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Lo que aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen solo sobre ese tema. También puede buscar reglas y datos pertinentes en **Aprendizaje** y leer cómo escribes en cada canal. Si **Mensajes** está activado, también puede consultar lo que has escrito a alguien últimamente para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan enseguida y puedes usar **Deshacer** en **Actividad**. Una regla guía el trabajo de tu Machine, así que queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué resultado tuvo. Si **Mensajes** está activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido privado no se incluye.

Un borrador al que le falte completar algo, un archivo que mencione pero no tenga, o que solo incluya tu propia dirección se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine que tengas en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta. Comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Hace falta en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, la persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo calcula que estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que aún no haya nada que requiera tu atención.

Si todavía no has conectado tu correo o calendario, la IA lo sabe y te indica dónde hacerlo en **Conexiones**. Solo lo menciona una vez por conversación. Deja de hacerlo cuando hayas conectado ambos o hayas pospuesto ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién vas a reunirte, o di «léeme el resumen» para escuchar una versión breve del resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio de ajustes. Revisas y confirmas cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen, después tus reglas y tu forma de expresarte antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude** y, después, en Claude abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, luego, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, es posible que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir los servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. ¿Es la primera vez? Eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine, y no volverá a preguntarte. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine que tengas en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde tengas Machine y añade una clave de acceso. Después, **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas no se desconectan. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está intentando conectarse. Si no puede identificarla, indica de dónde procede la solicitud. Conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a cuál puede acceder; de lo contrario, podrá ver ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambiar o añadir una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o cambia a otra: conéctala como se ha indicado y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos ajustes de otra. Su primer resumen abarca los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esa app. No se trasladan.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo va cifrado hasta tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, una IA que se haya conectado mediante la app oficial muestra **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine salvo que actives **Mensajes**. Si no, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA y los marca como tales.

También puede leer tus notas de Obsidian aunque Mensajes esté desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Para abrir una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer mensajes anteriores o posteriores y el resto de un correo largo o de una nota de reunión. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si una búsqueda solo abarca parte de la conversación, pregunta por un intervalo de fechas más corto o por una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Primero aparecen las coincidencias exactas, pero la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas en los canales que hayas indicado. Especifica el ID de la cuenta para buscar en una sola. Los remitentes de chat coinciden por la identidad de su cuenta cuando la app la proporciona.

La búsqueda indica dónde ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se sabe. No se buscan las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee los chats silenciados o archivados si los has incluido.

Las notas de reuniones incluyen las que hayas añadido a una reunión, las que haya escrito The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como nota. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto de **Solo tú**; hilos que The Machine haya considerado sensibles (negocios, RR. HH., asuntos legales, salud o dinero); hilos que hayas mantenido privados; y mensajes eliminados. Si un documento se ha eliminado o ya no está compartido contigo, también deja de estar disponible.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos consultados, nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o indicar que no hace falta no espera: no modifica nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando ocurre algo: una tarea nueva, un resumen para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Después, la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Sigue sin poder enviar nada, y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, una sola vez, junto con su acceso, área, fecha de finalización y último uso. Desde ahí mismo puedes activar o desactivar **Mensajes**. Pulsa **Cambiar** para modificar su acceso, el área a la que puede acceder o cuánto tiempo dura. Se aplicará en la siguiente llamada. El acceso **Desactivado** también finaliza todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando se vuelva a activar.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las llamadas, incluso las rechazadas. **Desactivar ahora** pausa la IA: finaliza todas las sesiones y conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada llamada durante 90 días. Se guarda para siempre una línea básica por llamada, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de llamada, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que el acceso anterior estuviera desactivado, hubiera caducado o permitiera menos: en ese caso, esa sesión se cierra. Las IA que uses seguirán conectadas hasta la fecha de finalización. Si no usas una durante 90 días, tendrás que volver a iniciar sesión.

El cargador de chats de programación del complemento de Claude inicia sesión en su propia página, que solo pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se importan como notas que solo tú puedes ver. Te ayudan a revisar lo ocurrido, pero nunca crean ni cierran tareas ni cuentan como promesas.

Si los chats de Claude Code o Codex están desactivados en The Machine o has borrado un chat allí, ese ordenador no los envía.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las llamadas, incluso las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella de cada sesión, así que una copia de sus datos no permite acceder.
