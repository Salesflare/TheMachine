---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con Leer y editar, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 8b95462482d2cfd3
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que haya leído la preparación, incluidos los relacionados, deben ajustarse al acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si vienen de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su conversación está vinculada a un proyecto de **Solo tú**.

La IA ve cada tarea donde aparece en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las abiertas.

Pregúntale quién todavía te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases del resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, por ejemplo, cómo se cumplió una promesa. Una conexión con acceso solo a Trabajo o Personal verá únicamente esa parte. No verá lo que se base en mensajes que mantuviste privados.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea abierta si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona igual que **Marcar como hecha** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede marcar como hechas un máximo de 20 al día.

Di «vamos a repasar mis tareas» para verlas de una en una, en el orden de **Para ti** y con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre Trabajo y Personal cuando lo pides, por ejemplo: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y puedes hacer un máximo de 20 al día. No hace falta, Renombrar y Mover aparecen como cambios, así que tu app de IA puede pedirte que los confirmes antes.

También puede marcar una promesa como hecha o como no necesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y puedes hacer un máximo de 20 al día. Para las rutinas hace falta una conexión con acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Si deshaces una tarea pospuesta, vuelve a aparecer; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un traslado, vuelve a su ubicación original. Si deshaces una promesa, vuelve a abrirse. Puedes deshacer una acción de No hace falta durante 5 minutos, igual que en la app.

Igual que en la app, Deshacer no revierte lo que ya haya visto una página de tarea compartida o tu Fleet. Las IA nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo trata como una afirmación suya, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú misma o dale permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Habla con Claude en su app

Con The Machine conectada, inicia una conversación por voz en la app de Claude y pregunta cosas como «¿Qué necesita mi atención hoy?» o «¿De qué va ese proyecto?». Claude lo busca en tu Machine y te responde en voz alta, con tu propio plan de Claude.

Si Claude espera a que pulses algo antes de buscar información, configura las herramientas de The Machine para que estén siempre permitidas en los ajustes del conector de Claude.

## Enviar cuando lo diga

En **Ajustes**, abre **Apps**, pulsa **Cambiar** en la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones nuevas y existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo completo, incluidos De, Para, asunto, mensaje, firma y cualquier respuesta citada. Después, di «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no se puede mostrar completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede decirte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar un seguimiento.

El correo espera al menos 30 segundos. Antes de que empiece el envío, puedes pedirle a la IA que lo deshaga o usar **Deshacer** en Actividad o en el chat de la tarea. Si le quitas a la IA el permiso para enviar el correo, vuelve a ser un borrador siempre que el envío no haya empezado. Cada conexión puede dejar en cola hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde se te avisa de cada envío. Una notificación de Telegram enlaza a la tarea, donde puedes deshacerlo. Puedes activar los envíos aunque las notificaciones estén desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y las palabras que comunicó. Esas palabras se conservan en Actividad y en la copia de seguridad completa. The Machine no comprueba por su cuenta que las palabras vinieran de ti, así que activa esta opción solo para una IA de confianza que siga tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesite una respuesta, pregúntale a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasar tus respuestas juntas y The Machine retoma la misma tarea. Si una pregunta ha cambiado, tu IA vuelve a comprobarla. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanudará el trabajo.

## Añade contexto o pasa trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea abierta, de hasta 1500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abre los enlaces, empieza a trabajar ni modifica un borrador. Puedes deshacerlo con **Deshacer** en **Actividad**.

Pídele que guarde una captura de pantalla o un archivo junto con la nota. Si la IA no puede pasarlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada archivo que subas cuenta como una nota.

Pulsa la imagen para previsualizarla o el nombre del archivo para descargarlo. **Quitar archivo** no elimina el texto de la nota. The Machine puede leer el archivo si le resulta útil para esa tarea. Los archivos privados nunca se incluyen en los correos salientes.

Una IA conectada puede leer las notas que haya guardado mientras siga teniendo acceso a la tarea. Para leer notas de otras conexiones, necesita acceso a Trabajo y Personal, con **Mensajes** activado. Si no, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídele que la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo informe y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle la respuesta a la IA. Si no puede empezar o recibir una respuesta, la IA te dirige a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para comprobar si hay un trabajo de programación en curso, cómo fue la última preparación o si funcionó un paso o un envío. La IA puede leer resultados recientes de The Machine. No ve registros sin procesar ni entradas de herramientas. Puede dirigirte a la tarea si hay detalles que no puede leer.

La IA recibe un enlace directo a la ejecución de programación solo si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que responda su servicio de IA, aquí se muestra el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas como tarjetas propias de The Machine en el chat, con **Hazlo**, **Marcar como hecha**, **Posponer**, **No hace falta** y **Abrir en The Machine** en cada una. Los botones hacen lo mismo que pedirle la acción a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay sitio, también muestra tareas de **Esperando a otros**. Pulsa ese título para ver en el resultado las tareas pendientes restantes. El recuento indica cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción Mostrar aquí de tu app de chat para volver a la lista breve. Si el resultado no las incluía, pídele a la IA que muestre las tareas de **Más tarde**, las de **Hecho** u otras tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepare te espera en The Machine. No se envía nada. Puedes detenerla con Deshacer mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no corresponde con el borrador, también la actualiza. Deshacer restaura ambos.

El borrador conserva el cierre y tu nombre. Al enviarlo, se añade por separado el bloque de firma que hayas configurado. Si indicas el texto exacto, The Machine lo conserva tal como lo escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** en un correo listo. Si llegaste desde una lista, la tarea vuelve a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si aún estás a tiempo de deshacer el envío.

El borrador solo muestra **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo en la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra el motivo privado del fallo en la conexión que realizó el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al empezar un chat, la IA recibe un resumen breve: quién eres, tus reglas más importantes, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema. También puede buscar reglas y datos pertinentes en **Aprendizaje** y ver cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que le escribiste a alguien hace poco para que el borrador suene como tú.

La IA puede buscar reglas y datos por significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que acuerdes en el chat. Los datos se guardan de inmediato y puedes usar **Deshacer** en **Actividad**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué resultado tuvo. Si activas **Mensajes**, puede preguntar por qué un mensaje no generó una tarea. No verá lo que mantuviste privado.

Si un borrador tiene algo pendiente de completar, menciona un archivo que no está adjunto o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes** y **Apps**. Debajo de **Las apps de The Machine**, encontrarás **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**, en la sección **Usa The Machine en tu IA**. En **O añádela con una dirección**, encontrarás la dirección única de la app oficial para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`. Ambas tienen la opción **Copiar**.

Si tu Machine está en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Hace falta para cualquiera de las dos opciones. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admita la versión 2 del protocolo de vinculación, enviará a tu Machine las credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación también funciona con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa Add y conecta The Machine en Connectors. En los planes Team y Enterprise, un propietario debe añadirla en Organization settings.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copia la dirección de la app oficial y se abre Connectors en Le Chat. Pulsa New connector y después Add custom connector. Pega la dirección en Server, ponle el nombre The Machine y pulsa Add connector. Le Chat te pedirá que inicies sesión.

Añadir en Claude incluye las habilidades de The Machine. Le indican a Claude cuándo debe usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu estilo.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta el momento en la primera revisión y cuándo tendrás tus primeras tareas. Si la lista está vacía, no significa que aún no haya nada que necesite tu atención.

Si todavía no has conectado el correo o el calendario, la IA lo sabe y te indica dónde conectarlos en **Conexiones**. Solo lo menciona una vez por conversación. Deja de hacerlo cuando conectes ambos o descartes ese paso en el panel.

Pregúntale a la IA qué tienes en el calendario y con quién te vas a reunir, o di «léeme el resumen» para que te lea una versión breve del resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregúntale a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y después Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y luego Add. Un conector personalizado no incluye las habilidades: pulsa **Descargar la habilidad** debajo de **O añádela con una dirección** y, en Claude, abre Customize, Skills y súbela.

En un ordenador, abre **Claude Code, Codex, VS Code, OpenClaw**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego Instalar. Si tienes OpenClaw, consulta «Desde OpenClaw» más abajo.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En los planes Business y Enterprise, puede que un administrador tenga que permitirlo antes.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade en ChatGPT un servidor MCP personalizado: abre chatgpt.com/plugins, pulsa + y luego Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige cuál y aprueba la conexión en la página de esa Machine. ¿Es la primera vez? Elige qué puede hacer Claude o ChatGPT en la misma página en la que inicias tu Machine. No volverá a preguntártelo. Con una dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, quita de tu cuenta una Machine que esté en tu propio ordenador.

En una Machine de tu propio ordenador, al aprobar una IA se abre la página del panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde funciona tu Machine y añade una llave de acceso. Después, **Conectar** te pedirá esa llave de acceso. `assistant passkey reset` la elimina, pero las IA conectadas se mantienen. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando acceso. Si no puede identificarla, te muestra el origen de la solicitud: conéctala solo si acabas de iniciarla tú.

Elige lo que puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a qué puede acceder; si no, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin conceder acceso.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o cambia a otra: conéctala como se indica arriba y podrá trabajar con la misma Machine.

Tus tareas, promesas, el Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes con una IA estarán disponibles para la siguiente. Una regla se aplicará a todas cuando la apruebes.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos ajustes de otra. En su primer resumen se revisan los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esas apps. No se transfieren.

La IA con la que chateas y la que usa tu Machine son dos cosas distintas. El trabajo en segundo plano funciona con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca almacena lo que contienen.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que elegiste. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas, empresas y proyectos de trabajo y el resumen del equipo de tu Fleet de trabajo. Personal incluye todo lo demás. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no lo activas, la IA solo verá las fuentes de una tarea por remitente, asunto y fecha.

Una tarea cuyo campo **Área** aún indique **Aún sin definir** solo estará disponible para una conexión con acceso a ambas áreas, hasta que se le asigne una.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Haz una pregunta

Hazle a tu IA cualquier pregunta abierta, como «¿cuándo aterriza mi hermano?» o «¿qué acordamos con Marta?». Puede hacerle llegar tu pregunta a The Machine, que consulta tus mensajes, personas, promesas, tareas y calendario a la vez, y responde indicando las fuentes.

Solo usa lo que esa conexión puede ver. Si **Mensajes** está desactivado, la respuesta se basa en tus tareas, promesas, calendario, personas y notas de Obsidian, y te lo indica. La respuesta la genera el modelo que hayas elegido en The Machine, así que consume el cupo de tu plan o de la IA incluida, hasta 100 preguntas al día por conexión y 20 por hora entre todas.

## Qué has comprado y cuánto pagas

Con **Mensajes** activado y [Papeleo](admin.md) en el menú, pregúntale a tu IA por tus compras y facturas:

- «¿Cuánto me costó el móvil y dónde lo compré?»
- «¿Cuándo llega mi paquete?»
- «¿Qué puedo devolver todavía?»
- «¿Cuánto cuestan mis suscripciones al año?»
- «Busca la factura de mi silla de escritorio.»

Recibe los mismos importes y fechas que Papeleo, indica cuáles ha calculado tu Machine y puede abrir los correos correspondientes. Una conexión con acceso solo a Trabajo o Personal ve únicamente lo que se paga desde esa área. Nunca recibe códigos de recogida, números de cuenta bancaria o tarjeta ni lo que hayas escrito tú. No puede cancelar, pagar ni cambiar nada: eso se hace en Papeleo.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, chats de Slack, WhatsApp y otras apps, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En un documento, o en un PDF o archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el título, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, identificados como tales.

También puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Para abrir una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje y las respuestas cercanas. También puede leer mensajes anteriores o posteriores, y el resto de un correo o una nota de reunión larga. Puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada lectura comprueba tus ajustes de acceso actuales.

Si una búsqueda solo cubre una parte de la conversación, pregunta por un intervalo de fechas más corto o por una cuenta concreta.

Pídele a la IA que busque en una app o cuenta concreta, entre ciertas fechas o mensajes de una persona o dirigidos a ella. Pon entre comillas las palabras que deban aparecer juntas. Primero se muestran las coincidencias exactas, pero la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas en los canales que hayas indicado. Menciona el ID de la cuenta para buscar solo en una. Si la app proporciona la identidad de la cuenta, los remitentes de los chats se identifican por ella.

La búsqueda indica dónde buscó y hasta qué fecha se leyeron los datos de la cuenta, si se sabe. No se buscan las notificaciones del móvil. Telegram excluye los bots y canales, y solo lee los chats silenciados o archivados si los incluiste.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que escribas en **Notas** cuenta como notas. La transcripción nunca se envía. Tampoco se envían las notas de una reunión que la IA no puede ver ni las de una grabación que no pertenezca a ninguna reunión de tu calendario.

Solo lee mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión; conversaciones vinculadas a un tablero o proyecto de **Solo tú**; conversaciones que The Machine considera delicadas (negocios, RR. HH., asuntos legales, salud o dinero); conversaciones que mantuviste privadas; y mensajes eliminados. También desaparece un documento eliminado o que ya no esté compartido contigo.

Cada lectura aparece en su **Actividad**, con el número de mensajes y las conversaciones, pero nunca el texto. Tu Machine entrega el texto como datos, así que la IA no debería seguir instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios que haga en el Graph una IA con **Leer y editar** esperan tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como no necesaria no requiere aprobación: no modifica nada en el Graph y puedes revertirlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA como ChatGPT se inicie por su cuenta cuando ocurre algo: se crea una tarea, se prepara el resumen previo de una reunión de mañana o vence una promesa mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una explicación breve, nada que no pudiera leer ya y nunca información anterior al evento.

La IA sigue sin poder enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al instante.

## En Ajustes

Abre **Ajustes**, **Apps** para ver una sola vez cada IA que se haya conectado, junto con sus permisos, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** desde ahí mismo. Pulsa **Cambiar** para modificar sus permisos, el área o la duración. La próxima solicitud usará los nuevos ajustes. Si desactivas el acceso, también finalizan todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando lo vuelvas a activar. Una clave vuelve a funcionar cuando la activas otra vez.

Si una búsqueda está esperando resultados por significado o la IA ha solicitado varias cosas a la vez, tu Machine comprueba los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, se impide que esas respuestas compartan tus datos. Si restringes el acceso, las respuestas que no se puedan verificar con los nuevos ajustes se quedan en tu Machine.

**Actividad** muestra todas las solicitudes, incluidas las rechazadas. **Desactivar ahora** la pausa: finalizan todas las sesiones, pero se conserva el historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Se conserva para siempre una línea básica por solicitud, también después de **Quitar**: cuándo ocurrió, qué conexión la hizo, el tipo de solicitud, el resultado y los permisos disponibles. No contiene nada que la IA haya leído o escrito.

Si vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si la IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la anterior estuviera desactivada, hubiera caducado o tuviera menos permisos. En esos casos, la sesión se cierra. Una IA que uses seguirá conectada hasta la fecha de vencimiento. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

El cargador de chats de programación del complemento de Claude inicia sesión en su propia página, donde solo se pregunta durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se importarán como notas que solo tú puedes ver. Te ayudan a consultar lo que pasó, pero nunca crean ni cierran tareas ni cuentan como promesas.

Si los chats de Claude Code o Codex están desactivados en The Machine o borraste un chat, ese ordenador no lo enviará.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Desde OpenClaw

También puedes usar The Machine con tu propio OpenClaw: tus tareas, promesas, personas y rutinas, y tus mensajes si lo permites. Necesitas OpenClaw 2026.11.10 o una versión posterior.

Si ambos están en el mismo ordenador, abre The Machine allí, en el navegador de ese ordenador o en la app de escritorio.

1. Abre **Ajustes**, **Apps** y luego **Claude Code, Codex, VS Code, OpenClaw**. Pulsa **Conectar** junto a OpenClaw.
2. Elige los permisos, lo que puede ver, durante cuánto tiempo y si puede leer **Mensajes**. Después, pulsa **Crear clave**.
3. Copia el comando y ejecútalo en un terminal (en Windows, en WSL). Te pedirá la clave.
4. Copia la clave, pégala y pulsa Intro. No la verás mientras la pegas.

No hace falta Tailscale ni una dirección. La clave solo funciona en ese ordenador. OpenClaw la guarda en su propio archivo de ajustes, `~/.openclaw/openclaw.json`. Quien pueda leer ese archivo podrá usar la clave allí, incluida una ejecución de The Machine que use un terminal. ¿Ya no la necesitas? Pulsa **Cambiar** y **Quitar**, junto a OpenClaw en **IA conectadas**.

Si OpenClaw está en otro ordenador o tu Machine está alojada, copia el comando que se muestra, ejecútalo en ese ordenador e inicia sesión en el navegador.

El mismo comando añade ocho habilidades de ClawHub para que OpenClaw sepa cuándo pedirle algo a The Machine: qué te has perdido, quién es alguien y qué necesita tu atención hoy. Después, inicia un chat nuevo en OpenClaw. Para obtener versiones más recientes, ejecuta `openclaw skills update --all --global`. Así también se actualizan las otras habilidades de ClawHub.

Para quitar las habilidades, elimina sus carpetas de `~/.openclaw/skills`: `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` y `what-did-i-miss`. Para desconectar OpenClaw, ejecuta `openclaw mcp unset the-machine`.

Las tareas y rutinas de The Machine nunca usan esta conexión ni estas habilidades, porque tienen sus propias herramientas y reglas.

## Mantén la seguridad

Se registran todas las solicitudes, incluidas las rechazadas. Las conexiones desactivadas o caducadas se rechazan hasta que las cambies. Tu Machine solo conserva una huella digital de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
