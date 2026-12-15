---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir, posponer o marcar tareas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3d3365c32d8a65f9
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que leyó durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Ve cada tarea en la lista de **Tareas** donde aparece, con el mismo estado: si parece hecha, aparece entre las hechas y no entre las abiertas.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de alguien.

También pueden marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y pueden hacerlo como máximo 20 veces al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, si se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona igual que su botón en la app, con un máximo de 20 al día por acción. No hace falta, Renombrar y Mover aparecen como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un máximo de 20 al día por acción. Para las rutinas, la conexión necesita acceso a Trabajo y Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer un aplazamiento recupera la tarea, deshacer un cambio de nombre restablece el título anterior y deshacer un traslado la devuelve a su ubicación anterior. Deshacer una promesa la vuelve a abrir. No hace falta se puede deshacer durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen centrado solo en ese tema. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda al momento y aparece con **Deshacer** en **Actividad**. Una regla guía el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no generó una tarea. Lo que hayas mantenido en privado no se comparte.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, recibirás solo uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que es la misma para todas las Machine, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine instalada en tu propio ordenador, primero pulsa **Configurar** debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Es necesario hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, el propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y más o menos cuándo estarán listas tus primeras tareas. Si la lista está vacía en ese momento, no significa que aún no haya nada que requiera tu atención.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero, el resumen; después, tus reglas y tu voz antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección y pulsa Continue. Después, pulsa Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. Si es la primera vez, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine; no volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes** > **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar esto tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para volver sin hacer cambios.

## Cambiar de IA o añadir otra

Puedes cambiar de IA, pero tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Un dato que guardes desde una IA estará disponible para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, qué puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen abarca los últimos 7 días.

Tus chats de Claude o ChatGPT permanecen en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano usa el modelo de **Ajustes** > **Modelo**, así que continúa aunque quites una IA en **Ajustes** > **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo va cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, tu Machine decide. Solo puede entrar una IA que hayas aprobado en su página, y con el acceso que hayas elegido. En **Ajustes** > **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine, salvo que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets, Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o después en **Ajustes** > **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Busca por palabras clave cuando no se puede buscar por significado o cuando la búsqueda por significado tarda demasiado.

Solo lee mensajes de su ámbito. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto de **Solo tú**; hilos que The Machine considera delicados (negocios, RR. HH., asuntos legales, salud o dinero); hilos que hayas mantenido en privado y mensajes eliminados. Los documentos eliminados o que ya no se comparten contigo tampoco están disponibles.

Cada lectura aparece en su **Actividad** con la cantidad de mensajes y los hilos correspondientes, nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones que haya en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no queda pendiente: no cambia nada en tu Graph y **Deshacer** lo revierte.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar por su cuenta cuando ocurre algo: aparece una tarea nueva, se prepara una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo activas en **Cambiar**. Entonces la IA recibe el título y una breve explicación del motivo, nada que no pudiera leer antes y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes** > **Apps** para ver cada IA conectada una sola vez, junto con su acceso, ámbito, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar su acceso, su ámbito o durante cuánto tiempo estará activa. Los cambios se aplican en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives otra vez. Una clave vuelve a funcionar al reactivarla.

Si hay una búsqueda esperando resultados por significado o la IA pidió varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan verificar con los nuevos ajustes permanecen en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. De cada solicitud queda una línea sin detalles para siempre, incluso después de **Quitar**: cuándo fue, qué conexión se usó, qué tipo de solicitud era, el resultado y el acceso que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, sigue conectada con el nuevo acceso, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, se cierra la sesión. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y durante cuánto tiempo estará activa (1 año, salvo que elijas menos), y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registra cada solicitud, también las rechazadas. Se rechaza una conexión desactivada o caducada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
