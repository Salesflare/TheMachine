---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph y, con Leer y editar, añadan tareas, las pospongan o las marquen como hechas, y hagan cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: a06100ced76f9fce
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que te muestre tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

La IA ve cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las hechas, no con las pendientes.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo, «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar un máximo de 20 al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y tiene un límite de 20 al día. No hace falta, Renombrar y Mover se marcan como cambios, así que la app de IA puede pedirte que los confirmes antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y tiene un límite de 20 al día. Las rutinas necesitan una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a aparecer; al deshacer un cambio de nombre, recupera el título anterior; y al deshacer un traslado, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a abrirse. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** seguido de su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Al empezar un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema en concreto. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda en el momento, con la opción **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido en privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que es la misma para todas las Machines, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Puedes copiar ambas con **Copiar**.

Si usas una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Necesitas hacerlo en ambos casos.

Si la cuenta es compatible con la versión 2 del protocolo de vinculación, envía a tu Machine la credencial de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, alguien con permisos de propietario debe añadirla en los ajustes de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen, luego tus reglas y tu voz, antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y apruébala en su propia página. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo conectado a tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para volver sin conectar.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Una conexión solo puede acceder a su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El contenido de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve quién envió cada mensaje, el asunto y la fecha de las fuentes de una tarea.

Los registros de Team Graph de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, o de un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Busca por palabras clave cuando la búsqueda por significado no está disponible o tarda demasiado.

Solo lee los mensajes de su ámbito. Algunos nunca salen de tu Machine: los códigos de un solo uso y los enlaces de inicio de sesión, los hilos vinculados a un tablero o proyecto de **Solo tú**, los hilos que The Machine haya considerado sensibles (negocios, RR. HH., temas legales, salud o dinero), los hilos que hayas mantenido en privado y los mensajes eliminados. Si se elimina un documento o deja de estar compartido contigo, también desaparece.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos correspondientes, pero nunca con el contenido. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones que haya en un mensaje.

Mientras Mensajes esté activado, los cambios de Graph que haga una IA con **Leer y editar** esperan a que los apruebes. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no cambia nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se ponga en marcha por su cuenta cuando ocurre algo: cuando llega una tarea nueva, para preparar una reunión del día siguiente o cuando vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Después, la IA recibe su título y un breve motivo, nada que no pudiera leer ya y nunca información anterior al evento.

Sigue sin poder enviar nada, y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA que se ha conectado, junto con su acceso, ámbito, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar su acceso, ámbito o duración. Los cambios se aplican en la siguiente solicitud. Si cambias el acceso a **Desactivado**, también se cierran todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si hay una búsqueda esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, impides que esas respuestas compartan tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes permanecen en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se mantiene para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, sigue conectada con el nuevo acceso, salvo que el acceso anterior estuviera desactivado, hubiera caducado o fuera más limitado. En esos casos, la sesión se cierra. Una IA que uses seguirá conectada hasta la fecha de vencimiento; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Si una IA no puede iniciar sesión por su cuenta, puedes usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, también las rechazadas. Se rechaza una conexión desactivada o caducada hasta que la cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no sirve para acceder.
