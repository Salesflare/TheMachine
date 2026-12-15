---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 077a7d6eec828b50
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las instrucciones de MCP también pueden mostrarlas como comandos con barra. Todos los mensajes que leyó el resumen inicial, incluidos los mensajes relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su conversación está vinculada a un proyecto de **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen entre las hechas, no entre las pendientes.

Pregúntale quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Si preguntas por una persona, verá los datos y las frases de resumen que escribiste, además de las promesas en la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a trabajo o personal solo ve esa parte. No verá nada que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente cuando se lo pidas, por ejemplo: «Marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó para que sepas que no fuiste tú. No puede marcar una tarea como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar un máximo de 20 al día.

Di «vamos a repasar mis tareas» para verlas de una en una, empezando por la más urgente y con el borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando se lo pides: «Pospón la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día para cada una. **No hace falta**, **Renombrar** y **Mover** aparecen como cambios, así que tu app de IA puede pedirte confirmación antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día para cada una. Para las rutinas hace falta una conexión que tenga acceso a trabajo y personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces que una tarea se marcara como hecha, volverá a estar pendiente, igual que con **Deshacer** en la app. Si deshaces un aplazamiento, la tarea vuelve a su estado anterior; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un traslado, vuelve a su ubicación anterior. Si deshaces una promesa, vuelve a estar pendiente. Puedes deshacer una acción de **No hace falta** durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer no cambia lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo considera algo que afirma la IA, nunca una instrucción tuya.

Los borradores esperan hasta que los leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, cada una con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Cada botón hace lo mismo que pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepara te espera en The Machine; no se envía nada. Si la tarea sigue en curso, **Deshacer** la detiene.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y la opción **Deshacer**. Lo que pulses tú en la tarjeta no cuenta para el límite diario de la IA.

Esta función está en pruebas: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen solo de ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento y puedes **Deshacer** el cambio en **Actividad**. Las reglas guían el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá nada que hayas mantenido privado.

Si a un borrador le falta algo por rellenar, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección de la app oficial, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machines, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta es compatible con la versión 2 del protocolo de vinculación, le envía a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, una persona administradora debe añadirla desde Organization settings.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en su primera revisión y cuándo estarán listas tus primeras tareas. Si la lista está vacía, no significa que todavía no haya nada que necesite tu atención.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine instalada en tu ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál y luego aprueba el acceso en la página de tu Machine. ¿Es la primera vez? En la misma página desde la que inicias tu Machine, puedes elegir qué puede hacer Claude o ChatGPT. No volverá a preguntarte. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA en dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel de control seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de nuevo de tu cuenta una Machine instalada en tu ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personal, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para volver sin conectar nada.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes con una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda la configuración de otra. Su primer resumen revisa los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esa app. No se trasladan.

La IA con la que chateas y la IA que ejecuta tu Machine son cosas distintas. El trabajo en segundo plano usa el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: hay una sola dirección para todos y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que elegiste. En **Ajustes**, **Apps**, una IA conectada mediante la app oficial muestra **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo abarca las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal abarca el resto. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos y chats de Slack, WhatsApp y otras apps, además de los documentos que guarda tu Machine (documentos de Google, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

Si se trata de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, marcados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo puede leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee los mensajes de su área. Algunos nunca salen de tu Machine: los códigos de un solo uso y los enlaces para iniciar sesión; las conversaciones vinculadas a un tablero o proyecto de **Solo tú**; las conversaciones que The Machine considera delicadas (negocios, RR. HH., asuntos legales, salud y dinero); las conversaciones que mantuviste privadas; y los mensajes eliminados. Los documentos eliminados o que ya no están compartidos contigo tampoco se pueden consultar.

Cada lectura aparece en **Actividad**, con el número de mensajes y las conversaciones consultadas, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios de Graph hechos por una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar por su cuenta cuando ocurre algo: aparece una tarea nueva, se prepara el resumen de una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Después, la IA recibe el título y una explicación breve, pero nada que no pudiera leer antes ni información anterior al evento.

La IA sigue sin poder enviar nada, y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas el evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con sus permisos, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, el área o la duración. Los cambios se aplican en la siguiente solicitud. Si cambias el acceso a **Desactivado**, también se cierran todas las sesiones y la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si hay una búsqueda pendiente de resultados por significado, o la IA ha solicitado varias cosas a la vez, tu Machine comprobará los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no puedan comprobarse con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** pausa la conexión: se cierran todas las sesiones y se conserva el historial. **Quitar** elimina la conexión y su historial.

**Actividad** guarda los detalles de cada solicitud durante 90 días. Se conserva para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y los permisos que tenía. No incluye nada de lo que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, a menos que la anterior estuviera desactivada, hubiera vencido o permitiera menos acceso. En esos casos, la sesión se cerrará. Una IA que uses seguirá conectada hasta la fecha de vencimiento; si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, a menos que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza una conexión vencida o desactivada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no da acceso a nada.
