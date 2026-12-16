---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 1c232e5ba3faf1c8
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Verán cada tarea en la lista de **Tareas** donde la tengas, con el mismo estado: las que parezcan hechas estarán con las tareas hechas, no con las abiertas.

Pregunta quién te debe algo todavía, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verán los datos y las líneas de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verán lo que tu Machine escribió a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión que solo tenga acceso a Trabajo o Personal verá solo esa parte. También quedará fuera todo lo que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o una empresa, corregir datos, campos y etiquetas, o añadir una línea al resumen de una persona.

También pueden marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: una página de tarea compartida y tu Fleet también la verán como hecha, igual que cuando la marcas tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y pueden marcar como hechas un máximo de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una, empezando por la más urgente y mostrando el borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas. Por ejemplo: «pospón la factura hasta el lunes». Cada acción funciona como su botón en la app y tiene un límite de 20 al día. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y tiene un límite de 20 al día. Para las rutinas hace falta una conexión que pueda ver tanto Trabajo como Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a estar abierta, igual que con **Deshacer** en la app. Si deshaces un aplazamiento, la tarea vuelve a su estado anterior; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un traslado, vuelve a su ubicación anterior. Si deshaces una promesa, vuelve a estar abierta. Puedes deshacer una acción No hace falta durante 5 minutos, como en la app.

Como en la app, deshacer no cambia lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan se marca con **IA:** y su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

El borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat. Cada una incluye **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Cada botón hace lo mismo que pedirle la acción a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

**Hazlo** inicia la tarea, como lo haría el botón de The Machine. Lo que prepare se queda en The Machine para que lo revises. No se envía nada. Si deshaces la acción mientras sigue en curso, se detiene.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine reescribe solo el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los adjuntos, y tú sigues encargándote de pulsar Enviar. Si deshaces el cambio, vuelve el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo ocurrido y ofrece **Deshacer**. Tus propios toques en la tarjeta no cuentan para el límite diario de la IA.

En ChatGPT, el borrador de correo listo aparece en la tarjeta con **Enviar**. Solo se envía si lo pulsas y tienes unos segundos para **Deshacer**. La IA no puede enviarlo por sí misma. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Esta función está en pruebas: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Al empezar un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema concreto. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que le escribiste últimamente a alguien para que el borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan enseguida y puedes **Deshacer** la acción en **Actividad**. Una regla influye en el trabajo de tu Machine, así que se queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué ocurrió al final. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado queda fuera.

Si un borrador tiene algo por rellenar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, primero pulsa **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta. Comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Conectar. En Team y Enterprise, un propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que no haya nada pendiente para ti.

Si todavía no has conectado tu correo o tu calendario, la IA lo sabe y te indica dónde conectarlos, en **Conexiones**. Solo lo menciona una vez por conversación. Deja de hacerlo cuando estén conectados los dos o cuando descartes ese paso en el panel.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero el resumen, después tus reglas y tu estilo, antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y sube el archivo.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y después Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Instalar.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine de tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. ¿Es la primera vez que la usas? En la misma página en la que inicias tu Machine, eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine de tu propio ordenador.

En una Machine de tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas siguen vinculadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine te indica qué IA está haciendo la solicitud. Si no puede identificarla, te muestra de dónde viene la solicitud. Conéctala solo si acabas de iniciar el proceso tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. De lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes con una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebes.

Con cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen abarca los 7 días anteriores.

Tus chats en Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA en la que funciona tu Machine son independientes. El trabajo en segundo plano usa el modelo de **Ajustes**, **Modelo**, así que sigue funcionando aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro modelo. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine, salvo que actives **Mensajes**. Si no lo haces, una IA solo verá el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos y chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que conserva tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento, o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta e indica de qué página, encabezado, celdas o diapositiva proceden. También encuentra resultados anteriores de la IA y los marca como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine haya considerado sensibles (negocios, RR. HH., asuntos legales, salud o dinero), hilos que mantuviste privados y mensajes eliminados. Si se elimina un documento o deja de estar compartido contigo, también desaparece.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos correspondientes, nunca con el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones que encuentre en un mensaje.

Mientras Mensajes esté activado, los cambios de una IA con **Leer y editar** en Graph esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, empiece por su cuenta cuando ocurre algo: una tarea nueva, un resumen para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Después, la IA recibe su título y una breve explicación del motivo, pero nada que no pudiera leer ya, ni nada anterior al evento.

Aun así, no puede enviar nada. Sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada una sola vez, con su acceso, área, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar el acceso, el área o la duración. Se aplicará en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives. Una clave volverá a funcionar cuando lo actives de nuevo.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de pulsar **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y el acceso que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, sigue conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera caducado o permitiera menos acceso. En esos casos, se cierra la sesión. Una IA que uses seguirá conectada hasta la fecha de finalización. Si no la usas durante 90 días, te pedirá que vuelvas a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas un periodo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Protege tu Machine

Se registra cada solicitud, incluso las rechazadas. Se rechaza una conexión desactivada o caducada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder.
