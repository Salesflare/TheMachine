---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir, posponer o marcar tareas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: c03d0a13cbe97c08
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra diagonal. Todos los mensajes que lea para preparar una respuesta, incluidos los relacionados, deben estar dentro del acceso de Trabajo o Personal de la conexión.

Las habilidades permanecen en tu Machine si proceden de notas o si sus fuentes son privadas, faltan o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

Verá cada tarea en el mismo sitio que aparece en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las abiertas.

Pregúntale quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Si preguntas por alguien, verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión limitada a Trabajo o Personal solo ve esa parte, y no verá nada que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de alguien.

También puede marcar como hecha una tarea abierta cuando se lo pidas, por ejemplo, «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcar una tarea como hecha mientras tu Machine está trabajando en ella o tiene un envío programado, y puede marcar como hechas 20 al día como máximo.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal cuando se lo pides, por ejemplo: «pospón la de la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app, con un máximo de 20 al día de cada una. No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte confirmación antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine, con un máximo de 20 al día de cada una. Para las rutinas, la conexión debe tener acceso tanto a Trabajo como a Personal. Las rutinas nuevas o modificadas permanecen en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer una tarea pospuesta la devuelve a su estado anterior, deshacer un cambio de nombre recupera el título anterior y deshacer un traslado la devuelve a su sitio. Deshacer una promesa la vuelve a abrir. Puedes deshacer No hace falta durante 5 minutos, igual que en la app.

Al igual que en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como algo que afirma esa IA, nunca como una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar tú. Una IA conectada nunca envía mensajes ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que actúe el servicio de IA, aquí aparece el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con las opciones **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también incluye tareas de **Esperando a otros**. Pulsa ese encabezado para ver en los resultados las demás tareas pendientes de otros. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo. Después, usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA **Más tarde**, **Hecho** u otras tareas.

**Hazlo** inicia la tarea, igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. Deshacer detiene la tarea mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no encaja con el borrador, también la actualiza. Deshacer recupera ambos.

El borrador de correo conserva la despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas una redacción exacta, The Machine la conserva tal como la escribiste. Aun así, tienes que leer el nuevo borrador y pulsar Enviar tú.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, sigue abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** para enviar un borrador de correo listo. Si venías de una lista, la tarea vuelve a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía estás a tiempo de deshacerlo.

El borrador solo indica **Enviado** cuando se confirma el envío. El envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un nuevo borrador de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del error en la conexión que realizó el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine. La IA no puede enviarlo.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y ver cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que has escrito a alguien últimamente para que el borrador suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda al instante y aparece en **Actividad**, con **Deshacer**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá lo que mantuviste privado.

Si a un borrador le falta algo por completar, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** están **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Necesitas hacerlo en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía las credenciales de vinculación a tu Machine mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, una persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y más o menos cuándo estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que todavía no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y también sabe dónde conectarlos, en **Conexiones**. Lo mencionará como máximo una vez por conversación. Dejará de hacerlo cuando conectes ambos o aparques ese paso en el panel.

Pregúntale qué tienes en el calendario y con quién te reúnes, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer el calendario, pero no añadir ni modificar eventos.

Pregúntale qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu forma de expresarte. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize y Skills, y súbela.

Para usar una dirección en Claude, abre Customize y Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y a una Machine instalada en tu ordenador cuando ya tiene una dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en su propia página. ¿Es la primera vez? En esa misma página, donde inicias tu Machine, eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con una dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu ordenador.

En una Machine instalada en tu ordenador, al aprobar una IA se abre la página del panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobar desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Después, **Conectar** te la pedirá. `assistant passkey reset` la elimina, pero las IA conectadas siguen vinculadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está solicitando acceso. Si no puede identificarla, indica de dónde procede la solicitud: conéctala solo si acabas de iniciar el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige qué puede ver. Si no, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** permanece en tu Machine. Un dato que guardes desde una IA también estará disponible para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen revisa los últimos 7 días.

Tus chats en Claude o ChatGPT permanecen en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción sencilla: una sola dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube redirige las solicitudes y nunca almacena lo que contienen.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo redirige y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes permanece en tu Machine a menos que actives **Mensajes**. Sin esa opción, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

Si se trata de un documento, un PDF o un archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta e indica la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian aunque Mensajes esté desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Los resultados exactos aparecen antes que los menos precisos, y la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas ellas en los canales que hayas indicado. Menciona el ID de la cuenta para buscar solo en una. Cuando la app proporciona la identidad de la cuenta, los remitentes de los chats se identifican mediante ella.

La búsqueda indica dónde ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se sabe. No busca notificaciones del móvil. Telegram excluye bots y canales, y solo lee chats silenciados o archivados si los incluyes.

Las notas de reuniones incluyen las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su ámbito. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto de **Solo tú**, hilos que The Machine haya considerado sensibles (acuerdos, RR. HH., asuntos legales, salud, dinero), hilos que mantuviste privados y mensajes eliminados. También deja de estar disponible un documento eliminado o que ya no se haya compartido contigo.

Cada lectura aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca su contenido. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios en tu Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, renombrarla o marcarla como no necesaria no espera: no cambia nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT se active por su cuenta cuando ocurre algo: una tarea nueva, el resumen de una reunión del día siguiente o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada. Sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada una sola vez, con su acceso, ámbito, fecha de vencimiento y último uso. Desde ahí puedes activar o desactivar **Mensajes**. Pulsa **Cambiar** para modificar el acceso, el ámbito o la duración. La siguiente solicitud usará los nuevos ajustes. El acceso **Desactivado** también cierra todas las sesiones, así que la IA deberá iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Al desactivar el acceso, las respuestas dejan de compartir tus datos. Si limitas el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes permanecen en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** pausa la conexión: se cierran todas las sesiones, pero se conserva el historial. **Quitar** elimina la conexión y su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se mantiene para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud era, el resultado y qué acceso tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, sigue conectada con el nuevo acceso, salvo que el anterior estuviera desactivado, hubiera vencido o permitiera menos: en esos casos, la sesión se cierra. Una IA que usas permanece conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluso las rechazadas. Se rechaza una conexión vencida o desactivada hasta que la cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no sirve para acceder.
