---
title: Conecta otras IA
area: connections
summary: Permite que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 8e6102f03d24eac0
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo y las personas y empresas de tu Graph.

Ven cada tarea donde aparece en tu lista de **Tareas**, con el mismo estado: si parece hecha, aparece entre las tareas hechas, no entre las pendientes.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También pueden marcar como hecha una tarea pendiente cuando se lo pidas, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la ha marcado, para que veas que no has sido tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y pueden hacerlo como máximo 20 veces al día.

Cada cambio aparece en **Actividad**, con **Deshacer**. Si deshaces el cambio de una tarea marcada como hecha, vuelve a abrirse, igual que al pulsar **Deshacer** en la app. Como en la app, no se deshace lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** seguido de su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador queda pendiente hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales y qué ha cambiado desde su última visita. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda al momento, con **Deshacer** en **Actividad**. Una regla influye en el trabajo de tu Machine, así que queda pendiente en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia cómo escribes.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Es necesario hacerlo de las dos formas.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, alguien con permisos de propietario debe añadirla en los ajustes de la organización.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen, y después tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Llámala The Machine, pega la dirección, pulsa Continue y, después, Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Llámalo The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una, elige esta Machine y aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel de control seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine te muestra qué IA intenta conectarse. Si no puede identificarla, te indica de dónde viene la solicitud. Conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige a qué puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todo el mundo y tu cuenta localiza tu Machine. Nuestra nube transmite las solicitudes, pero nunca almacena su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial aparecen como **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante, en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

Solo lee mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces para iniciar sesión, mensajes de un tablero o proyecto de **Solo tú**, conversaciones que The Machine considera sensibles (acuerdos, RR. HH., asuntos legales, salud o dinero), conversaciones que hayas mantenido privadas y mensajes eliminados.

Cada lectura aparece en su **Actividad**, con el número de mensajes y las conversaciones, pero nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en el Graph que haga una IA con **Leer y editar** quedan pendientes de tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha no queda pendiente: no cambia nada en tu Graph y **Deshacer** vuelve a abrirla.

## Eventos

**Eventos** permite que una IA como ChatGPT se ponga en marcha por su cuenta cuando ocurre algo: una tarea nueva, el informe de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe su título y una breve explicación del motivo, nada que no pudiera leer ya, y nunca recibe información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes** y **Apps** para ver una sola vez cada IA conectada, junto con sus permisos, área, fecha de finalización y último uso. Desde ahí puedes activar y desactivar **Mensajes**. Pulsa **Cambiar** para modificar sus permisos, el área a la que tiene acceso o el tiempo que dura la conexión. El siguiente uso aplicará los cambios. Si cambias los permisos a **Desactivado**, también finalizarán todas las sesiones iniciadas y la IA tendrá que volver a iniciar sesión cuando la reactives. Una clave seguirá funcionando cuando vuelvas a activarla.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** pausa la conexión y finaliza todas las sesiones iniciadas, pero conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. La línea básica de cada solicitud se conserva para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y los permisos que tenía. No incluye nada de lo que la IA haya leído o escrito.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos: en esos casos, la sesión finalizará. Las IA que uses seguirán conectadas hasta la fecha de finalización. Si no usas una durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Todas las solicitudes quedan registradas, incluidas las rechazadas. Se rechaza cualquier conexión caducada o desactivada hasta que la cambies. Tu Machine solo conserva una huella digital de cada sesión iniciada, así que una copia de sus datos no permite acceder a nada.
