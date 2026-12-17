---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con el permiso Leer y editar, también pueden añadir, posponer o marcar tareas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: f4066746558db6a4
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones MCP también pueden mostrarlas como comandos de barra. Cada mensaje que lea para prepararse, incluidos los mensajes relacionados, debe estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Verán cada tarea en la lista de **Tareas** donde la tengas, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregunta quién todavía tiene algo pendiente contigo, qué prometiste o qué se resolvió últimamente. Si preguntas por alguien, verán los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verán lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte, y no ve nada basado en mensajes que mantuviste en privado.

Con **Leer y editar**, también pueden añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También pueden marcar como hecha una tarea pendiente si se lo pides, por ejemplo, «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No pueden marcarla como hecha mientras tu Machine esté trabajando en ella ni si tiene un envío programado. Además, pueden marcar como hechas un máximo de 20 tareas al día.

Di «vamos a repasar mis tareas» para revisarlas una por una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, si lo pides: «pospón la factura hasta el lunes». Cada opción funciona como su botón en la app, con un máximo de 20 usos al día. No hace falta, Renombrar y Mover se registran como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada opción funciona como su botón en The Machine, con un máximo de 20 usos al día. Para las rutinas hace falta una conexión que tenga acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a quedar pendiente, igual que al usar **Deshacer** en la app. Si deshaces un aplazamiento, la tarea vuelve a su estado anterior; si deshaces un cambio de nombre, se restaura el título anterior; y si deshaces un traslado, vuelve a su sitio. Si deshaces una promesa, vuelve a quedar pendiente. Puedes deshacer la opción No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que una página de tarea compartida o tu Fleet ya hayan visto. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Un borrador queda pendiente hasta que lo leas y pulses Enviar. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat. Cada tarjeta incluye las opciones **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Los botones hacen lo mismo que pedirle algo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con la opción **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas pendientes de esa lista. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y luego usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no incluye ciertas tareas, pídele a la IA que te muestre **Más tarde**, **Hecho** o más tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare quedará pendiente en The Machine; no se enviará nada. Deshacer la detiene mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine reescribe solo el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y sigues siendo tú quien pulsa Enviar. Deshacer restaura el borrador anterior.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. Si venías de una lista, la tarea vuelve a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía puedes deshacer el envío.

La tarea solo indica **Enviado** cuando se confirma el envío. Si se tarda en saberlo, usa **Volver a comprobar**. Si no se envió, la tarea explica el motivo de un envío realizado desde esa conexión. En Claude, **Revisar y enviar** abre el borrador en The Machine. La propia IA no puede enviarlo.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un informe breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe lo que le has pedido, puede obtener un informe sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que escribiste últimamente a alguien, para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o con palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que decidas en el chat. Los datos se guardan enseguida, y puedes usar **Deshacer** en **Actividad**. Una regla influye en el trabajo de tu Machine, así que queda pendiente en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá lo que mantuviste en privado.

Si a un borrador le falta algo por rellenar, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** encontrarás **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Necesitas hacerlo en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, le enviará a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura por sí sola su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, la persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído en la primera revisión y cuándo estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que todavía no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y también sabe dónde conectarlos, en **Conexiones**. Lo mencionará como máximo una vez por conversación. Dejará de hacerlo cuando conectes ambos o descartes ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién vas a reunirte, o di «léeme el informe» para escuchar una versión breve del resumen de la mañana. Puede leer tu calendario, pero no añadir ni modificar eventos.

Pregúntale qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el informe, y tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. Luego, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine de tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y luego aprueba la conexión en la página de esa Machine. ¿Acabas de empezar? Elige qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo conectado a tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. La opción **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine de tu propio ordenador.

En una Machine de tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas permanecen. Todavía no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA solicita el acceso. Si no puede identificarla, muestra de dónde viene la solicitud. Conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. De lo contrario, tendrá acceso a ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin hacer cambios.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Los datos que guardes con una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, qué puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos permisos de otra. Su primer informe abarca los últimos 7 días.

Tus chats en Claude o ChatGPT permanecen en esas apps. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una sola dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo queda cifrado hasta llegar a tu Machine. La nube solo transmite la información y no puede leerla.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el nivel de acceso que elijas. En **Ajustes**, **Apps**, una IA conectada desde la app oficial muestra **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Team Graph de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta e indica la página, el encabezado, las celdas o la diapositiva de las que proceden. También encuentra resultados anteriores de IA, identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Las notas de reuniones son las que añades a una reunión, las que escribe The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto de **Solo tú**; hilos que The Machine considera sensibles (negocios, recursos humanos, asuntos legales, salud o dinero); hilos que mantuviste en privado; y mensajes eliminados. También deja de estar disponible un documento que hayas eliminado o que ya no tengas compartido contigo.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos consultados, pero nunca el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios de Graph que proponga una IA con **Leer y editar** quedarán pendientes de tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permiten que una IA como ChatGPT se active por su cuenta cuando ocurre algo: se crea una tarea, hay una reunión que requiere un informe para mañana o vence una promesa al día siguiente. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al evento.

Aun así, no puede enviar nada. Sus cambios aparecen en **Actividad**, con la opción **Deshacer**. Si desactivas un evento o la IA, se detiene enseguida.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA conectada, junto con sus permisos, área, fecha de vencimiento y último uso. Desde ahí también puedes activar o desactivar **Mensajes**. Pulsa **Cambiar** para modificar sus permisos, el área a la que tiene acceso o cuánto duran. La siguiente solicitud usará los nuevos ajustes. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si hay una búsqueda esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de enviar las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no puedan comprobarse con los nuevos ajustes permanecerán en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea sencilla por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, el resultado y los permisos disponibles. No incluye nada de lo que la IA haya leído o escrito.

Cuando vuelvas a iniciar sesión con la misma IA, la nueva aprobación sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que los permisos anteriores estuvieran desactivados, hubieran caducado o fueran más limitados. En esos casos, se cerrará esa sesión. Una IA que uses seguirá conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas un plazo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza una conexión desactivada o vencida hasta que la cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
