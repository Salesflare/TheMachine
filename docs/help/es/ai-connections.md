---
title: Conecta otras IA
area: connections
summary: Permite que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con **Leer y editar**, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0927f27de21d7e5f
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que te muestre tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea al prepararse, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregúntale quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se resolvió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte. No verá lo que se basa en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «Marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Además, hay un límite de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «Pospón la de la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app, con un límite de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que la app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como innecesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine, con un límite de 20 al día por acción. Para las rutinas hace falta una conexión que pueda ver tanto Trabajo como Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, donde puedes **Deshacerlo**. Si deshaces una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Si deshaces un aplazamiento, la tarea vuelve a aparecer; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un traslado, vuelve a su ubicación anterior. Si deshaces una promesa, vuelve a abrirse. Puedes deshacer la acción **No hace falta** durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la marca **IA:** y su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción para ella.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú o permite que una IA conectada envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, abre **Apps**, pulsa **Cambiar** en la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat, también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo completo, incluidos el remitente, el destinatario, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, dile «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, revísalo de nuevo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese mismo correo desde la misma cuenta y a los mismos destinatarios, la IA puede mostrarte cuándo lo hizo y enlazar a la tarea anterior si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en Actividad o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, volverá a ser un borrador siempre que el envío no haya empezado. Cada conexión puede tener hasta cinco envíos en cola por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y las palabras que indicó. Esas palabras se quedan en Actividad y en la copia de seguridad completa. The Machine no verifica por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes y que siga tus instrucciones.

## Responder a sus preguntas

Cuando una tarea necesite una respuesta, pregúntale a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasarle tus respuestas a The Machine, que retomará la misma tarea. Si una pregunta ha cambiado, tu IA lo comprobará. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanudará el trabajo.

## Añadir contexto o pasar trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, empieza a trabajar ni modifica un borrador. **Deshacer** en **Actividad** revierte la acción.

Pídele que guarde una captura de pantalla o un archivo con la nota. Si la IA no puede pasarlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada archivo que subas cuenta como una nota.

Pulsa la imagen para previsualizarla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo cuando ayude con esa tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que ha guardado mientras siga teniendo acceso a la tarea. Para leer las notas de otras conexiones, necesita acceso tanto a Trabajo como a Personal y tener **Mensajes** activado. Si no, solo verá cuántas notas hay de otras conexiones y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídele que use Claude Code. Con **Leer y editar**, la IA utiliza el mismo resumen y ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes responderle a la IA. Si no se puede iniciar un trabajo o responder a una pregunta, la IA te llevará a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en curso, cómo fue la última preparación o si un paso o envío funcionó. La IA puede leer resultados recientes de The Machine. No ve registros sin procesar ni entradas de herramientas. Puede llevarte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a una ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando al servicio de IA, aquí aparece el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA, con los mismos límites. Cada cambio aparece en **Actividad** y se puede **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las demás tareas en espera. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción Mostrar aquí de tu app de chat para volver a la lista breve. Si el resultado no incluye lo que buscas, pídele a la IA **Más tarde**, **Hecho** u otras tareas.

**Hazlo** inicia la tarea, igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. Puedes deshacer la acción para detenerla mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no corresponde al borrador, también la actualiza. Al deshacer, se restauran ambos.

El borrador de correo conserva el cierre y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, volverás a la lista si abriste la tarea desde allí. Si solo abriste una tarea, seguirá abierta y mostrará su estado actual. **Deshacer** aparecerá cuando esté disponible. La tarjeta comprueba si hay cambios al abrir una tarea o volver al chat.

En ChatGPT, pulsa **Enviar** para enviar un correo listo. Si venías de una lista, volverás a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si aún queda tiempo para deshacer el envío.

El borrador solo indica **Enviado** cuando se confirma el envío. El envío puede dejar una tarea pendiente, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del fallo en la conexión desde la que se envió.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al empezar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que has escrito a alguien últimamente para que el borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda enseguida y puedes **Deshacer** en **Actividad**. Una regla guía el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá lo que mantuviste privado.

Si a un borrador le falta algo, menciona un archivo que no tiene o solo incluye tu propia dirección, volverá a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine**, en **Usa The Machine en tu IA**, aparecen **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**. En **O añádela con una dirección** están la dirección de la app oficial, válida para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con **Copiar**.

En una Machine que tengas en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Hace falta hacerlo con cualquiera de las dos opciones. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa Add y conecta The Machine en Connectors. En los planes Team y Enterprise, una persona propietaria debe añadirla en Organization settings.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copiará la dirección de la app oficial y se abrirá Connectors en Le Chat. Pulsa New connector y luego Add custom connector. Pega la dirección en Server, ponle el nombre The Machine y pulsa Add connector. Le Chat te pedirá que inicies sesión.

Al añadir The Machine en Claude, también se añaden sus habilidades. Le indican a Claude cuándo usar tu Machine: primero el resumen, y tus reglas y tu estilo antes de redactar nada.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en su primera revisión y cuándo calcula que tendrás tus primeras tareas. Si la lista está vacía, no significa que todavía no haya nada que requiera tu atención.

Si aún no has conectado el correo o el calendario, la IA lo sabe y te indica dónde hacerlo en **Conexiones**. Solo lo menciona una vez por conversación como máximo. Cuando conectas ambos o descartas ese paso en el panel, deja de mencionarlo.

Pregunta a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregúntale qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio en los ajustes. Revisa y confirma los cambios en The Machine.

Para usar una dirección en Claude en su lugar, abre Customize y luego Connectors, pulsa + Add y después Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y después Add. El conector personalizado no incluye las habilidades: pulsa **Descargar la habilidad**, debajo de **O añádela con una dirección**, y luego, en Claude, abre Customize, Skills y súbela.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine en tu propio ordenador, una vez que tenga una dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. ¿Es la primera vez que usas la app? En la misma página donde inicias tu Machine, eliges lo que Claude o ChatGPT pueden hacer. No volverán a preguntarte. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine que tengas en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde tengas la Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas seguirán conectadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA solicita el acceso. Si no puede identificarla, te muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige lo que puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. De lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambiar o añadir una IA

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o cambia a otra: conéctala siguiendo los pasos anteriores y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y la duración. Una IA nueva nunca hereda estas opciones de otra. En su primer resumen se revisan los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que ejecuta tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube retransmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo retransmite los datos y no puede leerlos.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el nivel de acceso que elijas. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, tus contactos del trabajo, empresas y proyectos, y el resumen del equipo de tu Fleet de trabajo. Personal incluye lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un PDF o archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives, en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. **Mensajes** permite que la IA lea. Para enviar un borrador aprobado, hace falta activar por separado **Enviar cuando lo diga**.

Para abrir una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje junto con las respuestas cercanas y puede leer los mensajes anteriores o posteriores, así como el resto de un correo o una nota de reunión largos. También puede seguir una fuente desde una tarea o la página de una persona o empresa. Cada lectura comprueba los ajustes de acceso actuales.

Si la búsqueda solo abarca parte de la conversación, pregunta por un intervalo de fechas más corto o una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Primero aparecen las coincidencias exactas, seguidas de resultados menos precisos. La IA también puede encontrar mensajes por su significado.

Si varias conexiones usan la misma dirección de correo, la búsqueda incluye todas las que haya en los canales que hayas indicado. Especifica el ID de la cuenta para buscar en una sola. Los remitentes de los chats se identifican por su cuenta cuando la app proporciona esa información.

La búsqueda indica dónde buscó y hasta qué fecha se habían leído los datos de la cuenta, si se conoce. No busca en las notificaciones del móvil. Telegram excluye los bots y canales, y solo lee chats silenciados o archivados si has dado permiso.

Las notas de reuniones son las que hayas añadido a una reunión, las que haya escrito The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** también cuenta como notas. Las transcripciones nunca se envían, y tampoco las notas de reuniones que la IA no pueda ver.

Solo lee mensajes de su ámbito. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto de **Solo tú**, hilos que The Machine haya considerado sensibles (negocios, RR. HH., asuntos legales, salud o dinero), hilos que hayas mantenido privados y mensajes eliminados. Los documentos eliminados o que ya no se compartan contigo tampoco están disponibles.

Cada lectura aparece en su **Actividad** con el número de mensajes y los hilos consultados, pero nunca con el texto. Tu Machine entrega el texto como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios que una IA con **Leer y editar** haga en Graph esperarán tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como innecesaria no requiere aprobación: no modifica nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar por su cuenta cuando ocurre algo, como la creación de una tarea, un resumen para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, donde puedes **Deshacer**. Al desactivar un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA que se haya conectado, junto con su acceso, ámbito, fecha de caducidad y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. Los cambios se aplican en la siguiente solicitud. Al poner el acceso en **Desactivado**, también se cierran todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Al desactivar el acceso, se evita que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** pausa la IA: se cierran todas las sesiones y se conserva su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se conserva para siempre una línea breve por solicitud, incluso después de pulsar **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso disponible. No incluye nada de lo que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En ese caso, la sesión se cerrará. Una IA que uses seguirá conectada hasta la fecha de caducidad. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

El cargador de chats de programación del complemento de Claude inicia sesión desde su propia página, donde solo se pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se importan como notas que solo tú puedes ver. Te ayudan a consultar lo ocurrido, pero nunca crean ni cierran tareas ni cuentan como promesas.

Si los chats de Claude Code o Codex están desactivados en The Machine, o has borrado un chat allí, ese ordenador no los enviará.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Todas las solicitudes quedan registradas, incluso las rechazadas. Se rechaza cualquier conexión caducada o desactivada hasta que la cambies. Tu Machine solo conserva una huella de cada inicio de sesión, así que una copia de sus datos no permite acceder.
