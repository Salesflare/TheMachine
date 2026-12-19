---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e35bd15ffb42c163
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pide a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído al preparar la respuesta, incluidos los relacionados, deben ajustarse al acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea en la lista **Tareas** en la que aparezca, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las abiertas.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases del resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine haya escrito a partir de tus mensajes, como la forma en que se cumplió una promesa. Una conexión que solo tenga acceso a Trabajo o Personal verá solo esa parte. Lo que dependa de un mensaje que mantuviste privado no aparecerá.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

Si se lo pides, también puede marcar como hecha una tarea abierta, por ejemplo: «Marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: una página de tarea compartida y tu Fleet también la verán como hecha, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella ni mientras tenga un envío programado. El límite es de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una por una en el orden de **Para ti**, con cada borrador completo. Tú decides qué pasa con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal, cuando lo pidas: «pospón la factura hasta el lunes». Cada acción funciona como su botón en la app, con un límite de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También pueden marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un límite de 20 al día por acción. Para las rutinas hace falta una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, se vuelve a abrir, igual que con **Deshacer** en la app. Si deshaces una posposición, la tarea vuelve a aparecer; si deshaces un cambio de nombre, se restaura el título anterior; y si deshaces un cambio de ubicación, vuelve a su sitio. Si deshaces una promesa, se vuelve a abrir. Puedes deshacer «No hace falta» durante 5 minutos, igual que en la app.

Igual que en la app, deshacer no revierte lo que una página de tarea compartida o tu Fleet ya hayan visto. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** seguido de su nombre, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú mismo o permite que una IA conectada envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Está desactivado en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat, también hacen falta **Leer y editar** y **Mensajes**.

Pide a la IA que te muestre o lea el correo completo, incluidos el remitente, los destinatarios, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, revísalo de nuevo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto, desde la misma cuenta y a los mismos destinatarios, la IA puede mostrarte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, puedes pedir a la IA que lo deshaga o usar **Deshacer** en **Actividad** o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, volverá a ser un borrador, siempre que el envío no haya empezado. Cada conexión puede dejar en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram incluye un enlace a la tarea para que puedas deshacer el envío. Puedes activar el envío aunque las notificaciones estén desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y las palabras que dijo haber enviado. Esas palabras se quedan en **Actividad** y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes para seguir tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesita una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasar tus respuestas juntas y The Machine retoma la misma tarea. Si una pregunta ha cambiado, tu IA vuelve a comprobarla. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reiniciará el trabajo.

## Añade contexto o pasa el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1.500 caracteres cada una, incluidos los enlaces. La nota aparece en el chat de la tarea con el nombre de la IA. The Machine la lee la próxima vez que prepara esa tarea. No abre los enlaces, inicia el trabajo ni modifica un borrador. **Deshacer**, en **Actividad**, revierte el cambio.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a Trabajo y Personal y tener **Mensajes** activado. De lo contrario, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pide Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si una tarea pregunta algo y puede continuar, puedes darle tu respuesta a la IA. Si no puede empezar o aceptar una respuesta, te indicará que vayas a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si se está ejecutando un trabajo de programación, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer resultados recientes de The Machine. No ve registros sin procesar ni datos de entrada de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a la ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a su servicio de IA, aquí muestra el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Un botón hace lo mismo que pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también incluye tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las tareas restantes que están esperando. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Pide a la IA **Más tarde**, **Hecho** o más tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. Puedes deshacerlo para detener el trabajo mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no encaja con el borrador, también la actualiza. Al deshacer, se restauran ambos.

El borrador de correo conserva la despedida y tu nombre. Al enviarlo, se añade aparte el bloque de firma que tengas configurado. Si especificas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, se queda abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios al abrir una tarea o volver al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. Si venías de una lista, la tarea vuelve a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía puedes deshacer el envío.

El borrador indica **Enviado** solo cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo en la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del error en la conexión desde la que se hizo el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si **Mensajes** está activado, también puede ver lo que escribiste a alguien hace poco para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que decidáis en el chat. Los datos se guardan al momento, con **Deshacer** en **Actividad**. Las reglas orientan el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué resultado tuvo. Si **Mensajes** está activado, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que mantuviste privado no aparece.

Un borrador al que le falte algo por rellenar, que mencione un archivo que no tiene o que solo incluya tu propia dirección vuelve a la IA para que lo corrija antes. Si una IA pide dos veces seguidas la misma tarea o el mismo borrador, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** están **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección de la app oficial, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula por sí sola, sin reiniciarse. Hace falta en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine sus credenciales de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura por sí sola su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En Team y Enterprise, un propietario debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregunta a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y aproximadamente cuándo estarán listas tus primeras tareas. Si la lista está vacía en ese momento, no significa que no haya nada pendiente para ti.

Si todavía no has conectado tu correo o calendario, la IA lo sabe y te indicará dónde conectarlos, en **Conexiones**. Lo menciona como máximo una vez por conversación. Deja de hacerlo cuando ambos estén conectados o cuando pospongas ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el resumen» para escuchar una versión breve de tu resumen matutino. Puede leer el calendario, pero no añadir ni modificar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajuste. Revisa y confirma cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu voz. Pulsa **Descargar**, junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y apruébala en su propia página. Si es la primera vez, eliges qué puede hacer Claude o ChatGPT en la misma página en la que inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo en tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página del panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde esté tu Machine y añade una clave de acceso. **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina, pero las IA conectadas se quedan. Todavía no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando acceso. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder. De lo contrario, tendrá acceso a ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año**, que es la opción predeterminada. Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin conceder acceso.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine se queda. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se queda en tu Machine. Un dato que guardes desde una IA estará disponible para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen abarca los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: todo el mundo usa una misma dirección y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo va cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo accede una IA que hayas aprobado en su página, con el acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran la etiqueta **App oficial**.

## Qué puede ver

Una conexión solo ve su ámbito. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, los contactos, las empresas, los proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Sin esa opción, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, un PDF o un archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. **Mensajes** permite que la IA lea. Para enviar un borrador aprobado, hace falta activar por separado **Enviar cuando lo diga**.

Para abrir una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje con las respuestas cercanas y puede leer mensajes anteriores o posteriores, además del resto de un correo o una nota de reunión largos. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si la búsqueda solo abarca una parte de la conversación, pregunta por un intervalo de fechas más corto o por una cuenta concreta.

Pide a la IA que busque en una app o cuenta concreta, entre dos fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Primero aparecen las coincidencias exactas y después las menos precisas. La IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas ellas en los canales que hayas indicado. Para buscar en una sola, especifica el ID de la cuenta. Los remitentes de chat se identifican por la cuenta cuando la app proporciona esa información.

La búsqueda indica dónde ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se conoce. No se buscan las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee chats silenciados o archivados si has elegido incluirlos.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su ámbito. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine haya considerado confidenciales (negocios, RR. HH., asuntos legales, salud o dinero); hilos que hayas mantenido privados; y mensajes eliminados. Los documentos eliminados o que ya no estén compartidos contigo también desaparecen.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios que haga en Graph una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no espera: no modifica nada en tu Graph y **Deshacer** lo revierte.

## Eventos

**Eventos** permiten que una IA, como ChatGPT, empiece por su cuenta cuando ocurre algo: una tarea nueva, un resumen para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Después, la IA recibe su título y un breve motivo, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su acceso, ámbito, fecha de caducidad y último uso. Puedes activar o desactivar **Mensajes** desde ahí mismo. Pulsa **Cambiar** para modificar su acceso, su ámbito o durante cuánto tiempo se mantiene. El cambio se aplica en la siguiente solicitud. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando vuelvas a activarlo. Una clave vuelve a funcionar cuando se reactiva.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, las respuestas dejarán de compartir tus datos. Si reduces el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, su resultado y el acceso que tenía. No contiene nada de lo que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con el nuevo acceso, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o permitiera menos acceso. En esos casos, la sesión se cierra. Una IA que uses mantiene la sesión hasta la fecha de caducidad. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Protege tu cuenta

Se registran todas las solicitudes, incluidas las rechazadas. Se rechaza una conexión caducada o desactivada hasta que la cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
