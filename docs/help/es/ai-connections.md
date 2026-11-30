---
title: Conectar otras IA
area: connections
summary: Permite que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con **Leer y editar**, también pueden hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2914b39c7c6809b0
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo y las personas y empresas de tu Graph.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Nunca fusionan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:**, junto con su nombre. Tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía nada ni actúa en tu nombre.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales y qué ha cambiado desde su última visita. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda enseguida, y puedes **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué resultado tuvo. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantengas en privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, la IA lo recibe de nuevo para corregirlo. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Puedes copiar cada una con **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página en tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula sola, sin reiniciarse. Necesitas hacerlo en ambos casos.

Después, tu Machine configura su dirección segura por sí sola. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa **Conectar**. En los planes Team y Enterprise, una persona propietaria debe añadirla en la configuración de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección y pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, cuando ya tiene su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y aprueba la conexión en la página de esa Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel de control seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine te muestra qué IA intenta conectarse. Si no puede identificarla, te indica de dónde viene la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige a cuáles puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin hacer nada.

## App oficial o dirección privada

La app oficial es la opción más sencilla: todos usan una sola dirección y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca almacena su contenido.

Con tu dirección privada, todo va cifrado hasta tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo puede ver su área. El área de trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. El área personal incluye todo lo demás. El texto de los mensajes permanece en tu Machine a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de los mensajes relacionados con una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo y tus chats de Slack, WhatsApp y otros servicios. Está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo permite leer: nunca envía ni elimina nada, ni marca mensajes.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces para iniciar sesión, mensajes de un tablero o proyecto de **Solo tú**, conversaciones que The Machine considera delicadas (negocios, RR. HH., asuntos legales, salud y dinero), conversaciones que hayas mantenido en privado y mensajes eliminados.

Cada lectura aparece en **Actividad**, con el número de mensajes y las conversaciones correspondientes, pero nunca con su texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios que una IA con **Leer y editar** haga en Graph esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se active por su cuenta cuando ocurre algo: una tarea nueva, un informe para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces su título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, deja de funcionar de inmediato.

## En Ajustes

Abre **Ajustes** y **Apps** para ver una sola vez cada IA que se haya conectado, junto con sus permisos, área, fecha de finalización y último uso. Desde ahí puedes activar y desactivar **Mensajes**. Pulsa **Cambiar** para modificar sus permisos, el área a la que accede o durante cuánto tiempo. Los cambios se aplican en la siguiente solicitud. **Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** pausa la IA: se cierran todas sus sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y los permisos que tenía. No incluye nada de lo que la IA leyó o escribió.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión abierta, seguirá conectada con los nuevos permisos. Una IA que uses seguirá conectada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a ella.
