---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph, y que, con Leer y editar, añadan tareas, las pospongan o las marquen como hechas, y hagan cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6ed5a55bdcc06b17
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos con barra. Todos los mensajes que se lean al preparar la respuesta, incluidos los relacionados, deben respetar el acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Verán cada tarea en la lista **Tareas** donde la tengas, con el mismo estado: las que parezcan hechas estarán con las tareas hechas, no con las pendientes.

Pregunta quién te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verán los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verán lo que tu Machine escribió a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión que solo tenga acceso a Trabajo o Personal verá únicamente esa parte. No verá nada basado en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También pueden marcar como hecha una tarea pendiente si se lo pides, por ejemplo, «marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: también aparecerá hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la ha marcado, para que sepas que no has sido tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Hay un límite de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas: «pospón la factura hasta el lunes». Cada acción funciona como su botón en la app, con un límite de 20 al día por acción. No hace falta, Renombrar y Mover se marcan como cambios, para que tu app de IA pueda pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un límite de 20 al día por acción. Para las rutinas hace falta una conexión que tenga acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer un aplazamiento la recupera, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su ubicación anterior. Deshacer una promesa la vuelve a abrir. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Al igual que en la app, Deshacer no revierte lo que ya hayan visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la etiqueta **IA:** y su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas de The Machine, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, y **Abrir en The Machine**. Un botón hace lo mismo que pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver las tareas pendientes restantes en el resultado. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción Mostrar aquí de tu app de chat para volver a la lista breve. Pídele a la IA **Más tarde**, **Hecho** o más tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. Deshacer la detiene mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine reescribe solo el texto del borrador y te muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y tú sigues siendo quien pulsa Enviar. Deshacer recupera el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y ofrece **Deshacer** en ese mismo lugar. Tus propios clics en la tarjeta no cuentan para el límite diario de la IA.

En ChatGPT, los borradores de correo listos aparecen en la tarjeta con **Enviar**. Solo se envían cuando pulsas el botón, y tienes unos segundos para **Deshacer**. La propia IA no puede enviar. En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al iniciar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que has escrito últimamente a alguien, para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda de inmediato, y puedes usar **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que queda pendiente en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá nada que hayas mantenido privado.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** aparecen la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Necesitas hacer esto con cualquiera de las dos opciones. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará las credenciales de vinculación a tu Machine mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, la persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y aproximadamente cuándo aparecerán tus primeras tareas. Que la lista esté vacía en ese momento no significa que no haya nada que requiera tu atención.

Si aún no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Solo lo menciona una vez por conversación. Deja de hacerlo cuando hayas conectado ambos o hayas descartado ese paso en el panel.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero el resumen, y después tus reglas y tu estilo antes de redactar. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y, después, pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en la página de la propia Machine. Si es la primera vez, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine, y no vuelve a preguntártelo. Con una dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine que esté en tu propio ordenador.

En una Machine de tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobar desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Después, **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina, pero las IA conectadas se mantienen. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está intentando conectarse. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver; si no, tendrá acceso a ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambiar o añadir una IA

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Un dato que guardes desde una IA también estará disponible para la siguiente. Cuando apruebes una regla, se aplicará a todas.

Con cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda esas opciones de otra. Su primer resumen abarca los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esas apps. No se trasladan.

La IA con la que chateas y la IA que utiliza tu Machine son cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que utiliza ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todo el mundo y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo va cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran la etiqueta **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no lo activas, una IA solo verá el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, identificados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo puede leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Busca por palabras clave cuando la búsqueda por significado no está disponible o tarda demasiado.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se comparten: los códigos de un solo uso y los enlaces de inicio de sesión, los hilos vinculados a un tablero o proyecto **Solo tú**, los hilos que The Machine consideró sensibles (negocios, RR. HH., asuntos legales, salud y dinero), los hilos que mantuviste privados y los mensajes eliminados. Los documentos eliminados o que ya no estén compartidos contigo también desaparecen.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos correspondientes, nunca con el texto. Tu Machine entrega el texto identificado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere confirmación: no modifica nada en tu Graph y **Deshacer** lo revierte.

## Eventos

**Eventos** permite que una IA como ChatGPT se inicie por su cuenta cuando ocurre algo: una tarea nueva, el resumen de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, una sola vez, con sus permisos, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, el área o la duración. La siguiente solicitud usará los nuevos ajustes. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives. Una clave seguirá funcionando cuando la vuelvas a activar.

Si hay una búsqueda esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprobará los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedarán en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y los permisos disponibles. No incluye nada de lo que leyó o escribió la IA.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva aprobación sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la anterior estuviera desactivada, hubiera vencido o tuviera menos permisos. En esos casos, se cerrará la sesión. Las IA que uses seguirán conectadas hasta la fecha de vencimiento. Si no usas una durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Las conexiones vencidas o desactivadas se rechazan hasta que las cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
