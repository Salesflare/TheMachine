---
title: Conecta otras IA
area: connections
summary: Permite que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph y, con Leer y editar, hagan cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 535c8d1629b98d66
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo y las personas y empresas de tu Graph.

Ven cada tarea en el mismo sitio que en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen entre las hechas, no entre las abiertas.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

Cada cambio aparece en **Actividad** con la opción **Deshacer**. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **AI:** seguido de su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Los borradores esperan a que los leas y pulses Enviar por tu cuenta. Una IA conectada nunca envía nada ni actúa en tu nombre.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales y qué ha cambiado desde su última visita. También puede leer lo que contiene **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan de inmediato y puedes **Deshacer** el cambio en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido en privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Necesitas hacer esto con cualquiera de las dos opciones.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, el propietario debe añadirla desde los ajustes de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen, después tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar**, junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tiene su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y luego aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de nuevo de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine te muestra qué IA solicita la conexión. Si no puede identificarla, te muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver. Luego elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda lo que contienen.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo transmite la información y no puede leerla.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página, y únicamente con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**: si está desactivado, una IA solo ve el remitente, el asunto y la fecha de origen de cada tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo puede leer: nunca envía, elimina ni marca nada.

Solo lee mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión, mensajes de un tablero o proyecto **Solo tú**, conversaciones que The Machine considera sensibles (acuerdos, RR. HH., temas legales, salud o dinero), conversaciones que hayas mantenido en privado y mensajes eliminados.

Cada lectura aparece en **Actividad** con el número de mensajes y las conversaciones correspondientes, pero nunca con el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en el Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**.

## Eventos

**Eventos** permite que una IA como ChatGPT se active por su cuenta cuando ocurre algo: se crea una tarea, se prepara el resumen de una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, deja de funcionar de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA que se haya conectado, junto con sus permisos, área, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar sus permisos, el área a la que tiene acceso o cuánto tiempo dura. Los cambios se aplican en la siguiente solicitud. **Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones y se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** guarda los detalles de cada solicitud durante 90 días. Se conserva para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y los permisos que tenía. No contiene nada de lo que la IA haya leído o escrito.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si ya habías iniciado sesión en esa IA, seguirá conectada con los nuevos permisos. Una IA que uses seguirá conectada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y durante cuánto tiempo será válida, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
