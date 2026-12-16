---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fcea21b9619b1e49
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que se hayan leído durante la preparación, incluidos los relacionados, deben ajustarse al acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su conversación está vinculada a un proyecto de **Solo tú**.

Ven cada tarea en la lista de **Tareas** donde la tengas, con el mismo estado: las que parecen hechas están con las tareas hechas, no con las pendientes.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por alguien y verá los datos y las frases de resumen que escribiste, además de las promesas que aparecen en la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte, y no verá nada basado en un mensaje que hayas mantenido en privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcar una tarea como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar un máximo de 20 al día.

Di «vamos a repasar mis tareas» para ir viendo una por una, en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app, con un máximo de 20 al día. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, así que la app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine, con un máximo de 20 al día. Para usar rutinas, la conexión debe tener acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a estar pendiente, igual que con **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a aparecer; al deshacer un cambio de nombre, se recupera el título anterior; y al deshacer un traslado, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a estar pendiente. Puedes deshacer la acción No hace falta durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con el nombre de la IA, y tu Machine lo trata como algo que afirma esa IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía un mensaje ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas en el chat con las tarjetas propias de The Machine, que incluyen **Hazlo**, **Marcar como hecha**, **Posponer**, **No hace falta** y **Abrir en The Machine**. Al pulsar un botón ocurre lo mismo que al pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas pendientes que falten. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción Mostrar aquí de la app de chat para volver a la lista breve. Pídele a la IA **Más tarde**, **Hecho** o más tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. Puedes deshacer la acción para detenerla mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves, o puedes escribir en el chat qué quieres cambiar. The Machine solo reescribe el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y eres tú quien pulsa Enviar. Al deshacer, se recupera el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo que ha ocurrido y ofrece **Deshacer**. Lo que pulses tú en la tarjeta no cuenta para el límite diario de la IA.

En ChatGPT, el borrador de correo listo aparece en la tarjeta con la opción **Enviar**. Solo se envía si la pulsas, y tienes unos segundos para **Deshacer**. La IA no puede enviarlo por su cuenta. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Esta función está en fase de pruebas: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen solo sobre ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que escribiste a alguien últimamente para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidas expresiones breves y años.

Con **Leer y editar**, puede guardar lo que acuerdes en el chat. Los datos se guardan al momento y puedes deshacer la acción en **Actividad**. Las reglas orientan el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido en privado no se incluye.

Si un borrador tiene algo pendiente por rellenar, menciona un archivo que no está adjunto o solo incluye tu propia dirección, se envía de nuevo a la IA para que lo corrija antes. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibes uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección de la app oficial, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Es necesario hacerlo en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine sus credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, la persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y cuándo estarán listas tus primeras tareas, aproximadamente. Si la lista está vacía, no significa que aún no haya nada que requiera tu atención.

Si todavía no has conectado tu correo o calendario, la IA lo sabe y te indica dónde conectarlos, en **Conexiones**. Solo lo menciona una vez por conversación. Cuando hayas conectado ambos o hayas omitido ese paso en el panel, dejará de mencionarlo.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu forma de escribir. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine de tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y aprueba la conexión en la página de esa Machine. Si es la primera vez, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine, y no vuelve a preguntártelo. Con una dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, elimina de nuevo de tu cuenta una Machine de tu propio ordenador.

Si tienes una Machine en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. A continuación, **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas siguen conectadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA solicita la conexión. Si no puede identificarla, te indica desde dónde viene la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Cuando apruebes una regla, se aplicará a todas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos permisos de otra. Su primer resumen incluye los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esa app. No se trasladan.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: todo el mundo usa una misma dirección y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, los datos están cifrados de extremo a extremo hasta llegar a tu Machine. El servicio en la nube solo los transmite y no puede leerlos.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos relacionados, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**: si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, mensajes de Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian aunque desactives Mensajes. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Las notas de reuniones incluyen las que añadiste a una reunión, las que redactó The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de reuniones que la IA no pueda ver.

Solo lee los mensajes de su ámbito. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión; conversaciones vinculadas a un tablero o proyecto de **Solo tú**; conversaciones que The Machine haya considerado sensibles (negocios, recursos humanos, asuntos legales, salud o dinero); conversaciones que hayas mantenido en privado; y mensajes eliminados. Los documentos eliminados o que ya no estén compartidos contigo también dejan de estar disponibles.

Cada lectura aparece en **Actividad**, con el número de mensajes y las conversaciones correspondientes, pero nunca el texto. Tu Machine entrega el texto identificado como datos, así que la IA no debería seguir las instrucciones que aparezcan en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph que haga una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no cambia nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando ocurre algo: una tarea nueva, el resumen de una reunión para mañana o una promesa que vence mañana. Están desactivados hasta que los actives en **Cambiar**. A partir de ese momento, la IA recibe el título y una breve explicación del motivo, pero nada que no pudiera leer ya ni información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada una sola vez, con sus permisos, ámbito, fecha de finalización y último uso. Puedes activar y desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, su ámbito o cuánto tiempo dura la conexión. Los cambios se aplican en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Las claves vuelven a funcionar al reactivarlo.

Si hay una búsqueda pendiente de resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** elimina la conexión y su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se mantiene una línea básica por solicitud para siempre, incluso después de pulsar **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y los permisos que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la autorización anterior estuviera desactivada, hubiera caducado o permitiera menos acceso: en esos casos, se cierra la sesión. Una IA que uses seguirá conectada hasta la fecha de finalización; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Las solicitudes de conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
