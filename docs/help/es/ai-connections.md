---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 41653e248bd5f7cc
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo y las personas y empresas de tu Graph.

Ven cada tarea en el mismo lugar que en tu lista de **Tareas**, con el mismo estado: las que parecen hechas están con las tareas hechas, no con las pendientes.

Con **Leer y editar**, también pueden añadir tareas o borradores de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También pueden marcar como hecha una tarea pendiente cuando se lo pidas, por ejemplo: «marca como hecho el del contrato». Funciona igual que **Marcar como hecho** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la ha marcado, para que veas que no has sido tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella ni mientras tenga un envío programado. Pueden hacerlo como máximo 20 veces al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal cuando se lo pides, por ejemplo: «pospón la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app, con un máximo de 20 al día. Las acciones No hace falta, Renombrar y Mover quedan marcadas como cambios, así que tu app de IA puede pedirte que las confirmes primero.

También pueden marcar una promesa como hecha o como No hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día. Las rutinas necesitan una conexión que permita ver tanto Trabajo como Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a estar abierta, igual que cuando usas **Deshacer** en la app. Al deshacer una acción de posponer, la tarea vuelve a su estado anterior; al deshacer un cambio de nombre, recupera el título anterior; y al deshacer un movimiento, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a estar abierta. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan queda marcado como **IA:**, seguido de su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Los borradores esperan hasta que los leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Al empezar un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde la última vez que te visitó. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema concreto. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda de inmediato y puedes **Deshacer** el cambio en **Actividad**. Una regla guía el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Con **Mensajes** activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantengas en privado queda fuera.

Si a un borrador le falta algo por rellenar, menciona un archivo que no tiene o solo incluye tu propia dirección, se lo devuelve a la IA para que lo corrija primero. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conectar una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tienes una Machine en tu ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Este paso es necesario en ambos casos.

Si la cuenta es compatible con la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

A continuación, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, alguien con permisos de propietario debe añadirla en los ajustes de la organización.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero consulta el resumen y tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y, cuando tiene una dirección, también a una Machine en tu ordenador.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y selecciona OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y luego aprueba la conexión en su propia página. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel de control seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu ordenador.

Tu Machine te muestra qué IA está haciendo la solicitud. Si no puede identificarla, te muestra de dónde viene la solicitud. Conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin hacer nada.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo va cifrado hasta tu Machine. El servicio en la nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA que se conectan mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo puede leer: nunca envía ni elimina nada, ni marca nada.

Solo lee mensajes de su área. Algunos nunca salen de tu Machine: los códigos de un solo uso y los enlaces de inicio de sesión; los mensajes de tableros o proyectos **Solo tú**; los hilos que The Machine considera sensibles, como los relacionados con acuerdos, RR. HH., asuntos legales, salud o dinero; los hilos que hayas mantenido en privado; y los mensajes eliminados.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones que aparezcan en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph que haga una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como No hace falta no requiere aprobación: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se active por su cuenta cuando ocurre algo, como la creación de una tarea, un resumen de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, una sola vez, junto con su acceso, área, fecha de caducidad y último uso. Puedes activar y desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el área o el tiempo que dura. La próxima solicitud usará los nuevos ajustes. Si el acceso está **Desactivado**, también se cierran todas las sesiones y la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando vuelvas a activarla.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero el historial se conserva. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Para siempre queda una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, sigue conectada con el nuevo nivel de acceso, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, se cierra esa sesión. Una IA que usas mantiene la sesión iniciada hasta la fecha de caducidad. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y su duración, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza cualquier conexión que haya caducado o esté desactivada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
