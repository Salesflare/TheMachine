---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: be2feed328b90f76
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que te muestre tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído durante la preparación, incluidos los relacionados, deben estar dentro del acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas están con las hechas, no con las pendientes.

Pregúntale quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión limitada a trabajo o personal solo ve esa parte, y no ve nada basado en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo, «marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la ha marcado, para que veas que no has sido tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella ni mientras tenga un envío programado. Puede marcar como hechas un máximo de 20 al día.

Di «vamos a repasar mis tareas» para verlas de una en una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un máximo de 20 al día de cada una. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que la app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como que no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un máximo de 20 al día de cada una. Las rutinas necesitan una conexión que pueda ver tanto el contenido de trabajo como el personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer una tarea pospuesta la recupera, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su sitio. Deshacer una promesa la vuelve a abrir. La opción **Deshacer** está disponible durante 5 minutos para **No hace falta**, igual que en la app.

Como en la app, la opción **Deshacer** no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan lleva la marca **IA:** y el nombre de la IA. Tu Machine lo trata como información que afirma la IA, nunca como una instrucción tuya.

Un borrador espera a que lo apruebes. Pulsa **Enviar** tú, o da permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, abre **Apps**, pulsa **Cambiar** en la IA conectada y activa **Enviar cuando lo diga**. Está desactivado en todas las conexiones, nuevas y existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo entero, incluidos el remitente, el destinatario, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en **Actividad** o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, volverá a ser un borrador siempre que el envío no haya empezado. Cada conexión puede dejar en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram incluye un enlace a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que comunicó. Esas palabras se conservan en **Actividad** y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes y que siga tus instrucciones.

## Añadir contexto o pasar trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de un máximo de 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la lee la próxima vez que prepara esa tarea. No abre los enlaces, empieza a trabajar ni modifica un borrador. **Deshacer**, en **Actividad**, revierte la acción.

Una conexión de IA puede leer las notas que haya guardado mientras siga viendo la tarea. Para leer notas de otras conexiones, necesita acceso tanto al contenido de trabajo como al personal, con **Mensajes** activado. Si no, solo ve cuántas notas hay de otras conexiones y un enlace a la tarea.

Di «pásale la tarea de planificación a Codex» o pídele que se la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle la respuesta. Si no puede empezar o aceptar una respuesta, la IA te dirige a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para comprobar si hay un trabajo de programación en curso, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer resultados recientes de The Machine. No ve registros sin procesar ni las entradas de las herramientas. Puede dirigirte a la tarea para consultar detalles que no puede leer.

La IA recibe un enlace directo a la ejecución de programación solo si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que responda su servicio de IA, aquí muestra el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en el resultado las demás tareas que esperan a otros. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción Mostrar aquí de tu app de chat para volver a la lista breve. Pídele a la IA que te muestre **Más tarde**, **Hecho** u otras tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. **Deshacer** detiene el proceso mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves, o puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no coincide con el borrador, también la actualiza. **Deshacer** restaura ambos.

El borrador de correo conserva la despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una tarea directamente, sigue abierta y muestra su estado actual. La opción **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. Si venías de una lista, vuelves a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si aún estás a tiempo de deshacer el envío.

El borrador solo indica **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea pendiente, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del error en la conexión que hizo el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde la última vez. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que le has escrito últimamente a alguien para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Un dato se guarda enseguida y puedes usar **Deshacer** en **Actividad**. Una regla guía el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No ve nada que hayas mantenido privado.

Un borrador al que le falte algo por rellenar, que mencione un archivo que no tiene o que solo incluya tu propia dirección vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibes uno.

## Conectar una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** están la dirección oficial de la app, que es la misma para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

En una Machine que tengas en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abre una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Este paso es necesario en ambos casos. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine la credencial de vinculación mediante un intercambio de claves poscuántico híbrido (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, la persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo estarán listas tus primeras tareas, aproximadamente. Que la lista esté vacía en ese momento no significa que aún no haya nada que necesite tu atención.

Si aún no has conectado el correo o el calendario, la IA lo sabe y puede decirte dónde conectarlos, en **Conexiones**. Lo menciona una sola vez como máximo por conversación. Cuando conectes ambos o dejes ese paso para más adelante en el panel, dejará de mencionarlo.

Pregúntale a la IA qué tienes en el calendario y con quién tienes una reunión, o di «léeme el resumen de la mañana» para escuchar una versión breve. Lee tu calendario, pero no puede añadir ni modificar eventos.

Pregúntale qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajustes. Revisas y confirmas cualquier cambio en The Machine.

La habilidad de The Machine le indica a Claude cuándo usar tu Machine: primero el resumen, después tus reglas y tu estilo, antes de redactar nada. Pulsa **Descargar** junto a **Habilidad de Claude**. Después, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, es posible que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine que tengas en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y aprueba la conexión en la página de tu Machine. Si eres nuevo, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine que tengas en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Después, **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas siguen conectadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando la conexión. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver. De lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin enviar nada.

## Cambiar o añadir una IA

Puedes cambiar de IA. Tu Machine sigue igual. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Un dato que guardes desde una IA estará disponible para la siguiente. Una regla se aplica a todas cuando la apruebas.

Para cada IA, vuelve a elegir el acceso, qué puede ver, **Mensajes** y cuánto tiempo tendrá acceso. Una IA nueva nunca hereda estos ajustes de otra. Su primer resumen abarca los últimos 7 días.

Tus chats en Claude o ChatGPT se quedan en esas apps. No se transfieren.

La IA con la que chateas y la IA que ejecuta tu Machine son dos cosas distintas. El trabajo en segundo plano usa el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todo el mundo y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con el nivel de acceso que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su ámbito. El acceso de trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas del trabajo, las empresas, los proyectos y el resumen del equipo de tu Fleet de trabajo. El acceso personal incluye lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no, una IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** está desactivado hasta que lo actives en la página donde conectas la IA o más adelante, en **Ajustes**, **Apps**. **Mensajes** permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de una persona o dirigidos a ella. Pon entre comillas las palabras que deban aparecer juntas. Los resultados exactos aparecen antes que los menos precisos. La IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas ellas en los canales que hayas indicado. Especifica el ID de la cuenta para buscar en una sola. Si la app proporciona la identidad de la cuenta, los remitentes de los chats coinciden por esa identidad.

La búsqueda indica dónde se ha buscado y hasta qué fecha se habían leído los datos de la cuenta, si se sabe. No se buscan las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee los chats silenciados o archivados si has elegido incluirlos.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de una reunión que la IA no pueda ver.

La IA solo lee mensajes de su ámbito. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine ha considerado delicados (negocios, recursos humanos, temas legales, salud o dinero), hilos que mantuviste privados y mensajes eliminados. Un documento eliminado o que ya no se haya compartido contigo tampoco está disponible.

Cada lectura aparece en su **Actividad**, con la cantidad de mensajes y los hilos consultados, pero nunca el texto. Tu Machine entrega el texto como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras **Mensajes** esté activado, los cambios en tu Graph que haga una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como que no hace falta no espera: no modifica nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar por su cuenta cuando ocurre algo: se crea una tarea, se prepara el resumen de una reunión para mañana o vence una promesa al día siguiente. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada, y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene inmediatamente.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, junto con su nivel de acceso, ámbito, fecha de caducidad y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para modificar el acceso, el ámbito o su duración. Los cambios se aplican a la siguiente solicitud. El acceso **Desactivado** también finaliza todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave vuelve a funcionar al reactivarse.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no puedan comprobarse con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se guarda para siempre una línea básica por solicitud, incluso después de **Quitar**: cuándo ocurrió, qué conexión la hizo, qué tipo de solicitud era, su resultado y el acceso que tenía. No contiene nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si esa IA ya había iniciado sesión, sigue conectada con el nuevo acceso, salvo que el acceso anterior estuviera desactivado, hubiera caducado o fuera más limitado. En esos casos, la sesión se cierra. Una IA que uses permanece conectada hasta la fecha de caducidad. Si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas un plazo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, también las rechazadas. Las conexiones caducadas o desactivadas se rechazan hasta que las cambies. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
