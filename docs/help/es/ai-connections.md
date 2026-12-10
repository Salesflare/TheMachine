---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cb9160e823a7114e
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

La IA ve cada tarea en la lista de **Tareas** donde aparece, con el mismo estado: las que parecen hechas están con las hechas, no con las pendientes.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: una página de tarea compartida y tu Fleet también la verán como hecha, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede hacerlo con un máximo de 20 tareas al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, si se lo pides, por ejemplo: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** aparecen como cambios, para que tu app de IA pueda pedirte confirmación antes.

También puede marcar una promesa como cumplida o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día por acción. Para las rutinas hace falta una conexión que pueda ver Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer una tarea pospuesta la recupera, deshacer un cambio de nombre restablece el título anterior y deshacer un movimiento la devuelve a su sitio. Deshacer una promesa la vuelve a abrir. Puedes deshacer una acción de **No hace falta** durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Las IA nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen solo de ese tema. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o con palabras exactas, incluidos términos cortos y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda de inmediato y aparece en **Actividad**, con la opción **Deshacer**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no generó una tarea. Lo que hayas mantenido privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibes uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machine, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula por sí sola, sin reiniciarse. Hace falta para las dos opciones.

Si la cuenta es compatible con la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Tu Machine configura por sí sola su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, el propietario añade la app en los ajustes de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen, y luego tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, luego, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, es posible que un administrador tenga que permitirla primero.

La app oficial se conecta a una Machine alojada y a una Machine instalada en tu propio ordenador cuando ya tiene su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en su propia página. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel de control seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de nuevo de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin hacer cambios.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestro servicio en la nube reenvía las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. El servicio en la nube solo lo reenvía y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de los mensajes que originaron una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee los mensajes de su ámbito. Algunos nunca se comparten: los códigos de un solo uso y los enlaces de inicio de sesión; los hilos vinculados a un tablero o proyecto de **Solo tú**; los hilos que The Machine considera sensibles, como los relacionados con acuerdos, recursos humanos, asuntos legales, salud o dinero; los hilos que hayas mantenido privados, y los mensajes eliminados.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca su contenido. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones que haya en un mensaje.

Mientras **Mensajes** esté activado, los cambios de una IA con **Leer y editar** en tu Graph esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no queda pendiente de aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se active por sí sola cuando ocurre algo: se crea una tarea, hay un resumen de una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces el título y una breve explicación del motivo, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes** y **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, ámbito, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí mismo. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. La próxima solicitud usará los cambios. Si el acceso está **Desactivado**, también se cierran todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Las claves vuelven a funcionar al reactivar el acceso.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los ajustes nuevos antes de devolver las respuestas. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los ajustes nuevos se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** pausa la conexión: se cierran todas las sesiones, pero el historial se conserva. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. De cada solicitud queda una línea básica para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión fue, qué tipo de solicitud era, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, sigue conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera caducado o permitiera menos acceso. En esos casos, la sesión se cierra. Una IA que usas mantiene la sesión iniciada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo guarda una huella de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
