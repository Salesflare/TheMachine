---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con el acceso de Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9c92f2cdab739aad
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las instrucciones MCP también pueden mostrarlas como comandos de barra inclinada. Todos los mensajes que haya leído la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las líneas de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine haya escrito a partir de tus mensajes, como la forma en que se resolvió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte. Además, no verá nada basado en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la ha marcado, para que sepas que no has sido tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede marcar como hechas un máximo de 20 al día.

Di «vamos a repasar mis tareas» para ir una por una, empezando por la más urgente y mostrando el borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal cuando se lo pides, por ejemplo: «pospón la factura hasta el lunes». Cada acción funciona igual que su botón en la app y tiene un límite de 20 al día. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como No hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un límite de 20 al día. Las rutinas necesitan una conexión que tenga acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a estar pendiente, igual que al usar **Deshacer** en la app. Si deshaces una tarea pospuesta, vuelve a aparecer; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un cambio de ubicación, vuelve a su sitio. Si deshaces una promesa, vuelve a estar pendiente. Puedes deshacer la acción No hace falta durante 5 minutos, igual que en la app.

Como en la app, deshacer no retira lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la marca **IA:** con su nombre, y tu Machine lo considera una afirmación de esa IA, nunca una instrucción tuya.

Los borradores esperan hasta que los leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas de The Machine, con las opciones **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Al pulsar un botón, se hace lo mismo que al pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare queda en The Machine para que lo revises. No se envía nada. Puedes deshacerlo para detenerlo mientras siga en curso.

En un borrador de correo listo para revisar, **Pedir cambios** (en Más) ofrece opciones de cambios rápidos. También puedes escribir en el chat lo que quieres cambiar. The Machine solo reescribe el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y sigues teniendo que pulsar Enviar tú. Al deshacer, se recupera el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y ofrece la opción **Deshacer**. Lo que pulses tú en la tarjeta no cuenta para el límite diario de la IA.

En ChatGPT, los borradores de correo listos para revisar aparecen en la tarjeta con la opción **Enviar**. El correo solo se envía cuando la pulsas y tienes unos segundos para **Deshacer**. La propia IA no puede enviarlo. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Estamos probando esta función: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen solo de ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que decidáis en el chat. Los datos se guardan al momento y puedes usar **Deshacer** en **Actividad**. Las reglas guían el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido privado no se muestra.

Si a un borrador le falta algo por completar, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confirma y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Necesitas hacer esto con cualquiera de las dos opciones. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Conectar. En Team y Enterprise, un propietario la añade en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo estarán listas tus primeras tareas, aproximadamente. Si la lista está vacía en ese momento, no significa que no haya nada que requiera tu atención.

Si todavía no has conectado tu correo o calendario, la IA lo sabe y también sabe dónde conectarlos, en **Conexiones**. Lo mencionará como máximo una vez por conversación. Dejará de hacerlo cuando hayas conectado ambos o hayas pospuesto ese paso desde el panel.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine de tu propio ordenador, una vez que tiene su dirección.

Para usar tu dirección privada o conectar una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. Si acabas de llegar, en la misma página donde inicias tu Machine eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel, seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes** y **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, muestra de dónde viene la solicitud. Conéctala solo si acabas de iniciar tú este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a cuáles puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambiar de IA o añadir otra

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Las reglas se aplicarán a todas cuando las apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos ajustes de otra. Su primer resumen incluye los 7 días anteriores.

Tus chats de Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que sigue funcionando aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan de ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda lo que contienen.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo transmite las solicitudes y no puede leerlas.

En cualquier caso, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo puede ver su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, contactos de trabajo, empresas, proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine, salvo que actives **Mensajes**. Si no lo haces, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, marcados como tales.

También puede leer tus notas de Obsidian si desactivas Mensajes. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si no está disponible la búsqueda por significado o tarda demasiado, busca por palabras clave.

Solo lee mensajes de su área. Hay mensajes que nunca salen de tu Machine: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine considera sensibles (acuerdos, recursos humanos, asuntos legales, salud o dinero); hilos que hayas mantenido privados; y mensajes eliminados. También deja de estar disponible un documento eliminado o que ya no se haya compartido contigo.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que haga en Graph una IA con acceso de **Leer y editar** esperan a que los apruebes. Pulsa **Aplicar** o **Descartar** en el cambio, en **Actividad**. Marcar una tarea como hecha, posponerla, renombrarla o marcarla como No hace falta no espera: no cambia nada en tu Graph y puedes deshacerlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar automáticamente cuando ocurre algo: aparece una tarea nueva, se prepara el resumen de una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes** y **Apps** para ver cada IA que se ha conectado, una sola vez, junto con sus permisos, área, fecha de caducidad y último uso. Puedes activar y desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, el área a la que accede o durante cuánto tiempo. La siguiente solicitud usará la nueva configuración. Al desactivar el acceso con **Desactivado**, también finalizan todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando lo actives. Una clave seguirá funcionando al volver a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los ajustes nuevos antes de devolver las respuestas. Si desactivas el acceso, las respuestas dejan de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: todas las sesiones finalizan, pero su historial se conserva. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se conserva para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud era, cuál fue el resultado y qué acceso tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, sigue conectada con el nuevo acceso, salvo que el acceso anterior estuviera desactivado, hubiera caducado o permitiera menos: en esos casos, la sesión finaliza. Una IA que uses seguirá conectada hasta la fecha de caducidad. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Si una IA no puede iniciar sesión por su cuenta, puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y durante cuánto tiempo estará activa (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Todas las solicitudes quedan registradas, también las rechazadas. Se rechaza cualquier conexión desactivada o caducada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no sirve para acceder.
