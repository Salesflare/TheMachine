---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: c54400d736559e41
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que se hayan leído durante la preparación, incluidos los relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen entre las tareas hechas, no entre las abiertas.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También pueden marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y pueden marcar como hechas un máximo de 20 al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y se puede usar un máximo de 20 veces al día. **No hace falta**, **Renombrar** y **Mover** aparecen como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como que no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y se puede usar un máximo de 20 veces al día. Para las rutinas, la conexión debe tener acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer una postergación la vuelve a activar, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su lugar. Deshacer una promesa la vuelve a abrir. **No hace falta** tiene la opción **Deshacer** durante 5 minutos, igual que en la app.

Como en la app, **Deshacer** no revierte lo que ya hayan visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como algo que afirman, nunca como una instrucción tuya.

Un borrador queda pendiente hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Al iniciar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen solo sobre ese tema. También puede buscar reglas y datos pertinentes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda de inmediato, con la opción **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que queda pendiente en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no generó una tarea. Lo que hayas mantenido en privado no se comparte.

Si a un borrador le falta completar algo, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibes uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Es necesario hacerlo de las dos maneras.

Cuando la cuenta admita la versión 2 del protocolo de vinculación, enviará a tu Machine sus credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, una persona propietaria debe añadirla en la configuración de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y luego tus reglas y tu estilo, antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo conectado a tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel, seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine te muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para volver sin conectar nada.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas de trabajo, las empresas, los proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine, salvo que actives **Mensajes**: sin esta opción, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos y chats de Slack, WhatsApp y otras apps, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, obtiene las partes que responden a su pregunta, junto con la página, el encabezado o las celdas de las que proceden. También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. Está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Busca por palabras clave cuando la búsqueda por significado no está disponible o tarda demasiado.

Solo lee mensajes de su ámbito. Algunos nunca se comparten: códigos de un solo uso y enlaces para iniciar sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine considera sensibles (negocios, recursos humanos, asuntos legales, salud o dinero), hilos que hayas mantenido en privado y mensajes eliminados. Si se elimina un documento o deja de estar compartido contigo, también desaparece.

Cada lectura aparece en **Actividad**, junto con el número de mensajes y los hilos correspondientes, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones que aparezcan en un mensaje.

Mientras **Mensajes** esté activado, los cambios en tu Graph que haga una IA con **Leer y editar** quedan pendientes de tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, desde **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como que no hace falta no queda pendiente: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se active por sí sola cuando ocurre algo: una tarea nueva, el resumen de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, una sola vez, junto con su acceso, ámbito, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar su acceso, ámbito o duración. El cambio se aplica en la siguiente solicitud. Si desactivas el acceso con **Desactivado**, también se cierran todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave seguirá funcionando cuando se reactive.

Si una búsqueda está pendiente de resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, también después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, permanece conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera caducado o permitiera menos acceso. En esos casos, la sesión se cierra. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización; si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración, y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza una conexión caducada o desactivada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
