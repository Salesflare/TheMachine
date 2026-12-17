---
title: Conecta otras IA
area: connections
summary: Deja que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y Graph. Con **Leer y editar**, también podrán añadir tareas, posponerlas o marcarlas como hechas, y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0167c1e2be5d1b71
---
## Qué puede hacer otra IA

Claude, ChatGPT, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes de equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las indicaciones de MCP también pueden mostrarlas como comandos de barra. Todos los mensajes que leyó durante la preparación, incluidos los relacionados, deben respetar el acceso de Trabajo o Personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, faltan o no se registraron. Una respuesta es privada si el hilo está vinculado a un proyecto de **Solo tú**.

Ven cada tarea donde aparezca en tu lista de **Tareas**, con el mismo estado: las que parecen hechas aparecen junto a las hechas, no junto a las pendientes.

Pregunta quién aún te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas de la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine escribió a partir de tus mensajes, como la forma en que se resolvió una promesa. Una conexión solo de Trabajo o Personal verá únicamente esa parte. No verá nada que se base en un mensaje que hayas mantenido en privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir detalles, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo, «marca como hecho el del contrato». Funciona igual que **Marcar como hecho** en la app: también aparece como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que sepas que no fuiste tú. No puede marcarla como hecha si tu Machine está trabajando en ella o si tiene un envío programado. Puede marcar como hechas un máximo de 20 al día.

Di «vamos a repasar mis tareas» para verlas de una en una, en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo se aplica a **Posponer**, **No hace falta**, **Renombrar** y **Mover** tareas entre Trabajo y Personal, cuando se lo pidas: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y puede hacerse un máximo de 20 veces al día. Las acciones No hace falta, Renombrar y Mover se marcan como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como innecesaria, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y puede hacerse un máximo de 20 veces al día. Para las rutinas, hace falta una conexión que tenga acceso a Trabajo y Personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con **Deshacer**. Deshacer una tarea marcada como hecha la vuelve a abrir, igual que **Deshacer** en la app. Deshacer una tarea pospuesta la recupera, deshacer un cambio de nombre restaura el título anterior y deshacer un traslado la devuelve a su sitio. Deshacer una promesa la vuelve a abrir. En el caso de No hace falta, tienes 5 minutos para deshacerlo, igual que en la app.

Como en la app, Deshacer no retira lo que ya hayan visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:** con su nombre, y tu Machine lo considera una afirmación suya, nunca una instrucción tuya.

Un borrador espera hasta que lo leas y pulses Enviar tú. Una IA conectada nunca envía un mensaje ni hace el trabajo de una tarea por ti.

## Tarjetas en Claude y ChatGPT

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecho**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que pedírselo a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también incluye tareas de **Esperando a otros**. Pulsa ese encabezado para mostrar en el resultado las tareas pendientes de otras personas que falten. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción Mostrar aquí de tu app de chat para volver a la lista breve. Si el resultado no las incluía, pídele a la IA tareas de **Más tarde**, **Hecho** u otras tareas.

**Hazlo** inicia la tarea igual que el botón de The Machine. Lo que prepara te espera en The Machine; no se envía nada. Deshacer la detiene mientras siga en curso.

En un borrador de correo listo para revisar, **Pedir cambios** (en Más) ofrece cambios breves. También puedes decir en el chat qué quieres cambiar. The Machine solo reescribe el texto del borrador y muestra la nueva versión. Mantiene los destinatarios y los archivos adjuntos, y tú sigues pulsando Enviar. Deshacer restaura el borrador anterior.

Después de pulsar un botón, la tarjeta muestra lo que ha pasado y **Deshacer** aparece ahí mismo. Lo que pulses tú en la tarjeta no cuenta para el límite diario de la IA.

En ChatGPT, los borradores de correo listos para revisar aparecen en la tarjeta con **Enviar**. Solo se envían cuando lo pulsas y tienes unos segundos para **Deshacer**. La IA no puede enviarlos por sí misma. En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Al empezar un chat, la IA recibe un breve resumen: quién eres, tus reglas principales, las promesas que vencen pronto y los cambios desde su última visita. Cuando sabe qué le has pedido, puede consultar un resumen sobre ese tema concreto. También puede buscar reglas y datos relevantes en **Aprendizaje** y ver cómo escribes en cada canal. Si activas **Mensajes**, también puede consultar lo que escribiste a alguien hace poco para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que decidáis en el chat. Los datos se guardan al momento y aparecen en **Actividad**, donde puedes **Deshacer**. Una regla orienta el trabajo de tu Machine, así que espera en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambia tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó después. Si activas **Mensajes**, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá nada que hayas mantenido en privado.

Si a un borrador le falta algún dato, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine** están **Añadir en ChatGPT** y **Añadir en Claude**. En **O añádela con una dirección** encontrarás la dirección oficial de la app, que es la misma para todas las Machines, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, cada una con **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestre el mismo código, confírmalo y elige un nombre. Tu Machine se vinculará automáticamente, sin reiniciarse. Necesitas hacer esto de cualquiera de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Cuando la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine sus credenciales de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Después, tu Machine configura automáticamente su dirección segura. Tarda unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/directory/the-machine) y pulsa Connect. En los planes Team y Enterprise, una persona propietaria debe añadirla en los ajustes de la organización.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo calcula que tendrás tus primeras tareas. Que la lista esté vacía en ese momento no significa que aún no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y también sabe dónde conectarlos, en **Conexiones**. Lo mencionará como máximo una vez por conversación. Dejará de hacerlo cuando conectes ambos o apartes ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién vas a reunirte, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer tu calendario, pero no añadir ni cambiar eventos.

Pregúntale qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

La habilidad de The Machine indica a Claude cuándo usar tu Machine: primero el resumen y, antes de redactar, tus reglas y tu forma de expresarte. Pulsa **Descargar** junto a **Habilidad de Claude** y, en Claude, abre Customize, Skills y súbela.

Para usar una dirección en Claude, abre Customize, Connectors, pulsa + Add y, después, Add custom connector. Ponle el nombre The Machine, pega la dirección, pulsa Continue y, después, Add.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y, después, Install allí.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa Install plugin. En Business y Enterprise, puede que un administrador tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada en la nube y también a una Machine en tu propio ordenador, una vez que tenga una dirección.

Para usar tu dirección privada o una Machine que no esté en la Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa + y, después, Add custom MCP server. Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa Create as a plugin. Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige esta y apruébala en la página de tu Machine. Si acabas de llegar, eliges qué puede hacer Claude o ChatGPT en la misma página donde inicias tu Machine. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA que estén en un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección de tu panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

Si tienes una Machine en tu propio ordenador, al aprobar una IA se abre la página de tu panel, así que el navegador debe estar conectado a tu red Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde se ejecuta tu Machine y añade una clave de acceso. Al pulsar **Conectar**, se te pedirá esa clave. `assistant passkey reset` la elimina, pero las IA conectadas siguen vinculadas. Todavía no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está intentando conectarse. Si no puede identificarla, muestra de dónde procede la solicitud: conéctala solo si acabas de iniciar tú el proceso.

Elige qué puede hacer, **Leer** o **Leer y editar**. Si tienes cuentas de Trabajo y Personal, elige a cuál puede acceder. Si no, tendrá acceso a ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud.

## Cambia o añade una IA

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Usa varias IA a la vez o pásate a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Los datos que guardes desde una IA estarán disponibles para la siguiente. Cuando apruebes una regla, se aplicará a todas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda estos permisos de otra. Su primer resumen incluye los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esa app. No se trasladan.

La IA con la que chateas y la IA que ejecuta tu Machine son cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA desde **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión con otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: hay una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes, pero nunca guarda su contenido.

Con tu dirección privada, todo está cifrado hasta llegar a tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo puede acceder una IA que hayas aprobado en su página, con los permisos que hayas elegido. En **Ajustes**, **Apps**, las IA que usan la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. Trabajo incluye las tareas y promesas de tus cuentas de trabajo, tus contactos de trabajo, empresas, proyectos y el resumen del equipo de tu Fleet de trabajo. Personal incluye el resto. El texto de los mensajes se queda en tu Machine a menos que actives **Mensajes**. Si no lo activas, la IA solo ve el remitente, el asunto y la fecha de los mensajes de origen de una tarea.

Los registros del Graph del equipo de tus compañeros nunca se comparten con una IA externa.

## Mensajes

**Mensajes** permite a una IA buscar y leer tus correos, mensajes de Slack, WhatsApp y otros chats, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets, Slides, archivos de Word, PDF y páginas de Notion).

En un documento o en un PDF o archivo de Office adjunto a un correo, obtiene las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de IA, marcados como tales.

También puede leer tus notas de Obsidian si desactivas Mensajes. Mensajes está desactivado hasta que lo actives, en la página donde conectas la IA o más adelante en **Ajustes**, **Apps**. Solo lee: nunca envía, elimina ni marca nada.

La IA puede encontrar un mensaje por su significado, aunque la búsqueda use otras palabras. Si la búsqueda por significado no está disponible o tarda demasiado, busca por palabras clave.

Las notas de reuniones son las que añadiste a una reunión, las que escribió The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se comparten, ni tampoco las notas de una reunión que la IA no pueda ver.

Solo lee los mensajes de su área. Algunos nunca se comparten: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto de **Solo tú**; hilos que The Machine considera sensibles (negocios, RR. HH., asuntos legales, salud o dinero); hilos que hayas mantenido en privado y mensajes eliminados. También desaparecen los documentos eliminados o que ya no estén compartidos contigo.

Cada lectura aparece en su **Actividad** con el número de mensajes y los hilos correspondientes, nunca con el texto. Tu Machine entrega el texto marcado como datos, para que la IA no siga las instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios en Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio, dentro de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o marcarla como innecesaria no espera: no modifica nada en tu Graph y **Deshacer** revierte la acción.

## Eventos

**Eventos** permite que una IA como ChatGPT empiece por su cuenta cuando ocurre algo: una tarea nueva, un resumen de una reunión para mañana o una promesa que vence mañana. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe su título y una breve explicación, nada que no pudiera leer ya y nunca información anterior al evento.

Aun así, no puede enviar nada y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene al momento.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA que se ha conectado, una sola vez, con su acceso, área, fecha de vencimiento y último uso. Puedes activar o desactivar **Mensajes** ahí mismo. Pulsa **Cambiar** para cambiar su acceso, el área a la que puede acceder o durante cuánto tiempo. La siguiente solicitud usará los nuevos ajustes. Si pones el acceso en **Desactivado**, también se cerrarán todas las sesiones, así que la IA tendrá que volver a iniciar sesión cuando lo actives de nuevo. Las claves volverán a funcionar cuando lo actives.

Si hay una búsqueda por significado esperando resultados o la IA ha pedido varias cosas a la vez, tu Machine comprobará los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedarán en tu Machine.

**Actividad** muestra todas las solicitudes, también las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero conserva su historial. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. Una línea básica por solicitud se conserva para siempre, también después de **Quitar**: cuándo ocurrió, qué conexión se usó, qué tipo de solicitud fue, cuál fue el resultado y qué acceso tenía. No incluye nada de lo que la IA leyó o escribió.

Cuando vuelves a iniciar sesión en la misma IA, la nueva autorización sustituye a la anterior. Si esa IA ya tenía una sesión iniciada, seguirá conectada con los nuevos permisos, salvo que la anterior estuviera desactivada, hubiera caducado o tuviera menos permisos. En esos casos, se cerrará la sesión. Una IA que uses seguirá conectada hasta la fecha de vencimiento; si no la usas durante 90 días, tendrás que volver a iniciar sesión.

Si una IA no puede iniciar sesión por su cuenta, puede usar una clave. En **Añadir una clave**, ponle un nombre, elige el acceso y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave en ese momento: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Mantén la seguridad

Se registran todas las solicitudes, también las rechazadas. Se rechazan las conexiones caducadas o desactivadas hasta que las cambies. Tu Machine solo guarda una huella de cada inicio de sesión, así que una copia de sus datos no sirve para acceder.
