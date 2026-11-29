---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también podrán hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: b4c59a0202e04857
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo y las personas y empresas de tu Graph.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la marca **AI:** seguida de su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía nada ni actúa en tu nombre.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales y qué ha cambiado desde la última vez. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así, escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda al instante, y puedes **Deshacer** el cambio en **Actividad**. Una regla guía el trabajo de tu Machine, así que queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

Si a un borrador le falta algo por completar, menciona un archivo que la IA no tiene o solo incluye tu propia dirección, se devuelve a la IA para que lo corrija primero. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Este paso es necesario en ambos casos.

Tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, el propietario debe añadirla en los ajustes de la organización.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o conectar una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA que estén en un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, elimina de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine te muestra qué IA está intentando conectarse. Si no puede identificarla, indica de dónde viene la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## App oficial o dirección privada

La app oficial es la opción más sencilla: tiene una sola dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube retransmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo retransmite la información y no puede leerla.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, y con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. El área de trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas de trabajo, las empresas, los proyectos y el informe del equipo de tu Fleet de trabajo. El área personal incluye el resto. El texto de los mensajes permanece en tu Machine, salvo que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de los mensajes asociados a una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives en la página donde conectas la IA o más tarde, en **Ajustes**, **Apps**. Solo puede leer: nunca envía, elimina ni marca nada.

Solo lee los mensajes de su área. Algunos nunca se comparten: los códigos de un solo uso y los enlaces para iniciar sesión, los mensajes de un tablero o proyecto marcado como **Solo tú**, los hilos que The Machine considera delicados (acuerdos, RR. HH., asuntos legales, salud y dinero), los hilos que has mantenido en privado y los mensajes eliminados.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos consultados, pero nunca su contenido. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones que pueda contener un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperarán a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, en **Actividad**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, se active por su cuenta cuando ocurre algo: una nueva tarea, un informe para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada. Sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, esta deja de actuar al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, con sus permisos, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, el área a la que accede o el tiempo que dura la conexión. El cambio se aplica en la siguiente solicitud. **Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. La información básica de cada solicitud se guarda para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud era, el resultado y los permisos que tenía. No guarda nada de lo que la IA leyó o escribió.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si ya habías iniciado sesión en esa IA, seguirá conectada con los nuevos permisos. Una IA que uses seguirá conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Las IA que no puedan iniciar sesión por su cuenta pueden usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y cuánto tiempo durará, y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Si una conexión ha vencido o está desactivada, se rechaza hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
