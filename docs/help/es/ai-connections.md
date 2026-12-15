---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con el acceso Leer y editar, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 630f9099602c1512
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que te muestre tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las instrucciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que leyó la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

La IA ve cada tarea en la lista **Tareas** donde aparece, con el mismo estado: las que parecen hechas están con las hechas, no con las abiertas.

Pregúntale quién todavía te debe algo, qué prometiste o qué se resolvió hace poco. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas que aparecen en la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte. También se excluye todo lo que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcar una tarea como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar como hechas 20 tareas como máximo al día.

Di «vamos a repasar mis tareas» para revisarlas de una en una, empezando por la más urgente y mostrando el borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona igual que su botón en la app, con un máximo de 20 al día por acción. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, para que tu app de IA pueda pedirte confirmación antes.

También puede marcar una promesa como hecha o como que ya no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un máximo de 20 al día por acción. Para las rutinas hace falta una conexión que pueda ver tanto Trabajo como Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad** con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a estar abierta, igual que con **Deshacer** en la app. Si deshaces una tarea pospuesta, vuelve a aparecer. Si deshaces un cambio de nombre, recupera el título anterior. Si deshaces un cambio de área, vuelve a la anterior. Si deshaces una promesa, vuelve a estar abierta. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción para ella.

Un borrador espera a que lo leas y pulses Enviar. Una IA conectada nunca envía un mensaje ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, cada una con las opciones **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Cada botón hace lo mismo que pedirle la acción a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad** con la opción **Deshacer**.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepara queda pendiente para ti en The Machine. No se envía nada. Deshacer detiene la tarea mientras siga en curso.

Después de pulsar un botón, la tarjeta muestra lo que pasó y la opción **Deshacer**. Lo que pulses tú en la tarjeta no cuenta para el límite diario de la IA.

En ChatGPT, los correos listos aparecen en la tarjeta con la opción **Enviar**. Solo se envían cuando la pulsas, y tienes unos segundos para **Deshacer**. La IA no puede enviarlos por sí misma. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Estamos probando esta función: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan de inmediato y puedes usar **Deshacer** en **Actividad**. Una regla influye en el trabajo que hace tu Machine, así que queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si **Mensajes** está activado, puede preguntar por qué un mensaje no generó una tarea. Lo que mantuviste privado queda excluido.

Si a un borrador le falta algo, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve a la IA para que lo corrija primero. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás una dirección de la app oficial que sirve para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta seguir estos pasos de cualquier manera. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, una persona propietaria de la organización debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y aproximadamente cuándo aparecerán tus primeras tareas. Que la lista esté vacía en ese momento no significa que aún no haya nada que necesite tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Lo menciona como máximo una vez por conversación. Deja de hacerlo cuando conectas ambos o descartas ese paso en el panel.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tiene su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y selecciona OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en la página de tu Machine. ¿Es la primera vez que la usas? Elige qué puede hacer Claude o ChatGPT en la misma página desde la que inicias tu Machine. No volverá a preguntarte. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. La opción **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, permite quitar de tu cuenta una Machine de tu propio ordenador.

Tu Machine te muestra qué IA está haciendo la solicitud. Si no puede identificarla, indica de dónde procede la solicitud. Conéctala solo si acabas de iniciar el proceso tú.

Elige lo que puede hacer, **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué parte puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia de IA o añade otra

Puedes cambiar de IA, pero tu Machine sigue siendo la misma. Usa varias IA a la vez o cambia a otra: conéctala siguiendo los pasos anteriores y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se queda en tu Machine. Los datos que guardes con una IA estarán disponibles para la siguiente. Las reglas se aplican a todas cuando las apruebas.

Para cada IA, vuelve a elegir el acceso, qué puede ver, si puede acceder a **Mensajes** y durante cuánto tiempo. Una IA nueva no hereda estas opciones de otra. Su primer resumen abarca los 7 días anteriores.

Tus chats de Claude o ChatGPT se quedan en esas apps. No se trasladan.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano usa el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo transmite los datos y no puede leerlos.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página y con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA que se conectan a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, que aparecen identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo puede leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Busca por palabras clave cuando la búsqueda por significado no está disponible o tarda demasiado.

Solo lee mensajes de su área. Hay contenido que nunca se comparte: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine considera confidenciales (negocios, recursos humanos, asuntos legales, salud o dinero); hilos que mantuviste privados; y mensajes eliminados. Los documentos eliminados o que ya no estén compartidos contigo tampoco están disponibles.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en tu Graph que haga una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, renombrarla o indicar que no hace falta no requiere aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando ocurre algo: se crea una tarea, hay que preparar una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada, una sola vez, con su acceso, área, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para cambiar su acceso, el área a la que puede acceder o cuánto tiempo dura. Los cambios se aplican a la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Las claves seguirán funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, también después de pulsar **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva aprobación sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera caducado o permitiera menos: en ese caso, se cerrará la sesión. Una IA que usas seguirá conectada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén tu cuenta segura

Se registran todas las solicitudes, también las rechazadas. Las conexiones que hayan caducado o estén desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no sirve para acceder.
