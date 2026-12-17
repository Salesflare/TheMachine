---
title: Conectar otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 701c4279b6e4eaa1
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todo mensaje que lea al prepararse, incluidos los mensajes relacionados, debe estar dentro del acceso a Work o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su conversación está vinculada a un proyecto de **Solo tú**.

Ven cada tarea en la lista de **Tareas** en la que aparece, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregúntale quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por alguien y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión limitada a Work o Personal solo ve esa parte, y no verá nada basado en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo, «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó para que veas que no fuiste tú. No pueden marcar una tarea como hecha mientras tu Machine está trabajando en ella o tiene un envío programado, y pueden marcar un máximo de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas de una en una, en el orden de **Para ti**, con cada borrador completo. Tú decides qué pasa con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Work y Personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada opción funciona como su botón en la app, con un máximo de 20 usos al día. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que la app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como innecesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada opción funciona como su botón en The Machine, con un máximo de 20 usos al día. Para las rutinas, la conexión debe tener acceso a Work y Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Al deshacer una tarea marcada como hecha, vuelve a estar pendiente, igual que con **Deshacer** en la app. Al deshacer una tarea pospuesta, vuelve a aparecer; al deshacer un cambio de nombre, se restaura el título anterior; y al deshacer un traslado, vuelve a su ubicación anterior. Al deshacer una promesa, vuelve a estar pendiente. La opción **No hace falta** se puede deshacer durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la etiqueta **IA:** y su nombre. Tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador espera a que lo leas y pulses Enviar. Una IA conectada nunca envía un mensaje ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las demás tareas pendientes de otros. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Pídele a la IA **Más tarde**, **Hecho** u otras tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea, igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. **Deshacer** la detiene mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decirle en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no coincide con el borrador, también la actualiza. **Deshacer** restaura ambos.

El borrador de correo conserva la despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Aun así, tienes que leer el borrador nuevo y pulsar Enviar.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. La tarea vuelve a la lista si venías de ella. **Deshacer** aparece cuando The Machine confirma el periodo de espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía puedes deshacer el envío.

El borrador indica **Enviado** solo cuando se confirma el envío. Un envío puede dejar una tarea pendiente, y marcar una tarea como hecha no envía su borrador. Si hay un borrador nuevo en la misma tarea, tiene su propio estado. Si la confirmación tarda, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del error en la conexión que intentó enviarlo.

En Claude, **Revisar y enviar** abre el borrador en The Machine. La propia IA no puede enviarlo.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un informe breve: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un informe solo sobre ese tema. También puede consultar reglas y datos relevantes en **Aprendizaje** y ver cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que has escrito a alguien últimamente, para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan enseguida, con **Deshacer** en **Actividad**. Las reglas orientan el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué ocurrió. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá lo que mantuviste privado.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, se devuelve primero a la IA para que lo corrija. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** están **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección de la app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará a tu Machine la credencial de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, la persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo calcula que estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que aún no haya nada que necesite tu atención.

Si todavía no has conectado tu correo o calendario, la IA lo sabe y te indica dónde conectarlo, en **Conexiones**. Lo menciona como máximo una vez por conversación. Deja de hacerlo cuando conectas ambos o descartas ese paso en el panel.

Pregúntale a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Lee tu calendario, pero no puede añadir ni cambiar eventos.

Pregúntale a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el informe, después tus reglas y tu estilo antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. En Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. Si acabas de empezar, eliges lo que Claude o ChatGPT pueden hacer en la misma página en la que inicias tu Machine, y no te lo volverá a preguntar. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página del panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas seguirán conectadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine indica qué IA está haciendo la solicitud. Si no puede saberlo, indica de dónde procede: conéctala solo si acabas de iniciar tú la conexión.

Elige lo que puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Work y Personal, elige lo que puede ver. De lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazarla sin darle acceso.

## Cambiar de IA o añadir otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o cambia a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanecen en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Cuando apruebes una regla, se aplicará a todas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y la duración. Una IA nueva nunca hereda estos ajustes de otra. Su primer informe revisa los últimos 7 días.

Tus chats de Claude o ChatGPT permanecen en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una sola dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube reenvía las solicitudes, pero nunca almacena su contenido.

Con tu dirección privada, todo se cifra de extremo a extremo hasta llegar a tu Machine. La nube solo lo reenvía y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Work incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el informe del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine, a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, mensajes de Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de las reuniones que la IA no puede ver.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces para iniciar sesión; conversaciones vinculadas a un tablero o proyecto de **Solo tú**; conversaciones que The Machine considera delicadas (negocios, recursos humanos, asuntos legales, salud o dinero); conversaciones que mantuviste privadas; y mensajes eliminados. Los documentos eliminados o que ya no se hayan compartido contigo tampoco están disponibles.

Cada lectura aparece en su **Actividad** con el número de mensajes y las conversaciones, nunca con el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones que haya en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph que haga una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como innecesaria no requiere aprobación: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA, como ChatGPT, empiece a trabajar por su cuenta cuando ocurre algo: una tarea nueva, un informe para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe entonces su título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, con su acceso, área, fecha de vencimiento y último uso. Puedes activar y desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar el acceso, el área o la duración. Se aplicará en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave vuelve a funcionar al reactivarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Al desactivar el acceso, impides que esas respuestas compartan tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes permanecerán en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** pausa la conexión y cierra todas las sesiones, pero conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Mantiene para siempre una línea básica por solicitud, también después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y el acceso que tenía. No contiene nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, permanece conectada con el nuevo acceso, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, se cierra la sesión. Una IA que uses seguirá conectada hasta la fecha de vencimiento; si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas un plazo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantener la seguridad

Se registran todas las solicitudes, también las rechazadas. Se rechaza toda conexión caducada o desactivada hasta que la cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder.
