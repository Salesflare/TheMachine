---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 52594f2ed23b6ba5
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo y las personas y empresas de tu Graph.

Ven cada tarea en el lugar de tu lista de **Tareas**, con el mismo estado: las que aparecen como hechas están con las tareas hechas, no con las pendientes.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También pueden marcar como hecha una tarea pendiente cuando se lo pidas, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: una página de tarea compartida y tu Fleet también la muestran como hecha, igual que cuando la marcas tú. La tarea indica qué IA la ha marcado, para que veas que no has sido tú. No pueden marcar una tarea como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y pueden hacerlo con un máximo de 20 tareas al día.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app, con un máximo de 20 al día por acción. No hace falta, Renombrar y Mover aparecen como cambios, así que tu app de IA puede pedirte que los confirmes antes.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine, con un máximo de 20 al día por acción. Las rutinas necesitan una conexión que tenga acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a aparecer; al deshacer un cambio de nombre, se recupera el título anterior; y al deshacer un traslado, vuelve a su lugar. Al deshacer una promesa, vuelve a abrirse. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no retira lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** seguido de su nombre, y tu Machine lo trata como información aportada por esa IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar tú. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde la última vez que estuvo. Cuando sabe qué le has pedido, puede recibir un resumen solo de ese tema. También puede leer lo que hay en **Aprendizaje**: tus reglas, datos generales y cómo escribes en cada canal. Así escribe como lo harías tú.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda enseguida y aparece en **Actividad** con la opción **Deshacer**. Una regla influye en el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido en privado no se muestra.

Si a un borrador le falta información, menciona un archivo que no está adjunto o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que sirve para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Puedes copiar cada una con **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página en tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Este paso es necesario para las dos opciones.

Tu Machine configurará automáticamente su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, una persona propietaria tiene que añadirla en los ajustes de la organización.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu estilo. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade en su lugar un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál quieres usar y aprueba la conexión en la página de esa Machine. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la solicitud. Si no puede identificarla, te indica de dónde viene la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a cuáles puede acceder. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**. Pulsa **Conectar** o **Cancelar** para volver sin conectar.

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo va cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, tu Machine decide. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA que se conectan a través de la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes no sale de tu Machine a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de los mensajes relacionados con una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo y tus chats de Slack, WhatsApp y otras apps. Está desactivado hasta que lo actives, ya sea en la página de conexión o más adelante en **Ajustes**, **Apps**. Solo permite leer: nunca envía ni elimina nada, ni marca nada.

Solo lee mensajes de su área. Algunos mensajes nunca salen de tu Machine: códigos de un solo uso y enlaces de inicio de sesión, mensajes de un tablero o proyecto **Solo tú**, conversaciones que The Machine ha considerado delicadas (negocios, RR. HH., asuntos legales, Salud o dinero), conversaciones que has mantenido en privado y mensajes eliminados.

Cada lectura aparece en **Actividad** con el número de mensajes y las conversaciones correspondientes, pero nunca con el texto. Tu Machine entrega el texto como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que una IA con **Leer y editar** haga en tu Graph esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no cambia nada en tu Graph y puedes deshacerlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se inicie por su cuenta cuando pasa algo: aparece una tarea nueva, se prepara un informe para una reunión de mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe el título y un breve motivo, nada que no pudiera leer ya, y nunca recibe información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes** y **Apps** para ver una vez cada IA que se ha conectado, junto con sus permisos, área, fecha de finalización y último uso. Puedes activar y desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar sus permisos, el área a la que accede o durante cuánto tiempo. Los cambios se aplican en la siguiente solicitud. Si el acceso está **Desactivado**, también se cierran todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave vuelve a funcionar cuando se reactiva.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y los permisos que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, sigue conectada con los nuevos permisos, salvo que los anteriores estuvieran desactivados, hubieran caducado o permitieran menos acceso. En esos casos, se cierra la sesión. Una IA que uses mantiene la sesión iniciada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración, y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Una conexión que haya caducado o esté desactivada se rechaza hasta que la cambies. Tu Machine solo conserva una huella digital de cada sesión, así que una copia de esos datos no permite acceder.
