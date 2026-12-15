---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir, posponer o marcar tareas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 90cd5ab836dc1ad5
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que leyó durante la preparación, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas están con las completadas, no con las abiertas.

Pregúntale quién todavía te debe algo, qué prometiste o qué se resolvió hace poco. Pregunta por alguien y verá los datos y las líneas de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se resolvió una promesa. Una conexión solo de Trabajo o Personal ve únicamente esa parte, y no ve nada que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, corregir detalles, campos y etiquetas, o añadir una línea al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: una página de tarea compartida y tu Fleet también la verán como hecha, igual que cuando la marcas tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede marcar un máximo de 20 al día.

Di «vamos a repasar mis tareas» para verlas de una en una: primero la más urgente, con su borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día de cada una. No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte confirmación primero.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día de cada una. Para las rutinas, hace falta una conexión que vea tanto Trabajo como Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a estar abierta, como ocurre con **Deshacer** en la app. Si deshaces una tarea pospuesta, vuelve a aparecer; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un movimiento, vuelve a su ubicación anterior. Si deshaces una promesa, vuelve a estar abierta. Puedes deshacer No hace falta durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:**, con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Un botón hace lo mismo que pedirle algo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

**Hazlo** inicia la tarea, igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. Si deshaces la acción mientras sigue en curso, se detiene.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine solo reescribe el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y sigues teniendo que pulsar Enviar tú. Si deshaces la acción, vuelve el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y tiene la opción **Deshacer** a mano. Las acciones que tú realizas en la tarjeta no cuentan para el límite diario de la IA.

En ChatGPT, el borrador de correo listo aparece en la tarjeta con **Enviar**. Solo se envía cuando lo pulsas, y tienes unos segundos para **Deshacer**. La IA no puede enviarlo. En Claude, **Revisar y enviar** abre el borrador en The Machine.

Esta función está en pruebas: `ai_apps` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema. También puede buscar reglas y datos pertinentes en **Aprendizaje** y leer cómo escribes en cada canal.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan enseguida y puedes deshacerlos desde **Actividad**. Una regla influye en el trabajo de tu Machine, así que se queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado queda fuera.

Un borrador al que le falte algo por completar, un archivo que mencione pero no tenga o que solo incluya tu propia dirección se devuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, recibirás uno solo.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará a tu Machine las credenciales de vinculación mediante un intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, alguien con permisos de propietario debe añadirla en la configuración de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo estarán listas tus primeras tareas, aproximadamente. Si la lista está vacía, no significa que todavía no haya nada que necesite tu atención.

Si tu correo o calendario aún no están conectados, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Solo lo menciona una vez por conversación. Cuando conectes ambos o dejes ese paso para más adelante en el panel, dejará de mencionarlo.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install allí.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y, cuando tiene una dirección, también a una Machine instalada en tu propio ordenador.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál quieres usar y apruébala en su propia página. ¿Es la primera vez que la usas? En la misma página donde inicias tu Machine, eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, elimina de nuevo de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas siguen conectadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está solicitando el acceso. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambiar de IA o añadir otra

Puedes cambiar de IA. Tu Machine no cambia. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA también estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Con cada IA, vuelve a elegir el acceso, qué puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. El primer resumen de la nueva IA abarca los 7 días anteriores.

Tus chats en Claude o ChatGPT se quedan en esas apps. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque elimines una IA desde **Ajustes**, **Apps**. Si cancelas el plan de ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todo el mundo y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA que se conectan mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, contactos, empresas, proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Sin esa opción, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos y chats de Slack, WhatsApp y otras apps, además de los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un PDF o archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA y los identifica como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces para iniciar sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine considera sensibles (negocios, recursos humanos, asuntos legales, salud o dinero); hilos que mantuviste privados; y mensajes eliminados. Los documentos eliminados o que ya no se comparten contigo también dejan de estar disponibles.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en tu Graph que haga una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, renombrarla o marcarla como no necesaria no requiere aprobación: no cambia nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando pasa algo: se crea una tarea, hay una reunión para la que preparar un resumen para mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe el título y una breve explicación, nada que no pudiera leer ya, y nunca recibe información anterior al evento.

Sigue sin poder enviar nada, y sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver todas las IA que se han conectado, cada una una sola vez, con su acceso, área, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el área o la duración. La siguiente solicitud usará la nueva configuración. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave seguirá funcionando cuando lo vuelvas a activar.

Si hay una búsqueda esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba la nueva configuración antes de devolver las respuestas. Si desactivas el acceso, se detiene el envío de respuestas con tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con la nueva configuración se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y el acceso que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva aprobación sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que la anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En ese caso, la sesión se cerrará. Las IA que uses mantendrán la sesión iniciada hasta la fecha de finalización. Si no usas una durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
