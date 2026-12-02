---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con **Leer y editar**, también pueden hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cf81ddf599c72107
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo y las personas y empresas de tu Graph.

Ven cada tarea donde aparece en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

Cada cambio aparece en **Actividad** con la opción **Deshacer**. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la marca **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Un borrador queda pendiente hasta que lo leas y pulses Enviar. Una IA conectada nunca envía nada ni actúa en tu nombre.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales y qué ha cambiado desde la última vez. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que concretes en el chat. Los datos se guardan al momento y puedes usar **Deshacer** en **Actividad**. Las reglas orientan el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si **Mensajes** está activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido en privado queda fuera.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confirma y elige un nombre. Tu Machine se vincula por sí sola, sin reiniciarse. Necesitas hacer esto en ambos casos.

Después, tu Machine configura sola su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, alguien con permisos de propietario debe añadirla en los ajustes de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Personalizar, Habilidades y súbela.

Si prefieres usar una dirección en Claude, abre Personalizar, Conectores, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y, una vez que tiene su dirección, también a una Machine en tu propio ordenador.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA que estén en un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel de control seguida de `/mcp`. La opción **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de nuevo de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine muestra qué IA intenta conectarse. Si no puede identificarla, muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige a qué puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la conexión.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todo el mundo y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca guarda lo que contienen.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página, y únicamente con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de los mensajes relacionados con una tarea.

Los registros del Team Graph de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives, en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo permite leer: nunca envía ni elimina nada, ni marca mensajes.

Solo lee mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces para iniciar sesión, mensajes de un tablero o proyecto marcado como **Solo tú**, conversaciones que The Machine considera sensibles (negociaciones, RR. HH., asuntos legales, salud y dinero), conversaciones que hayas mantenido en privado y mensajes eliminados.

Cada lectura aparece en su **Actividad**, con la cantidad de mensajes y las conversaciones correspondientes, nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios que haga una IA con **Leer y editar** en Graph esperan a que les des el visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, en **Actividad**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se active por sí sola cuando ocurre algo: una tarea nueva, el resumen de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Al desactivar un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con sus permisos, área, fecha de finalización y último uso. Puedes activar y desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar los permisos, el área o cuánto tiempo dura la conexión. La próxima solicitud usará los cambios. Si el acceso está **Desactivado**, también se cierran todas las sesiones y la IA tendrá que iniciar sesión de nuevo cuando lo actives. Una clave vuelve a funcionar cuando se reactiva el acceso.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones y se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y los permisos que tenía. No incluye nada de lo que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si esa IA ya había iniciado sesión en otro sitio, sigue conectada con los nuevos permisos, salvo que la autorización anterior estuviera desactivada, hubiera caducado o tuviera menos permisos. En esos casos, se cierra esa sesión. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no puede iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, también las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
