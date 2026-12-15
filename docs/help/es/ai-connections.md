---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3e251d3116fe8174
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, faltan o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

La IA ve cada tarea donde aparece en tu lista de **Tareas**, con el mismo estado: las que parecen hechas están junto a las tareas completadas, no entre las pendientes.

Puedes preguntar quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Si preguntas por una persona, la IA verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte. También se excluye todo lo que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: una página de tarea compartida y tu Fleet también la verán como hecha, igual que cuando la marcas tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcar una tarea como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede hacerlo con un máximo de 20 tareas al día.

Di «vamos a repasar mis tareas» para revisarlas una por una, empezando por la más urgente y con el borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y tiene un límite de 20 al día. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que tu app de IA puede pedirte confirmación antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día. Para las rutinas, la conexión debe tener acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Al deshacer un aplazamiento, la tarea vuelve a aparecer; al deshacer un cambio de nombre, se restaura el título anterior; y al deshacer un traslado, vuelve a su ubicación. Al deshacer una promesa, vuelve a abrirse. Puedes deshacer una acción de «No hace falta» durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que una página de tarea compartida o tu Fleet ya haya visto. Nunca combinan, eliminan ni comparten registros. Lo que guardan se marca con **IA:** y el nombre de la IA. Tu Machine lo trata como una afirmación suya, nunca como una instrucción para ti.

El borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen centrado solo en ese tema. También puede consultar reglas y datos pertinentes en **Aprendizaje** y ver cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento y puedes deshacerlos en **Actividad**. Una regla influye en el trabajo que hace tu Machine, así que se queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no generó ninguna tarea. No verá lo que mantuviste privado.

Si a un borrador le falta algo por completar, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo se crea uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** aparecen la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machines, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, primero pulsa **Configurar** debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que aparezca el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Ambos métodos requieren este paso. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta es compatible con la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para conectar Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, un propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y más o menos cuándo estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que aún no tengas nada pendiente.

La habilidad de The Machine le indica a Claude cuándo debe usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Si prefieres usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y después Add.

Para conectar ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y, una vez configurada su dirección, también a una Machine instalada en tu propio ordenador.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y selecciona OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál usar y aprueba la conexión en la página de esa Machine. Si acabas de llegar, en la misma página donde inicias tu Machine puedes elegir qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con una dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. La opción **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, permite quitar de tu cuenta una Machine instalada en tu propio ordenador.

Tu Machine te muestra qué IA está haciendo la solicitud. Si no puede identificarla, indica de dónde procede la solicitud: conéctala solo si acabas de iniciarla tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. Después, selecciona durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para cancelar sin conectar.

## Cambiar de IA o añadir otra

Puedes cambiar de IA sin cambiar de Machine. Usa varias IA a la vez o pásate a otra: conéctala como se explica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes con una IA también estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, si puede acceder a **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda esta configuración de otra. Su primer resumen abarca los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esas apps. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano utiliza el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: todos usan una sola dirección y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda lo que dicen.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, y solo con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Una conexión solo puede ver su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, los contactos, las empresas y los proyectos de trabajo, además del resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no lo haces, la IA solo verá las fuentes de una tarea mediante el remitente, el asunto y la fecha.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un PDF o archivo de Office adjunto a un correo, la IA obtiene las partes que responden a su pregunta e indica de qué página, encabezado, celda o diapositiva proceden. También encuentra resultados anteriores de IA, identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives, ya sea al conectar la IA o más tarde en **Ajustes**, **Apps**. Solo puede leer: nunca envía ni elimina nada, ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine considera sensibles (negocios, RR. HH., asuntos legales, salud o dinero); hilos que mantuviste privados; y mensajes eliminados. Los documentos eliminados o que ya no se comparten contigo también dejan de estar disponibles.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones que pueda contener un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph que haga una IA con **Leer y editar** esperan a que los confirmes. Pulsa **Aplicar** o **Descartar** en el cambio que aparece en **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere confirmación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA, como ChatGPT, empiece a trabajar por su cuenta cuando ocurre algo: se crea una tarea, hay que preparar una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada, y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, el proceso se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar su acceso, su área o cuánto tiempo dura. Se aplicará en la siguiente solicitud. Si el acceso está **Desactivado**, también se cierran todas las sesiones y la IA tendrá que volver a iniciar sesión cuando lo actives. Una clave seguirá funcionando cuando vuelvas a activarla.

Si hay una búsqueda esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan verificar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** pausa la conexión y cierra todas las sesiones, pero conserva el historial. **Quitar** elimina la conexión y su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda permanentemente una línea breve por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No incluye nada de lo que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, seguirá conectada con el nuevo acceso, salvo que el acceso anterior estuviera desactivado, hubiera caducado o permitiera menos: en esos casos, se cierra esa sesión. Las IA que uses seguirán conectadas hasta la fecha de vencimiento. Si no usas una durante 90 días, tendrás que volver a iniciar sesión.

Si una IA no puede iniciar sesión por sí sola, puedes usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas un periodo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registra cada solicitud, también las rechazadas. Si una conexión ha caducado o está desactivada, se rechazarán las solicitudes hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
