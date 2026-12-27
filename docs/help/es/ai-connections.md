---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con Leer y editar, también podrán añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 78c43f912b9dd130
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pide a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las instrucciones MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea la preparación, incluidos los mensajes relacionados, deben ajustarse al acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto de **Solo tú**.

La IA ve cada tarea en la lista de **Tareas** donde aparece, con el mismo estado: si parece hecha, está con las tareas hechas, no con las abiertas.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Si preguntas por una persona, la IA verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se resolvió una promesa. Una conexión que solo tenga acceso a trabajo o a personal verá únicamente esa parte. No podrá ver lo que se base en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «Marca como hecha la del contrato». Funciona igual que **Marcar como hecho** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas tú. La tarea indica qué IA la marcó para que sepas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado, y puede hacerlo como máximo 20 veces al día.

Di «vamos a repasar mis tareas» para revisarlas de una en una, en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando lo pidas: «Pospón la factura hasta el lunes». Cada acción funciona como el botón correspondiente de la app y se puede usar como máximo 20 veces al día. No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como que ya no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como el botón correspondiente de The Machine y se puede usar como máximo 20 veces al día. Para las rutinas hace falta una conexión que tenga acceso tanto a trabajo como a personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con **Deshacer**. Si deshaces una tarea marcada como hecha, volverá a abrirse, igual que con **Deshacer** en la app. Si deshaces una acción de posponer, la tarea volverá a aparecer; si deshaces un cambio de nombre, recuperará el título anterior; y si deshaces un traslado, volverá a su sitio. Si deshaces una promesa, volverá a abrirse. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Como en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Las IA nunca combinan, eliminan ni comparten registros. Lo que guardan se marca con **IA:** y su nombre. Tu Machine lo trata como una afirmación de la IA, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú mismo o permite que una IA conectada envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pide a la IA que te muestre o lea el correo completo, incluidos De, Para, asunto, mensaje, firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, revísalo de nuevo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese mismo correo desde la misma cuenta y a los mismos destinatarios, la IA puede indicarte cuándo lo hizo y enlazar la tarea anterior, si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, puedes pedirle a la IA que lo deshaga o usar **Deshacer** en Actividad o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, volverá a ser un borrador siempre que el envío aún no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos sobre cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se ha confirmado la entrega.

**Actividad** muestra la tarea, la IA y las palabras que dijo haber recibido. Esas palabras permanecen en Actividad y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes para que siga tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasarle tus respuestas de una vez y The Machine retomará la misma tarea. Si una pregunta ha cambiado, tu IA lo comprobará. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanudará el trabajo.

## Añade contexto o pasa el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1.500 caracteres cada una, incluidos los enlaces. La nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abrirá los enlaces, empezará a trabajar ni cambiará un borrador. Puedes deshacerlo desde **Actividad** con **Deshacer**.

Pide que guarde una captura de pantalla o un archivo junto con la nota. Si la IA no puede pasarlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un PDF, archivo de texto o archivo de Office de hasta 10 MB. Cada archivo subido cuenta como una nota.

Pulsa la imagen para previsualizarla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo cuando ayude con esa tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso tanto a trabajo como a personal y tener **Mensajes** activado. Si no, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pide Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle tu respuesta a la IA. Si no puede empezar un trabajo o responder a una pregunta, la IA te dirigirá a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si se está ejecutando un trabajo de programación, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No puede ver registros sin procesar ni entradas de herramientas. Puede dirigirte a la tarea si hay detalles que no puede leer.

Una IA recibe un enlace directo a la ejecución de programación solo si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a su servicio de IA, aquí muestra el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, cada una con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta**, además de **Abrir en The Machine**. Los botones hacen lo mismo que si se lo pidieras a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver las demás tareas pendientes en el resultado. El número indica cuántas hay, aunque la IA haya pedido mostrar menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Pide a la IA **Más tarde**, **Hecho** u otras tareas si no aparecían en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te esperará en The Machine; no se enviará nada. Puedes detenerla con Deshacer mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no encaja con el borrador, también la actualiza. Deshacer revierte ambos cambios.

El borrador de correo conserva el cierre y tu nombre. Al enviarlo, se añade por separado el bloque de firma que tengas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el nuevo borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, volverás a la lista si abriste la tarea desde allí. Si abriste una sola tarea, seguirá abierta y mostrará su estado actual. **Deshacer** estará disponible cuando se pueda usar. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un borrador de correo listo. Si venías de una lista, la tarea volverá a ella. **Deshacer** aparecerá cuando The Machine confirme la espera de 10 segundos. Si se pierde la respuesta, la tarea comprobará si aún estás a tiempo de deshacer el envío.

El borrador indica **Enviado** solo cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo en la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra un motivo privado del error en la conexión desde la que se envió.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde su última consulta. Cuando sabe qué le has pedido, puede obtener un resumen centrado en ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y consultar cómo escribes en cada canal. Si activas **Mensajes**, también puede revisar lo que has escrito a alguien últimamente, para que los borradores dirigidos a esa persona suenen como tú.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan al momento y puedes deshacerlo desde **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. Lo que hayas mantenido privado queda fuera.

Un borrador al que le falte algún dato, un archivo que mencione pero no incluya o que solo tenga tu propia dirección volverá a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine**, en **Usa The Machine en tu IA**, encontrarás **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para todas las Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Los dos métodos necesitan este paso. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará a tu Machine las credenciales de vinculación mediante intercambio híbrido de claves poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con las cuentas que usan la versión 1.

Tu Machine configurará su dirección segura automáticamente. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa Add y conecta The Machine en Connectors. En los planes Team y Enterprise, el propietario debe añadirla en la configuración de la organización.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copiará la dirección de la app oficial y se abrirá Connectors en Le Chat. Pulsa New connector y, después, Add custom connector. Pega la dirección en Server, ponle el nombre The Machine y pulsa Add connector. Le Chat te pedirá que inicies sesión.

Añadir en Claude también incluye las habilidades de The Machine. Le indican a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar nada, tus reglas y tu estilo.

¿Acabas de iniciar tu Machine? Pregunta a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo calcula que estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que todavía no haya nada que necesite tu atención.

Si aún no has conectado el correo o el calendario, la IA lo sabrá y te indicará dónde puedes conectarlos en **Conexiones**. Solo lo mencionará una vez por conversación. Dejará de hacerlo cuando hayas conectado ambos o hayas dejado ese paso para más adelante en el panel.

Pregunta a la IA qué tienes en el calendario y con quién te reúnes, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer el calendario, pero no añadir ni cambiar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio en los ajustes. Revisas y confirmas cualquier cambio en The Machine.

Para usar una dirección en Claude, abre Customize y Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, por último, Add. Un conector personalizado no incluye las habilidades: pulsa **Descargar la habilidad** en **O añádela con una dirección**. Después, en Claude, abre Customize y Skills, y súbela.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y, después, pulsa Install plugin. En los planes Business y Enterprise, es posible que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y apruébala desde su propia página. ¿Es la primera vez que la usas? Elige qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de dispositivos de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red Tailscale. Para aprobar desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas siguen vinculadas. Aún no se ha probado en Mac ni en Windows.

Tu Machine muestra qué IA está solicitando acceso. Si no puede identificarla, indica de dónde viene la solicitud: conéctala solo si acabas de iniciar este proceso tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver; de lo contrario, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica más arriba y funcionará con la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplicará a todas cuando la apruebes.

Para cada IA, vuelve a elegir los permisos, lo que puede ver, **Mensajes** y la duración. Una IA nueva nunca hereda estas opciones de otra. Su primer resumen incluye los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que ejecuta tu Machine son dos cosas distintas. El trabajo en segundo plano usa el modelo indicado en **Ajustes**, **Modelo**, así que continúa aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan del modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca guarda su contenido.

Con tu dirección privada, todo se cifra hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página y con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA que accedan desde la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. El área de trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos del trabajo, y el resumen del equipo de tu Fleet de trabajo. El área personal incluye el resto. El texto de los mensajes se queda en tu Machine, a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros de Team Graph de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tu correo, Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, marcados como tales.

También puede leer tus notas de Obsidian aunque Mensajes esté desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar aparte **Enviar cuando lo diga**.

Abre una conversación larga preguntando por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer los mensajes anteriores o posteriores y el resto de un correo o una nota de reunión largos. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si la búsqueda solo cubre una parte de la conversación, prueba con un intervalo de fechas más breve o una cuenta concreta.

Pide a la IA que busque en una app o cuenta concreta, entre ciertas fechas o mensajes de una persona o dirigidos a ella. Pon entre comillas las palabras que deban aparecer juntas. Primero se muestran las coincidencias exactas y luego las menos precisas. La IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas ellas en los canales que hayas indicado. Especifica el ID de la cuenta para buscar en una sola. Cuando la app lo permite, los remitentes de chats se identifican por su cuenta.

La búsqueda indica dónde ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se sabe. No se buscan las notificaciones del móvil. Telegram excluye los bots y los canales, y solo lee los chats silenciados o archivados si los has incluido.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** también cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto de **Solo tú**, hilos que The Machine haya considerado confidenciales (negocios, RR. HH., temas legales, salud o dinero), hilos que hayas mantenido privados y mensajes eliminados. Si eliminas un documento o deja de estar compartido contigo, también desaparece.

Cada lectura aparece en la **Actividad** de la IA, con el número de mensajes y los hilos consultados, pero nunca el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que haga en Graph una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como que ya no hace falta no requiere confirmación: no cambia nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar por su cuenta cuando ocurre algo: se crea una tarea, hay una reunión mañana o vence una promesa al día siguiente. Cada evento está desactivado hasta que lo actives en **Cambiar**. La IA recibe el título y una breve explicación del motivo, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se haya conectado, una sola vez, junto con sus permisos, área, fecha de fin y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, el área a la que accede o la duración. La próxima llamada usará los nuevos ajustes. El acceso **Desactivado** también cierra todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando lo vuelvas a activar. Las claves seguirán funcionando al reactivarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprobará los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, impedirá que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedarán en tu Machine.

**Actividad** muestra todas las llamadas, incluidas las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada llamada durante 90 días. Una línea básica de cada llamada se guarda para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de llamada fue, el resultado y los permisos que tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva aprobación sustituirá a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la anterior estuviera desactivada, hubiera caducado o tuviera menos permisos. En ese caso, la sesión se cerrará. Una IA que uses seguirá conectada hasta la fecha de fin. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

El cargador de chats de programación del plugin de Claude inicia sesión en su propia página, donde solo te pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se importarán como notas que solo tú puedes ver. Te ayudan a consultar conversaciones anteriores, pero nunca crean ni cierran tareas ni cuentan como promesas.

Si los chats de Claude Code o Codex están desactivados en The Machine, o si borraste un chat allí, ese ordenador no los enviará.

Una IA que no pueda iniciar sesión por sí sola puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas un plazo menor) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las llamadas, incluidas las rechazadas. Si una conexión ha caducado o está desactivada, se rechaza hasta que cambies esa opción. Tu Machine solo guarda una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
