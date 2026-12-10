---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph y, con Leer y editar, añadan, pospongan o marquen tareas como hechas, y hagan cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2c7ef6b8baeb9ee2
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las instrucciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído la preparación, incluidos los relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

La IA ve cada tarea en la lista **Tareas** en la que aparece, con el mismo estado: las que parecen hechas están con las tareas hechas, no con las abiertas.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea abierta cuando se lo pidas, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la ha marcado, para que sepas que no has sido tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella ni si tiene un envío programado. Puede marcar como hechas un máximo de 20 tareas al día.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app y puede hacerse un máximo de 20 veces al día. **No hace falta**, **Renombrar** y **Mover** aparecen como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como no necesaria, cambiar la fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine y puede hacerse un máximo de 20 veces al día. Para las rutinas, la conexión debe tener acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a estar abierta, igual que con **Deshacer** en la app. Al deshacer un aplazamiento, la tarea vuelve a aparecer; al deshacer un cambio de nombre, recupera el título anterior, y al deshacer un traslado, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a estar abierta. En el caso de **No hace falta**, puedes deshacerlo durante 5 minutos, igual que en la app.

Al igual que en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece como **IA:** seguido de su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen centrado solo en ese tema. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda al momento y aparece **Deshacer** en **Actividad**. Una regla orienta el trabajo que hace tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste en privado queda fuera.

Si a un borrador le falta completar algo, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** están **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confirma y elige un nombre. Tu Machine se vincula por sí sola, sin reiniciarse. Hace falta completar este paso en ambos casos.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine la credencial de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Tu Machine configura por sí sola su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, una persona administradora debe añadirla en los ajustes de la organización.

La habilidad de The Machine le indica a Claude cuándo debe usar tu Machine: primero, el resumen; después, tus reglas y tu forma de expresarte, antes de redactar nada. Pulsa **Descargar**, junto a **Habilidad de Claude**, y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, en su lugar, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tiene una dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine te muestra qué IA está haciendo la solicitud. Si no puede identificarla, te muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar tú este proceso.

Elige lo que puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder. Luego elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para volver sin conectar nada.

## App oficial o dirección privada

La app oficial es la opción más sencilla: todos usan una misma dirección y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca almacena su contenido.

Con tu dirección privada, todo va cifrado hasta tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo puede acceder a su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si está desactivado, la IA solo puede ver el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats. Está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante, en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

Solo lee mensajes de su ámbito. Algunos nunca salen de tu Machine: los códigos de un solo uso y los enlaces para iniciar sesión; los hilos vinculados a un tablero o proyecto **Solo tú**; los hilos que The Machine haya marcado como sensibles (acuerdos, RR. HH., asuntos legales, salud o dinero); los hilos que mantuviste en privado, y los mensajes eliminados.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones que aparezcan en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no espera: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se active por sí sola cuando ocurre algo: una tarea nueva, un resumen para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. En ese momento, la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes** y **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, ámbito, fecha de finalización y último uso. Desde ahí puedes activar o desactivar **Mensajes**. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. El cambio se aplica en la siguiente solicitud. Si cambias el acceso a **Desactivado**, también se cierran todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave vuelve a funcionar al reactivarla.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Después, mantiene para siempre una línea básica por solicitud, incluso si pulsas **Quitar**: cuándo se hizo, qué conexión la realizó, qué tipo de solicitud era, el resultado y el acceso que tenía. No conserva nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, sigue conectada con el nuevo acceso, a menos que el acceso anterior estuviera desactivado, hubiera caducado o permitiera menos: en esos casos, se cierra esa sesión. Una IA que uses sigue conectada hasta la fecha de finalización; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración, y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén tu Machine segura

Se registran todas las solicitudes, también las rechazadas. Se rechaza una conexión caducada o desactivada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
