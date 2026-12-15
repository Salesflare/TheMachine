---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 0429939625fb6154
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, briefings del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que se lean durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

La IA ve cada tarea en la lista de **Tareas** donde aparece, con el mismo estado: las que parecen hechas están con las hechas, no con las abiertas.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: una página de tarea compartida y tu Fleet también la muestran como hecha, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar como hechas un máximo de 20 al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona como el botón correspondiente en la app, con un máximo de 20 al día de cada una. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine, con un máximo de 20 al día de cada una. Las rutinas requieren una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad** con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer una acción de posponer la recupera, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su ubicación anterior. Deshacer una promesa la vuelve a abrir. La opción Deshacer está disponible durante 5 minutos para No hace falta, igual que en la app.

Como en la app, Deshacer no revierte lo que ya hayan visto una página de tarea compartida o tu Fleet. La IA nunca combina, elimina ni comparte registros. Lo que guarda lleva la marca **IA:** seguida de su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar tú. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Al empezar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan de inmediato y puedes usar **Deshacer** en **Actividad**. Las reglas guían el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no generó ninguna tarea. Lo que hayas mantenido en privado no se muestra.

Si a un borrador le falta algo por rellenar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve a la IA para que lo corrija primero. Si una IA solicita la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** aparecen la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machine, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con la opción **Copiar**.

En una Machine que tengas en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confirma y elige un nombre. Tu Machine se vincula por sí sola, sin reiniciarse. Este paso es necesario en ambos casos.

Cuando la cuenta admita la versión 2 del protocolo de vinculación, enviará a tu Machine la credencial de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura por sí sola su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, el propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en su primera revisión y cuándo calcula que tendrás tus primeras tareas. Que la lista esté vacía en ese momento no significa que no haya nada que requiera tu atención.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu forma de expresarte. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección y pulsa Continue. Después, pulsa Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tiene su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir el uso de servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en su propia página. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo conectado a tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de nuevo de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar tú mismo este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a cuáles puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para volver sin conectar nada.

## App oficial o dirección privada

La app oficial es la forma más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA que se conectaron mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

Si se trata de un documento, un PDF o un archivo de Office adjunto a un correo, la IA obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, identificados como tales.

La IA también puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine considera delicados (negocios, RR. HH., asuntos legales, salud y dinero), hilos que hayas mantenido en privado y mensajes eliminados. Un documento eliminado o que ya no se comparta contigo también desaparece.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca su texto. Tu Machine entrega el texto identificado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que una IA con **Leer y editar** haga en tu Graph esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere confirmación: no modifica tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se ponga en marcha por su cuenta cuando ocurre algo: una tarea nueva, un briefing para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, área, fecha de caducidad y último uso. Puedes activar y desactivar **Mensajes** desde ahí mismo. Pulsa **Cambiar** para modificar el acceso, el área o el tiempo que dura. La siguiente solicitud usará los nuevos ajustes. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Las claves vuelven a funcionar al reactivarlas.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de responder. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si limitas el acceso, las respuestas que no se puedan verificar con los nuevos ajustes permanecen en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones y se conserva su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Una línea breve por solicitud se guarda para siempre, también después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso disponible. No guarda nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, se mantiene conectada con el nuevo acceso, a menos que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En ese caso, la sesión se cierra. Una IA que usas mantiene la sesión iniciada hasta la fecha de caducidad. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no puede iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la conexión segura

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza una conexión caducada o desactivada hasta que la cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
