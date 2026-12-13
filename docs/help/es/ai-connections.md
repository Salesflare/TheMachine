---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 955ffd53714e0a73
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído durante la preparación, incluidos los mensajes relacionados, deben estar dentro del acceso a Trabajo o Personal de la conexión.

Las habilidades siguen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

La IA ve cada tarea donde aparece en tu lista de **Tareas**, con el mismo estado: las que parecen hechas están con las hechas, no con las abiertas.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar como hechas un máximo de 20 al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pidas. Por ejemplo: «pospón la de la factura hasta el lunes». Cada acción funciona igual que su botón en la app, con un máximo de 20 al día por acción. No hace falta, Renombrar y Mover aparecen como cambios, para que tu app de IA pueda pedirte confirmación primero.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un máximo de 20 al día por acción. Para las rutinas, hace falta una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer un aplazamiento reactiva la tarea, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su sitio. Deshacer una promesa la vuelve a abrir. En la app, puedes deshacer la acción No hace falta durante 5 minutos.

Al igual que en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Las IA nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo considera una afirmación de la IA, nunca una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen solo de ese tema. También puede buscar reglas y datos pertinentes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan enseguida, con la opción **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si **Mensajes** está activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido en privado no se comparte.

Si un borrador tiene algo pendiente de completar, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve a la IA para que lo corrija primero. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibes uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machines, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confirma y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura su dirección segura automáticamente. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, el propietario añade la app en la configuración de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección y pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y selecciona OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y luego aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine muestra qué IA está intentando conectarse. Si no puede identificarla, muestra el origen de la solicitud. Conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer, **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a cuáles puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta localiza tu Machine. Nuestra nube reenvía las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, y con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas y empresas del trabajo, los proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Team Graph de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (documentos de Google, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También puede leer tus notas de Obsidian con Mensajes desactivado. Esta opción está desactivada hasta que la actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use palabras distintas. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee los mensajes de su área. Algunos nunca se comparten: los códigos de un solo uso y los enlaces de inicio de sesión, los hilos vinculados a un tablero o proyecto de **Solo tú**, los hilos que The Machine considera confidenciales (negocios, RR. HH., asuntos legales, salud o dinero), los hilos que hayas mantenido en privado y los mensajes eliminados. Un documento eliminado o que ya no se comparta contigo tampoco está disponible.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos correspondientes, nunca el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones incluidas en un mensaje.

Mientras Mensajes esté activado, los cambios que haga en tu Graph una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere confirmación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT se ponga en marcha por su cuenta cuando ocurre algo: una tarea nueva, el resumen de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe el título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar el acceso, el área o la duración. Los cambios se aplican en la siguiente llamada. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando lo vuelvas a activar. Una clave seguirá funcionando cuando vuelvas a activarla.

Si hay una búsqueda esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las llamadas, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada llamada durante 90 días. Se guarda para siempre una línea básica por llamada, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de llamada fue, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que la autorización anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, se cierra esa sesión. Una IA que uses mantiene la sesión iniciada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las llamadas, incluidas las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
