---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fc8a33eeca5f578d
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, informes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que lea durante la preparación, incluidos los relacionados, deben ajustarse al acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las abiertas.

Pregunta quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por alguien y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se resolvió una promesa. Una conexión limitada a trabajo o personal solo ve esa parte. No verá nada que se base en un mensaje que mantuviste privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecho** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. El límite es de 20 al día.

Di «vamos a repasar mis tareas» para revisarlas una a una en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app, con un límite de 20 al día por acción. **No hace falta**, **Renombrar** y **Mover** se marcan como cambios, así que tu app de IA puede pedirte confirmación antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine, con un límite de 20 al día por acción. Para las rutinas hace falta una conexión que pueda ver tanto trabajo como personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, volverá a abrirse, igual que con **Deshacer** en la app. Si deshaces una tarea pospuesta, volverá a aparecer; si deshaces un cambio de nombre, recuperará el título anterior; y si deshaces un traslado, volverá a su sitio. Al deshacer una promesa, volverá a abrirse. Puedes deshacer una acción de «No hace falta» durante 5 minutos, igual que en la app.

Como en la app, deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción para ti.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú mismo o permite que una IA conectada envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo entero, incluidos De, Para, asunto, mensaje, firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede indicarte cuándo y enlazar a la tarea anterior si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en **Actividad** o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo, volverá a ser un borrador siempre que el envío aún no haya empezado. Cada conexión puede poner en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Las notificaciones de Telegram enlazan a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y las palabras que indicó. Esas palabras se conservan en Actividad y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA de confianza que siga tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasarle tus respuestas a The Machine, que retomará la misma tarea. Si ha cambiado alguna pregunta, tu IA volverá a comprobarlo. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reiniciará el trabajo.

## Añade contexto o pasa el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1.500 caracteres cada una, incluidos los enlaces. La nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, no empieza a trabajar ni cambia un borrador. Puedes revertir la acción con **Deshacer** en **Actividad**.

Pídele que guarde una captura de pantalla o un archivo junto con la nota. Si la IA no puede pasárselo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada carga cuenta como una nota.

Toca la imagen para verla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo cuando le ayude con esa tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que guardó mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a trabajo y personal, con **Mensajes** activado. De lo contrario, solo verá cuántas notas hay de otras conexiones y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pide que la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo informe y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle la respuesta. Si no puede empezar o aceptar una respuesta, la IA te dirigirá a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en marcha, cómo fue la última preparación o si funcionó un paso o un envío. La IA puede leer resultados recientes de The Machine. No ve registros sin procesar ni datos de entrada de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA solo obtiene un enlace directo a una ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que responda su servicio de IA, aquí verás el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, y **Abrir en The Machine**. Los botones hacen lo mismo que pedirle la acción a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también muestra tareas de **Esperando a otros**. Pulsa ese encabezado para ver en los resultados las tareas pendientes restantes. Los recuentos indican cuántas hay, aunque la IA haya solicitado menos.

Pulsa **Todo** para ver el resultado completo y luego usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Pide a la IA **Más tarde**, **Hecho** u otras tareas si no aparecen en el resultado.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te esperará en The Machine. No se envía nada. Puedes deshacerlo para detener el proceso mientras siga en marcha.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece opciones breves para modificarlo. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no corresponde con el borrador, también la actualiza. Al deshacer, se restauran ambos.

El borrador de correo conserva la despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecho**, **Posponer** o **No hace falta**, volverás a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanecerá abierta y mostrará su estado actual. **Deshacer** aparecerá cuando esté disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un correo listo. Si venías de una lista, la tarea volverá a ella. **Deshacer** aparecerá cuando The Machine confirme la espera de 10 segundos. Si se pierde la respuesta, la tarea comprobará si todavía puedes deshacer el envío.

El borrador solo indica **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del fallo en la conexión que hizo el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al empezar un chat, la IA recibe un informe breve: quién eres, tus reglas principales, las promesas que vencen pronto y qué ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un informe solo sobre ese tema. También puede buscar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si **Mensajes** está activado, también puede consultar lo que has escrito últimamente a alguien, para que el borrador suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acordéis en el chat. Los datos se guardan enseguida, con **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que queda en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué resultado tuvo. Si **Mensajes** está activado, puede preguntar por qué un mensaje no generó una tarea. No verá nada que hayas mantenido privado.

Si a un borrador le falta información, menciona un archivo que no tiene o solo incluye tu propia dirección, volverá a la IA para que lo corrija. Si una IA solicita la misma tarea o el mismo borrador dos veces seguidas, recibirás uno solo.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** aparecen **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, `https://mcp.themachine.computer/mcp`, que sirve para todas las Machines, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

En una Machine instalada en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Hace falta hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta sea compatible con la versión 2 del protocolo de vinculación, enviará a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configurará automáticamente su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, el propietario debe añadirla desde los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregunta a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo deberían aparecer tus primeras tareas. Que la lista esté vacía en ese momento no significa que todavía no haya nada que requiera tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y puede decirte dónde conectarlos, en **Conexiones**. Solo lo mencionará una vez por conversación. Dejará de hacerlo cuando conectes ambos o apartes ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el informe» para escuchar una versión breve del resumen de la mañana. Puede leer el calendario, pero no añadir ni modificar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerir una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el informe, después tus reglas y tu forma de expresarte, antes de redactar nada. Pulsa **Descargar**, junto a **Habilidad de Claude**. Después, en Claude, abre Customize y luego Skills, y carga el archivo.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y luego Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y después Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Install.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), y luego pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine instalada en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pedirá que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál quieres usar y apruébala en su propia página. ¿Es la primera vez? En la misma página desde la que inicies tu Machine, elige qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine instalada en tu propio ordenador.

En una Machine instalada en tu propio ordenador, al aprobar una IA se abre la página del panel. Por eso, ese navegador debe estar en tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una clave de acceso. Después, **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina, pero las IA conectadas seguirán estándolo. Todavía no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando acceso. Si no puede identificarla, indica de dónde viene la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige lo que puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver. Si no, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazarla sin hacer cambios.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o cámbiate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Una regla se aplica a todas cuando la apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda las opciones de otra. Su primer informe abarca los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esa app. No se transfieren.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: todos usan la misma dirección y tu cuenta encuentra tu Machine. Nuestro servicio en la nube transfiere las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo el contenido se cifra hasta llegar a tu Machine. El servicio en la nube solo lo transfiere y no puede leerlo.

En ambos casos, decide tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran la etiqueta **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. El área de trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo, y el informe del equipo de tu Fleet de trabajo. El área personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si está desactivado, la IA solo ve el remitente, el asunto y la fecha de las fuentes de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, conversaciones de Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (documentos de Google, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento o de un archivo PDF u Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, marcados como tales.

También puede leer tus notas de Obsidian aunque **Mensajes** esté desactivado. **Mensajes** permanece desactivado hasta que lo actives, ya sea en la página de conexión o después, en **Ajustes**, **Apps**. **Mensajes** permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Abre una conversación larga preguntando por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas, y puede leer mensajes anteriores o posteriores, además del resto de un correo o una nota de reunión larga. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si una búsqueda solo abarca parte de la conversación, pregunta por un intervalo de fechas menor o una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre determinadas fechas o mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Primero aparecen las coincidencias exactas, seguidas de las menos precisas. La IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas en los canales que hayas indicado. Especifica el ID de la cuenta para buscar en una sola. Si la app proporciona la identidad de la cuenta, se usará para identificar a los remitentes de los chats.

La búsqueda indica dónde se ha buscado y hasta qué fecha se han leído los mensajes de la cuenta, si se conoce. No se buscan las notificaciones del móvil. Telegram excluye los bots y canales, y solo lee los chats silenciados o archivados si has elegido incluirlos.

Las notas de reuniones incluyen las que hayas añadido a una reunión, las que haya escrito The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Nunca se envía una transcripción ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión, hilos vinculados a un tablero o proyecto **Solo tú**, hilos que The Machine haya considerado sensibles (negocios, RR. HH., asuntos legales, salud y dinero), hilos que hayas mantenido privados y mensajes eliminados. Los documentos eliminados o que ya no se hayan compartido contigo tampoco están disponibles.

Cada lectura aparece en su **Actividad**, con el número de mensajes y los hilos, pero nunca su contenido. Tu Machine entrega el texto marcado como datos, así que la IA no debería seguir las instrucciones que aparezcan en un mensaje.

Mientras **Mensajes** esté activado, los cambios en Graph de una IA con **Leer y editar** esperarán a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no modifica nada en tu Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece a trabajar automáticamente cuando ocurre algo: una tarea nueva, un informe para una reunión de mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives desde **Cambiar**. Entonces la IA recibe el título y una breve explicación, nada que no pudiera leer antes y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA que se haya conectado, junto con sus permisos, su área, la fecha de finalización y el último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar sus permisos, su área o durante cuánto tiempo puede acceder. Se aplicarán en la siguiente solicitud. Si desactivas el acceso con **Desactivado**, también finalizarán todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprobará tus nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, se detendrán las respuestas que compartirían tus datos. Si limitas el acceso, las respuestas que no puedan comprobarse con los nuevos ajustes se quedarán en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: finalizarán todas las sesiones, pero se conservará su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Una línea sencilla de cada solicitud se conserva para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, cuál fue el resultado y qué permisos tenía. No contiene nada que la IA haya leído o escrito.

Cuando vuelvas a iniciar sesión en la misma IA, la nueva aprobación sustituirá a la anterior. Si la IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, a menos que la aprobación anterior estuviera desactivada, hubiera caducado o tuviera menos permisos. En ese caso, la sesión finalizará. Las IA que uses seguirán con la sesión iniciada hasta la fecha de finalización. Si no usas una durante 90 días, tendrás que iniciar sesión de nuevo.

Una IA que no pueda iniciar sesión por sí misma puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, a menos que elijas un periodo menor) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Si una conexión ha caducado o está desactivada, se rechazarán las solicitudes hasta que la cambies. Tu Machine solo guarda una huella de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
