---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con Leer y editar, también podrán añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a1e8c5eb4103f9f8
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que se hayan leído durante la preparación, incluidos los relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Ven cada tarea en la lista **Tareas** donde la tengas, con el mismo estado: las que aparecen como hechas están con las hechas, no con las abiertas.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto hace poco. Si preguntas por alguien, verá los datos y las líneas de resumen que escribiste, además de las promesas que aparecen en la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión con acceso solo al trabajo o a lo personal solo ve esa parte, y no verá nada que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó para que sepas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede marcar como hechas un máximo de 20 tareas al día.

Di «vamos a repasar mis tareas» para ir una por una, empezando por la más urgente y con su borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando se lo pides: «pospón la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día por acción. Las acciones No hace falta, Renombrar y Mover se marcan como cambios para que tu app de IA pueda pedirte confirmación antes.

También pueden marcar una promesa como hecha o como que no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día por acción. Para usar rutinas, la conexión debe tener acceso tanto al trabajo como a lo personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad** con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, volverá a estar abierta, igual que al usar **Deshacer** en la app. Si deshaces una tarea pospuesta, volverá a estar como antes; si deshaces un cambio de nombre, recuperará el título anterior; y si deshaces un movimiento, volverá a su lugar. Si deshaces una promesa, volverá a estar abierta. Puedes deshacer No hace falta durante 5 minutos, igual que en la app.

Al igual que en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca fusionan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Los borradores esperan a que los leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, cada una con las opciones **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: tienen los mismos límites y cada cambio aparece en **Actividad** con la opción **Deshacer**.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare se queda en The Machine a la espera de que actúes. No se envía nada. Si deshaces la acción mientras sigue en curso, se detendrá.

Estamos probando esta función: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento y puedes usar **Deshacer** en **Actividad**. Las reglas sirven para orientar el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado no se comparte.

Si a un borrador le falta algo por completar, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que es la misma para todas las Machine: `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Necesitas hacer esto en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine las credenciales de vinculación mediante un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, el propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y cuándo calcula que estarán listas tus primeras tareas. Si la lista está vacía, no significa que no haya nada que necesite tu atención.

La habilidad de The Machine indica a Claude cuándo debe usar tu Machine: primero, el resumen; y antes de redactar nada, tus reglas y tu estilo. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y después Add.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tiene su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una, elige esta Machine y apruébala en su propia página. Si es la primera vez, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. La opción **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine muestra qué IA está haciendo la petición. Si no puede identificarla, muestra de dónde procede la petición: conéctala solo si acabas de iniciar tú este proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para volver sin conectar.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Las reglas se aplican a todas cuando las apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y la duración. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen abarca los 7 días anteriores.

Tus chats en Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano usa el modelo que aparece en **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una misma dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, tu Machine es quien decide. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que elegiste. En **Ajustes**, **Apps**, las IA que se conectaron mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. El trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas del trabajo, las empresas, los proyectos y el resumen del equipo de tu Fleet de trabajo. Lo personal incluye el resto. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Sin esa opción, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un PDF o archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, indicados como tales.

También puede leer tus notas de Obsidian aunque desactives Mensajes. Mensajes está desactivado hasta que lo actives en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee mensajes de su área. Algunos nunca salen de tu Machine: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto de **Solo tú**, hilos que The Machine considera sensibles (negocios, recursos humanos, temas legales, salud o dinero), hilos que mantuviste privados y mensajes eliminados. Los documentos eliminados o que ya no se hayan compartido contigo también dejan de estar disponibles.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos para que la IA no siga instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que una IA con **Leer y editar** haga en Graph esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como que no hace falta no requiere confirmación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permiten que una IA, como ChatGPT, empiece por su cuenta cuando ocurre algo: una tarea nueva, el informe de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad** con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una vez cada IA que se haya conectado, junto con su acceso, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el área o la duración. La siguiente solicitud usará los nuevos ajustes. Si cambias el acceso a **Desactivado**, también finalizan todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives otra vez. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si hay una búsqueda esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: finalizan todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, cuál fue el resultado y qué acceso tenía. No incluye nada de lo que la IA leyó o escribió.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, seguirá conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera caducado o permitiera menos acceso. En esos casos, la sesión finaliza. Una IA que uses seguirá conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que iniciar sesión otra vez.

Si una IA no puede iniciar sesión por su cuenta, puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Si una conexión ha caducado o está desactivada, se rechaza hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
