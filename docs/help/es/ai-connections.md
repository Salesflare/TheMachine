---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 67d23bf627f3ad08
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que leyó la preparación, incluidos los relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea en la lista de **Tareas** donde la tengas, con el mismo estado: las que aparecen como hechas están con las hechas, no con las abiertas.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte, y no puede acceder a lo que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Hay un máximo de 20 al día.

Di «vamos a repasar mis tareas» para verlas una por una, empezando por la más urgente y con el borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app, con un máximo de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** aparecen como cambios, así que tu app de IA puede pedirte confirmación antes.

También pueden marcar una promesa como cumplida o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine, con un máximo de 20 al día por acción. Para las rutinas, la conexión debe tener acceso a Trabajo y Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a estar abierta, igual que al pulsar **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a su estado anterior; al deshacer un cambio de nombre, se restaura el título anterior, y al deshacer un cambio de área, vuelve a la anterior. Al deshacer una promesa, vuelve a estar abierta. Puedes deshacer **No hace falta** durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción para ti.

Los borradores esperan hasta que los leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Al pulsar un botón, ocurre lo mismo que al pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

En la lista abierta del chat, primero aparecen las tareas que The Machine ha marcado como urgentes. La lista breve muestra todas las tareas urgentes de los resultados. Pulsa **Todo** para ver las demás y, después, usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine, no se envía nada. **Deshacer** la detiene mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine reescribe solo el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y sigues teniendo que pulsar Enviar tú. **Deshacer** recupera el borrador anterior.

Después de pulsar, la tarjeta muestra qué ha pasado y tiene **Deshacer** a mano. Tus propios toques en la tarjeta no cuentan para el límite diario de la IA.

En ChatGPT, el correo listo aparece en la tarjeta con **Enviar**. Solo se envía si lo pulsas, y tienes unos segundos para **Deshacer**. La IA no puede enviarlo por su cuenta. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Estamos probando esta función: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Al iniciar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen solo de ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede revisar lo que escribiste a alguien hace poco para que el borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o con palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento y puedes **Deshacer** desde **Actividad**. Las reglas guían el trabajo de tu Machine, así que quedan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No puede acceder a lo que mantuviste privado.

Si a un borrador le falta algo por rellenar, menciona un archivo que no está adjunto o solo incluye tu propia dirección, vuelve a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibes uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** aparecen la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine que tengas en tu propio ordenador, primero pulsa **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que aparece el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Los dos métodos necesitan este paso. En una terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará a tu Machine la credencial de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Tu Machine configurará automáticamente su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, un propietario debe añadirla en la configuración de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y aproximadamente cuándo estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que todavía no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Lo menciona como máximo una vez por conversación. Cuando conectes ambos o descartes ese paso en el panel, dejará de mencionarlo.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen, y tus reglas y tu estilo antes de redactar. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize y luego Skills, y súbela.

Para usar una dirección en Claude, abre Customize y luego Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en una terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine que tengas en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y apruébala en su propia página. ¿Acabas de llegar? En esa misma página, donde inicias tu Machine, eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine que tengas en tu propio ordenador, al aprobar una IA se abre la página del panel, así que ese navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas siguen conectadas. Todavía no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA lo solicita. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué área puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazarla sin darle acceso.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine seguirá siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se explica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Los datos que guardes con una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva no hereda estas opciones de otra. En su primer resumen se revisan los últimos 7 días.

Tus chats de Claude o ChatGPT permanecen en esas apps. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano usa el modelo que aparece en **Ajustes**, **Modelo**, así que continúa aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan de ese modelo, el trabajo en segundo plano se detiene hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestro servicio en la nube reenvía las solicitudes y nunca almacena su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, tu Machine decide. Solo puede entrar una IA que hayas aprobado en su página, y solo con el acceso que hayas elegido. En **Ajustes**, **Apps**, una IA conectada mediante la app oficial muestra **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine a menos que actives **Mensajes**: sin esa opción, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Team Graph de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite a una IA buscar y leer tus correos y chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de la que proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** permanece desactivado hasta que lo actives, en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si no está disponible la búsqueda por significado o tarda demasiado, busca por palabras clave.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Hay contenido que nunca se comparte: códigos de un solo uso y enlaces para iniciar sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine identificó como sensibles (negocios, RR. HH., asuntos legales, salud o dinero), hilos que mantuviste privados y mensajes eliminados. Un documento eliminado o que ya no esté compartido contigo también desaparece.

Cada lectura aparece en **Actividad**, con la cantidad de mensajes y los hilos, pero nunca su texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph de una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere confirmación: no modifica tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se active por su cuenta cuando ocurre algo: aparece una tarea, hay una reunión que preparar para mañana o vence una promesa mañana. Cada evento permanece desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces el título y un breve motivo, nada que no pudiera leer ya, y nunca información anterior al evento.

Sigue sin poder enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Al desactivar el evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada, una sola vez, con su acceso, área, fecha de finalización y último uso. Desde ahí también puedes activar y desactivar **Mensajes**. Pulsa **Cambiar** para modificar su acceso, el área que puede ver o durante cuánto tiempo. Los cambios se aplican en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando lo vuelvas a activar. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba la nueva configuración antes de devolver las respuestas. Al desactivar el acceso, impides que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no puedan comprobarse con la nueva configuración permanecen en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Una línea básica por solicitud se guarda para siempre, también después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Si vuelves a iniciar sesión con la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que la anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, la sesión se cierra. Una IA que uses seguirá conectada hasta la fecha de finalización; si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y durante cuánto tiempo (1 año, salvo que elijas menos), y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Todas las solicitudes quedan registradas, también las rechazadas. Se rechaza una conexión desactivada o caducada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
