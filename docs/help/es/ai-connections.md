---
title: Conecta otras IA
area: connections
summary: Permite que Claude, ChatGPT, Cursor, Codex o GBrain lean tus tareas y tu Graph. Con **Leer y editar**, también pueden añadir tareas, posponerlas, marcarlas como hechas y hacer cambios que puedes deshacer.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: df1707766022fd68
---
## Qué puede hacer otra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain y otras IA pueden conectarse a tu Machine. Pueden leer tus tareas, promesas, resúmenes del equipo, habilidades activas y las personas y empresas de tu Graph.

Pídele a la IA que enumere tus [habilidades](skills.md) o que use una por su nombre. Las apps compatibles con las solicitudes de MCP también pueden mostrarlas como comandos con barra. Todos los mensajes que lea durante la preparación, incluidos los relacionados, deben respetar el acceso de trabajo o personal de la conexión.

Las habilidades se quedan en tu Machine si proceden de notas o si sus fuentes son privadas, no están disponibles o no se registraron. Una respuesta es privada si su hilo está vinculado a un proyecto **Solo tú**.

Ven cada tarea en la lista **Tareas** de tu Machine, con el mismo estado: las que parecen hechas aparecen con las tareas hechas, no con las pendientes.

Pregunta quién te debe algo, qué prometiste o qué se ha resuelto últimamente. Pregunta por una persona y verá los datos y las frases de resumen que escribiste, además de las promesas que aparecen en la página de esa persona.

Si activas **Mensajes**, también verá lo que tu Machine haya escrito a partir de tus mensajes, por ejemplo, cómo se resolvió una promesa. Una conexión limitada al trabajo o a lo personal solo ve esa parte. No verá lo que se base en un mensaje que hayas mantenido privado.

Con **Leer y editar**, también puede añadir una tarea o un borrador de correo, y actualizar tu Graph: guardar un dato, añadir una persona o empresa, corregir datos, campos y etiquetas, o añadir una frase al resumen de una persona.

También puede marcar como hecha una tarea pendiente si se lo pides, por ejemplo: «marca como hecha la del contrato». Funciona como **Marcar como hecha** en la app: también aparecerá como hecha en una página de tarea compartida y en tu Fleet, igual que cuando la marcas como hecha tú. La tarea indica qué IA la marcó, para que veas que no fuiste tú. No puede marcarla como hecha mientras tu Machine esté trabajando en ella o tenga un envío programado. Puede marcar como hechas un máximo de 20 tareas al día.

Di «vamos a repasar mis tareas» para revisarlas de una en una, en el orden de **Para ti**, con cada borrador completo. Tú decides qué hacer con cada una.

Lo mismo ocurre con **Posponer**, **No hace falta**, **Renombrar** y **Mover** entre trabajo y personal, cuando se lo pides: «pospón la de la factura hasta el lunes». Cada acción funciona como su botón en la app y se puede usar un máximo de 20 veces al día. **No hace falta**, **Renombrar** y **Mover** se registran como cambios, así que tu app de IA puede pedirte que los confirmes primero.

También puede marcar una promesa como hecha o como algo que ya no hace falta, cambiar su fecha, pausar o reanudar una rutina y corregir la descripción de un proyecto. Cada acción funciona como su botón en The Machine y se puede usar un máximo de 20 veces al día. Para las rutinas hace falta una conexión que pueda ver tanto el trabajo como lo personal. Las rutinas nuevas o modificadas se quedan en The Machine.

Cada cambio aparece en **Actividad**, con la opción **Deshacer**. Si deshaces una tarea marcada como hecha, vuelve a abrirse, igual que con **Deshacer** en la app. Si deshaces un aplazamiento, la tarea vuelve a aparecer; si deshaces un cambio de nombre, recupera el título anterior; y si deshaces un traslado, vuelve a su ubicación anterior. Si deshaces una promesa, vuelve a abrirse. Puedes deshacer una tarea marcada como **No hace falta** durante 5 minutos, igual que en la app.

Como en la app, deshacer una acción no cambia lo que ya hayan visto una página de tarea compartida o tu Fleet. Nunca combinan, eliminan ni comparten registros. Lo que guardan aparece marcado como **IA:**, con el nombre de la IA, y tu Machine lo trata como algo que afirma la IA, nunca como una instrucción tuya.

Los borradores esperan a que los apruebes. Pulsa **Enviar** tú misma o dale permiso a una IA conectada para que envíe un correo listo cuando se lo pidas.

## Enviar cuando lo diga

En **Ajustes**, **Apps**, abre **Cambiar** para la IA conectada y activa **Enviar cuando lo diga**. Esta opción está desactivada en todas las conexiones, tanto nuevas como existentes. Para enviar desde el chat también hacen falta **Leer y editar** y **Mensajes**.

Pídele a la IA que te muestre o lea el correo completo, incluidos el remitente, el destinatario, el asunto, el mensaje, la firma y cualquier respuesta citada. Después, dile «envíalo» en el mismo chat. La IA debe haber leído esa versión exacta en los últimos 30 minutos. Si algo cambia o no puede mostrarte el correo completo, vuelve a revisarlo o usa **Enviar** en The Machine.

Si tu Machine ya respondió a ese correo exacto desde la misma cuenta y a los mismos destinatarios, la IA puede indicarte cuándo lo hizo y enlazar a la tarea anterior, si puede leerla. Aun así, puedes enviar otro mensaje.

El correo espera al menos 30 segundos antes de enviarse. Antes de que empiece el envío, pídele a la IA que lo deshaga o usa **Deshacer** en **Actividad** o en el chat de la tarea. Si retiras el permiso de la IA para enviar el correo antes de que empiece el envío, este vuelve a ser un borrador. Cada conexión puede dejar programados hasta cinco envíos por hora.

**Resultados y preguntas**, en Notificaciones, controla dónde recibes avisos de cada envío. Una notificación de Telegram incluye un enlace a la tarea, donde puedes deshacer el envío. Puedes activar los envíos aunque tengas las notificaciones desactivadas. La IA puede comprobar si se confirmó la entrega.

**Actividad** muestra la tarea, la IA y las palabras que comunicó. Ese texto se conserva en Actividad y en la copia de seguridad completa. The Machine no verifica por su cuenta que las palabras procedan de ti, así que activa esta opción solo para una IA en la que confíes y que siga tus instrucciones.

## Responde a sus preguntas

Cuando una tarea necesita una respuesta, pregunta a tu IA qué falta y contéstale en el mismo chat. Con **Leer y editar**, puede pasar tus respuestas juntas y The Machine retomará la misma tarea. Si alguna pregunta ha cambiado, tu IA lo comprobará. Las respuestas nunca aprueban nada que vaya a enviarse. Una nota privada no reanudará el trabajo.

## Añade contexto o pasa el trabajo

Di «añade este enlace y mis notas a la tarea de planificación». Con **Leer y editar**, la IA puede guardar hasta cinco notas privadas por tarea pendiente, de hasta 1.500 caracteres cada una, incluidos los enlaces. Tu nota aparece en el chat de la tarea con el nombre de la IA. The Machine la leerá la próxima vez que prepare esa tarea. No abrirá los enlaces, empezará el trabajo ni cambiará un borrador. Puedes deshacerlo desde **Actividad** con **Deshacer**.

Pídele que guarde una captura de pantalla o un archivo junto con la nota. Si la IA no puede pasarlo, sigue su enlace y elige **Más acciones** → **Añadir archivo privado** en el chat de la tarea. Elige una imagen de hasta 5 MB o un archivo PDF, de texto o de Office de hasta 10 MB. Cada archivo que subas usa una nota.

Toca la imagen para verla o el nombre del archivo para descargarlo. **Quitar archivo** conserva el texto de la nota. The Machine puede leer el archivo cuando resulte útil para esta tarea. Los archivos privados no se incluyen en los correos salientes.

Una conexión de IA puede leer las notas que haya guardado mientras pueda seguir viendo la tarea. Para leer las notas de otras conexiones, necesita acceso tanto al trabajo como a lo personal, y tener **Mensajes** activado. Si no, solo verá cuántas notas más hay y un enlace a la tarea.

Di «pasa la tarea de planificación a Codex» o pídele que la pase a Claude Code. Con **Leer y editar**, la IA usa el mismo resumen y el mismo ejecutor que **Pasar** en la tarea. Puedes añadir instrucciones. Si un trabajo hace una pregunta y puede continuar, puedes darle tu respuesta a la IA. Si no puede empezar o recibir una respuesta, la IA te dirigirá a la tarea o a Ajustes.

Pregunta «¿qué ha pasado con esta tarea?» para saber si hay un trabajo de programación en marcha, cómo fue la última preparación o si se completó un paso o un envío. La IA puede leer los resultados recientes de The Machine. No ve los registros sin procesar ni las entradas de las herramientas. Puede dirigirte a la tarea para consultar detalles que no pueda leer.

La IA solo recibe un enlace directo a una ejecución de programación si puede leer todo el material de origen de la tarea. Aun así, puede enlazar a la propia tarea.

## Tarjetas en Claude y ChatGPT

Si una tarea está esperando a que responda su servicio de IA, aquí aparece el mismo mensaje de espera que en The Machine.

Claude y ChatGPT pueden mostrar tus tareas en el chat como tarjetas propias de The Machine, con **Hazlo**, **Marcar como hecha**, **Posponer** y **No hace falta** en cada una, además de **Abrir en The Machine**. Los botones hacen lo mismo que pedirle la acción a la IA: se aplican los mismos límites y cada cambio aparece en **Actividad**, con **Deshacer**.

La lista breve muestra primero **Para ti**. Si hay espacio, también incluye tareas de **Esperando a otros**. Pulsa ese encabezado para mostrar en el resultado las demás tareas que están esperando. Los recuentos indican cuántas hay, aunque la IA haya pedido menos.

Pulsa **Todo** para ver el resultado completo y, después, usa la opción «Mostrar aquí» de tu app de chat para volver a la lista breve. Si el resultado no las incluye, pídele a la IA las tareas de **Más tarde**, **Hecho** o más tareas.

**Hazlo** inicia la tarea, igual que el botón de The Machine. Lo que prepare te espera en The Machine; no se envía nada. Puedes detenerla con **Deshacer** mientras siga en curso.

En un borrador de correo listo, **Pedir cambios** (en Más) ofrece cambios breves. También puedes indicar en el chat qué quieres cambiar. The Machine conserva los destinatarios y los archivos adjuntos. Si la descripción de la tarea ya no coincide con el borrador, también la actualiza. **Deshacer** restaura ambos.

El borrador de correo conserva el saludo de despedida y tu nombre. Al enviarlo, se añade por separado el bloque de firma que tengas configurado. Si das una redacción exacta, The Machine la conserva tal como la escribiste. Vuelve a leer el borrador antes de aprobarlo.

Después de **Hazlo**, **Marcar como hecha**, **Posponer** o **No hace falta**, vuelves a la lista si abriste la tarea desde allí. Si abriste una sola tarea, permanece abierta y muestra su estado actual. **Deshacer** aparece cuando está disponible. La tarjeta comprueba si hay cambios cuando abres una tarea o vuelves al chat.

En ChatGPT, pulsa **Enviar** cuando haya un borrador de correo listo. Si venías de una lista, la tarea vuelve a ella. **Deshacer** aparece cuando The Machine confirma la espera de 10 segundos. Si se pierde la respuesta, la tarea comprueba si todavía puedes deshacer el envío.

El borrador solo indica **Enviado** cuando se confirma el envío. Un envío puede dejar una tarea abierta, y marcar una tarea como hecha no envía su borrador. Un borrador nuevo de la misma tarea tiene su propio estado. Si la confirmación tarda más, usa **Volver a comprobar**. La tarjeta solo muestra un motivo privado del fallo en la conexión que hizo el envío.

En Claude, **Revisar y enviar** abre el borrador en The Machine.

## Qué aprende de ti

Cuando empieza un chat, la IA recibe un resumen breve: quién eres, tus reglas principales, las promesas que vencen pronto y lo que ha cambiado desde su última visita. Cuando sabe qué le has pedido, puede obtener un resumen sobre ese tema concreto. También puede consultar reglas y datos relevantes en **Aprendizaje** y leer cómo escribes en cada canal. Si **Mensajes** está activado, también puede consultar lo que has escrito a alguien últimamente para que un borrador dirigido a esa persona suene como tú.

La IA puede buscar reglas y datos por su significado o por palabras exactas, incluidos términos breves y años.

Con **Leer y editar**, puede guardar lo que decidas en el chat. Los datos se guardan al momento y puedes deshacerlo desde **Actividad** con **Deshacer**. Las reglas dirigen el trabajo de tu Machine, así que esperan en **Aprendizaje** hasta que pulses **Aprobar** o **Descartar**. Nunca cambian tu forma de escribir.

También puede preguntar cómo surgió una tarea: por qué se creó, cómo cambió y qué pasó con ella. Si **Mensajes** está activado, puede preguntar por qué un mensaje no dio lugar a una tarea. No verá lo que hayas mantenido privado.

Si a un borrador le falta algo, menciona un archivo que no tiene o solo incluye tu propia dirección, vuelve a la IA para que lo corrija primero. Si una IA pide la misma tarea o el mismo borrador dos veces seguidas, solo recibirás uno.

## Conecta una IA

Abre **Ajustes**, **Apps**. Debajo de **Las apps de The Machine**, en **Usa The Machine en tu IA**, encontrarás **Añadir en ChatGPT**, **Añadir en Claude** y **Añadir en Le Chat**. En **O añádela con una dirección** encontrarás la dirección única de la app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, y **Tu dirección**, `https://<your name>.mcp.themachine.computer/mcp`, ambas con la opción **Copiar**.

Si tienes una Machine en tu propio ordenador, pulsa primero **Configurar**, debajo de **Consigue tu dirección**. Se abrirá una página de tu cuenta: comprueba que muestra el mismo código, confírmalo y elige un nombre. Tu Machine se vincula automáticamente, sin reiniciarse. Necesitas hacerlo de las dos formas. En un terminal, `assistant pair` hace lo mismo.

Si la cuenta admite la versión 2 del protocolo de vinculación, envía a tu Machine la credencial de vinculación mediante un intercambio de claves híbrido poscuántico (X25519 + ML-KEM-768). La vinculación sigue funcionando con cuentas que usan la versión 1.

Tu Machine configurará automáticamente su dirección segura. Tardará unos minutos.

Para Claude, pulsa **Añadir en Claude** o abre [The Machine en el directorio de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pulsa «Añadir» y conecta The Machine en Conectores. En los planes Team y Enterprise, una persona propietaria debe añadirla en los ajustes de la organización.

Para Le Chat, pulsa **Añadir en Le Chat**. Se copiará la dirección de la app oficial y se abrirá la sección Conectores de Le Chat. Pulsa «Nuevo conector» y luego «Añadir conector personalizado». Pega la dirección en «Servidor», ponle el nombre The Machine y pulsa «Añadir conector». Le Chat te pedirá que inicies sesión.

**Añadir en Claude** también añade las habilidades de The Machine. Le indican a Claude cuándo usar tu Machine: primero, el resumen; después, tus reglas y tu estilo, antes de redactar nada.

¿Acabas de iniciar tu Machine? Pregúntale a la IA cómo va. Te dirá qué está conectado, cuántos mensajes ha leído hasta ahora en la primera revisión y cuándo calcula que estarán listas tus primeras tareas. Que la lista esté vacía en ese momento no significa que todavía no haya nada que necesite tu atención.

Si aún no has conectado tu correo o calendario, la IA lo sabe y puede indicarte dónde hacerlo en **Conexiones**. Lo menciona como máximo una vez por conversación. Dejará de hacerlo cuando hayas conectado ambos o hayas pospuesto ese paso en el panel.

Pregunta a la IA qué tienes en el calendario y con quién tienes reuniones, o di «léeme el resumen» para escuchar una versión breve de tu resumen de la mañana. Puede leer el calendario, pero no añadir ni cambiar eventos.

Pregunta a la IA qué fuentes están conectadas o pídele un enlace para añadir una. También puede sugerirte una rutina o un cambio de ajustes. Revisa y confirma cualquier cambio en The Machine.

Para usar una dirección en Claude en su lugar, abre «Personalizar» y «Conectores», pulsa «+ Añadir» y luego «Añadir conector personalizado». Ponle el nombre The Machine, pega la dirección, pulsa «Continuar» y luego «Añadir». Los conectores personalizados no incluyen las habilidades: pulsa **Descargar la habilidad** en **O añádela con una dirección** y, en Claude, abre «Personalizar» y «Habilidades» para subirla.

En un ordenador, abre **Claude Code, Codex, VS Code**. Para Claude Code o Codex, copia el comando, ejecútalo en un terminal e inicia sesión en el navegador. Para VS Code, pulsa **Añadir en VS Code** y luego instálalo allí.

Para ChatGPT, pulsa **Añadir en ChatGPT** o abre [The Machine en ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) y pulsa «Instalar plugin». En los planes Business y Enterprise, puede que una persona administradora tenga que permitirlo primero.

La app oficial se conecta a una Machine alojada y también a una Machine en tu propio ordenador, una vez que tenga su dirección.

Para usar tu dirección privada o una Machine que no esté en Network, añade un servidor MCP personalizado en ChatGPT: abre chatgpt.com/plugins, pulsa «+» y luego «Añadir servidor MCP personalizado». Ponle el nombre The Machine, pega la dirección y elige OAuth. Confirma el aviso y pulsa «Crear como plugin». Tu plan o espacio de trabajo debe permitir servidores MCP personalizados.

Con la app oficial, la IA te pide que inicies sesión con tu cuenta de The Machine. Si tienes más de una Machine, elige una y apruébala en su propia página. ¿Es tu primera vez? En esa misma página, donde inicias tu Machine, eliges qué puede hacer Claude o ChatGPT. No volverá a preguntártelo. Con la dirección privada, la IA se conecta directamente a tu Machine.

Las IA de un dispositivo de tu red privada (Tailscale), como Claude Code o Cursor, también pueden usar la dirección del panel seguida de `/mcp`. **Desvincular esta Machine**, al final de **Ajustes**, **Cuenta**, vuelve a quitar de tu cuenta una Machine que tengas en tu propio ordenador.

En una Machine de tu propio ordenador, al aprobar una IA se abre la página del panel, así que el navegador debe estar conectado a tu red de Tailscale. Para aprobarla desde cualquier navegador, ejecuta `assistant passkey` en el ordenador donde tengas Machine y añade una clave de acceso. **Conectar** te pedirá esa clave. `assistant passkey reset` la elimina; las IA conectadas permanecen. Aún no se ha probado en Mac ni en Windows.

Tu Machine te muestra qué IA está solicitando acceso. Si no puede identificarla, te indica de dónde procede la solicitud: conéctala solo si acabas de iniciar el proceso tú.

Elige qué puede hacer: **Leer** o **Leer y editar**. Si tienes cuentas de trabajo y personales, elige qué puede ver. Si no, verá ambas. Después, elige durante cuánto tiempo: **1 día**, **7 días**, **30 días** o **1 año** (la opción predeterminada). Pulsa **Conectar** o **Cancelar** para rechazar la solicitud sin concederle acceso.

## Cambia de IA o añade otra

Puedes cambiar de IA. Tu Machine sigue siendo la misma. Puedes usar varias IA a la vez o cambiar a otra: conéctala como se indica arriba y podrá usar la misma Machine.

Tus tareas, promesas, Graph, rutinas, fuentes y todo lo que hay en **Aprendizaje** se quedan en tu Machine. Un dato que guardes desde una IA estará disponible para la siguiente. Cuando apruebes una regla, se aplicará a todas.

Para cada IA, vuelve a elegir el acceso, lo que puede ver, **Mensajes** y durante cuánto tiempo. Una IA nueva nunca hereda esos permisos de otra. Su primer resumen abarca los últimos 7 días.

Tus chats de Claude o ChatGPT se quedan en esa app. No se trasladan.

La IA con la que chateas y la IA que usa tu Machine son dos cosas distintas. El trabajo en segundo plano se ejecuta con el modelo de **Ajustes**, **Modelo**, así que continúa aunque quites una IA en **Ajustes**, **Apps**. Si cancelas el plan que usa ese modelo, el trabajo en segundo plano se pausa hasta que inicies sesión en otro. Consulta [Modelo](model.md).

## App oficial o dirección privada

La app oficial es la opción más sencilla: una dirección para todos y tu cuenta encuentra tu Machine. Nuestra nube transmite las solicitudes y nunca almacena su contenido.

Con tu dirección privada, todo está cifrado de extremo a extremo hasta tu Machine. La nube solo lo transmite y no puede leerlo.

En ambos casos, quien decide es tu Machine. Solo pueden acceder las IA que hayas aprobado en su página, con el nivel de acceso que elijas. En **Ajustes**, **Apps**, las IA conectadas mediante la app oficial muestran **App oficial**.

## Qué puede ver

Cada conexión solo ve su área. El área de trabajo incluye las tareas y promesas de tus cuentas de trabajo, las personas del trabajo, las empresas, los proyectos y el resumen de equipo de tu Fleet de trabajo. El área personal incluye lo demás. El texto de los mensajes permanece en tu Machine, salvo que actives **Mensajes**. Si no lo activas, la IA solo ve las fuentes de una tarea por remitente, asunto y fecha.

Los registros del Graph del equipo de tus compañeros nunca se envían a una IA externa.

## Mensajes

**Mensajes** permite que una IA busque y lea tus correos, chats de Slack, WhatsApp y otras apps de chat, tus notas de reuniones y los documentos que guarda tu Machine (Google Docs, Sheets y Slides, archivos de Word, PDF y páginas de Notion).

En el caso de un documento, o de un PDF o archivo de Office adjunto a un correo, recibe las partes que responden a su pregunta, junto con la página, el encabezado, las celdas o la diapositiva de donde proceden. También encuentra resultados anteriores de la IA, identificados como tales.

La IA también puede leer tus notas de Obsidian con Mensajes desactivado. Mensajes está desactivado hasta que lo actives, ya sea en la página donde conectas la IA o más tarde en **Ajustes**, **Apps**. Mensajes permite que la IA lea. Para enviar un borrador aprobado hace falta activar por separado **Enviar cuando lo diga**.

Para consultar una conversación larga, pregunta por un mensaje concreto. La IA recibe ese mensaje junto con las respuestas cercanas y puede leer mensajes anteriores o posteriores, así como el resto de un correo o una nota de reunión largos. También puede seguir una fuente desde una tarea o desde la página de una persona o empresa. Cada consulta comprueba tus ajustes de acceso actuales.

Si la búsqueda solo abarca una parte de la conversación, pregunta por un intervalo de fechas más corto o una cuenta concreta.

Pídele a la IA que busque en una app o cuenta determinada, entre ciertas fechas o los mensajes de alguien o dirigidos a alguien. Pon entre comillas las palabras que deban aparecer juntas. Los resultados exactos aparecen antes que los menos precisos, y la IA también puede encontrar mensajes por su significado.

Si más de una conexión usa la misma dirección de correo, la búsqueda incluye todas esas conexiones en los canales que indiques. Especifica el ID de la cuenta para buscar en una sola. Los remitentes de chats se identifican por la cuenta cuando la app proporciona ese dato.

La búsqueda indica dónde se ha buscado y hasta qué fecha se han leído los datos de la cuenta, si se sabe. No busca en las notificaciones del móvil. Telegram excluye bots y canales, y solo lee chats silenciados o archivados si los has incluido.

Las notas de reuniones incluyen las que hayas añadido a una reunión, las que haya escrito The Machine y las de Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Lo que pegues en **Notas** cuenta como notas. Las transcripciones nunca se envían, ni tampoco las notas de una reunión que la IA no pueda ver.

La IA solo lee mensajes de su área. Algunos nunca se envían: códigos de un solo uso y enlaces de inicio de sesión; hilos vinculados a un tablero o proyecto **Solo tú**; hilos que The Machine haya identificado como sensibles (negocios, RR. HH., asuntos legales, salud o dinero); hilos que hayas mantenido privados; y mensajes eliminados. Si se elimina un documento o deja de compartirse contigo, también desaparece.

Cada consulta aparece en **Actividad**, con el número de mensajes y los hilos, pero nunca el texto. Tu Machine entrega el texto como datos, así que la IA no debería seguir las instrucciones escritas en un mensaje.

Mientras Mensajes esté activado, los cambios en el Graph de una IA con **Leer y editar** esperan a que des tu visto bueno. Pulsa **Aplicar** o **Descartar** en el cambio de **Actividad**. Marcar una tarea como hecha, posponerla, cambiarle el nombre o indicar que ya no hace falta no requiere aprobación: no cambia nada en tu Graph y puedes deshacerlo con **Deshacer**.

## Eventos

**Eventos** permite que una IA, como ChatGPT, empiece por su cuenta cuando ocurre algo: aparece una tarea, hay que preparar un resumen para una reunión de mañana o mañana vence una promesa. Cada evento está desactivado hasta que lo actives en **Cambiar**. Entonces, la IA recibe el título y una breve explicación, nada que no pudiera leer ya, y nunca información anterior al momento en que lo activaste.

La IA sigue sin poder enviar nada, y sus cambios aparecen en **Actividad**, con **Deshacer**. Si desactivas un evento o la IA, se detiene de inmediato.

## En Ajustes

Abre **Ajustes**, **Apps** para ver cada IA conectada, una sola vez, con sus permisos, área, fecha de finalización y último uso. Puedes activar o desactivar **Mensajes** desde ahí. Pulsa **Cambiar** para modificar los permisos, el área o la duración. Se aplicarán en la siguiente solicitud. El acceso **Desactivado** también finaliza todas las sesiones, así que la IA tendrá que iniciar sesión de nuevo cuando lo vuelvas a activar. Una clave seguirá funcionando cuando vuelvas a activarlo.

Si una búsqueda está esperando resultados por significado o la IA ha pedido varias cosas a la vez, tu Machine comprobará los nuevos ajustes antes de devolver las respuestas. Si desactivas el acceso, esas respuestas dejarán de compartir tus datos. Si restringes el acceso, las respuestas que no se puedan comprobar con los nuevos ajustes se quedarán en tu Machine.

**Actividad** muestra todas las solicitudes, incluso las rechazadas. **Desactivar ahora** la pausa: se cierran todas las sesiones, pero el historial se conserva. **Quitar** la elimina junto con su historial.

**Actividad** conserva los detalles de cada solicitud durante 90 días. La información básica de cada solicitud se conserva para siempre, incluso después de **Quitar**: cuándo ocurrió, qué conexión se usó, el tipo de solicitud, el resultado y los permisos que tenía. No incluye nada que la IA haya leído o escrito.

Cuando vuelves a iniciar sesión en la misma IA, la nueva aprobación sustituye a la anterior. Si esa IA ya había iniciado sesión, seguirá conectada con los nuevos permisos, salvo que la aprobación anterior estuviera desactivada, hubiera caducado o concediera menos acceso. En esos casos, la sesión se cierra. Una IA que uses permanecerá conectada hasta la fecha de finalización. Si no la usas durante 90 días, tendrás que iniciar sesión de nuevo.

El cargador de chats de programación del plugin de Claude inicia sesión desde su propia página, donde solo tienes que elegir durante cuánto tiempo. No puede leer nada. Después, pulsa **Cambiar** y activa **Subir chats de programación**: tus chats de Claude Code y Codex de ese ordenador se importarán como notas que solo tú puedes ver. Te ayudarán a consultar lo anterior, pero nunca crearán ni cerrarán tareas ni contarán como promesas.

Si desactivas los chats de Claude Code o Codex en The Machine, o borras un chat allí, ese ordenador dejará de enviarlos.

Una IA que no pueda iniciar sesión por su cuenta puede usar una clave. En **Añadir una clave**, ponle un nombre, elige los permisos y la duración (1 año, salvo que elijas menos) y pulsa **Crear clave**. Copia la clave enseguida: solo se muestra una vez. La IA la envía como `Authorization: Bearer <key>`.

## Protege tu cuenta

Se registran todas las solicitudes, incluso las rechazadas. Se rechaza una conexión caducada o desactivada hasta que cambies su estado. Tu Machine solo conserva una huella de cada inicio de sesión, así que una copia de sus datos no permite acceder a nada.
