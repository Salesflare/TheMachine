---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6c3c58c2bc4514cd
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos con barra. Cada mensaje que lea durante la preparación, incluidos los mensajes relacionados, debe estar dentro del acceso a Trabajo o Personal de la conexión.

Las habilidades siguen en tu Machine si vienen de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Verán cada tarea en la lista **Tareas** donde aparezca, con el mismo estado: las que parecen hechas aparecen con las hechas, no con las pendientes.

Pregunta quién aún te debe algo, qué prometiste o qué se resolvió hace poco. Pregunta por una persona y verán los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verán lo que tu Machine haya escrito a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte. Lo que se base en un mensaje que mantuviste privado queda fuera.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También pueden marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: la página de tarea compartida y tu Fleet también la ven como hecha, igual que cuando la marcas tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Hay un límite de 20 al día.

Di «vamos a revisar mis tareas» para repasarlas una por una, empezando por la más urgente y mostrando el borrador completo. Tú decides qué pasa con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona igual que su botón en la app, con un límite de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** aparecen como cambios, así que tu app de IA puede pedirte confirmación antes.

También pueden marcar una promesa como cumplida o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona igual que su botón en The Machine, con un límite de 20 al día por acción. Para las rutinas hace falta una conexión que pueda ver tanto Trabajo como Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a estar pendiente, igual que con **Deshacer** en la app. Si deshaces una tarea pospuesta, vuelve a aparecer; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un traslado, vuelve a su sitio. Si deshaces una promesa, vuelve a estar pendiente. Puedes deshacer una acción de «No hace falta» durante 5 minutos, igual que en la app.

Al igual que en la app, **Deshacer** no revierte lo que una página de tarea compartida o tu Fleet ya hayan visto. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con el nombre correspondiente, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Los borradores esperan hasta que los leas y pulses Enviar tú. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare queda en The Machine para que lo revises. No se envía nada. Puedes deshacerlo para detenerlo mientras siga en curso.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y **Deshacer** aparece ahí mismo. Lo que pulses tú en la tarjeta no cuenta para el límite diario de la IA.

En ChatGPT, los correos listos aparecen en la tarjeta con **Enviar**. Solo se envían cuando pulsas el botón; tienes unos segundos para **Deshacer**. La propia IA no puede enviarlos. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Esta función está en pruebas: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Al empezar un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos cortos y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan de inmediato y puedes **Deshacer** el cambio en **Actividad**. Las reglas guían el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado queda fuera.

Si a un borrador le falta algún dato, menciona un archivo que no está disponible o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, recibirás uno solo.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección de la app oficial, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machine, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que aparezca el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admita la versión 2 del protocolo de vinculación, enviará las credenciales de vinculación a tu Machine mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, la persona administradora lo añade en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y más o menos cuándo aparecerán tus primeras tareas. Que la lista esté vacía no significa que todavía no haya nada que requiera tu atención.

La habilidad de The Machine le indica a Claude cuándo debe usar tu Machine: primero, el resumen; después, tus reglas y tu estilo, antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. Luego, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y aprueba la conexión en su propia página. ¿Es la primera vez que lo haces? Eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine, y no vuelve a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

Tu Machine te muestra qué IA hace la solicitud. Si no puede identificarla, te muestra de dónde viene la solicitud: conéctala solo si acabas de iniciar esto tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para volver sin conectar nada.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes con una IA también estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen abarca los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esas apps. No se transfieren.

La IA con la que chateas y la IA que ejecuta tu Machine son cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: usa una sola dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube retransmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra de extremo a extremo hasta llegar a tu Machine. La nube solo lo retransmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA que se conectan a través de la app oficial muestran **App oficial**.

## Qué puede ver

Una conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo y tus chats de Slack, WhatsApp y otras apps, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA y los identifica como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo permite leer: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si no está disponible la búsqueda por significado o tarda demasiado, busca por palabras clave.

Solo lee los mensajes de su ámbito. Algunos nunca salen de tu Machine: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine considera sensibles, como los relacionados con acuerdos, recursos humanos, temas legales, salud o dinero; hilos que mantuviste privados; y mensajes eliminados. También desaparecen los documentos eliminados o que ya no se comparten contigo.

Cada lectura aparece en **Actividad** con el número de mensajes y los hilos correspondientes, nunca con el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que haga en tu Graph una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no modifica nada en tu Graph y **Deshacer** revierte el cambio.

## Eventos

**Eventos** permite que una IA como ChatGPT se ponga en marcha automáticamente cuando ocurre algo: aparece una tarea nueva, hay un resumen de una reunión para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad** con **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una vez cada IA conectada, con su acceso, ámbito, fecha de vencimiento y último uso. Desde ahí también puedes activar o desactivar **Mensajes**. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. Se aplicarán la próxima vez que se use la conexión. Si pones el acceso en **Desactivado**, también se cierran todas las sesiones y la IA tendrá que volver a iniciar sesión cuando lo actives. Las claves seguirán funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas no podrán compartir tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las llamadas, incluso las rechazadas. **Desactivar ahora** pausa la conexión y cierra todas las sesiones, pero conserva su historial. **Quitar** elimina la conexión y su historial.

**Actividad** conserva los detalles de cada llamada durante 90 días. Se conserva para siempre una línea básica por llamada, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de llamada fue, el resultado y el acceso que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión con la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera caducado o permitiera menos acceso. En esos casos, la sesión se cierra. Una IA que uses seguirá conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, a menos que elijas menos) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Seguridad

Se registran todas las llamadas, incluso las rechazadas. Si una conexión ha caducado o está desactivada, se rechazan las solicitudes hasta que la cambies. Tu Machine solo guarda una huella de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
