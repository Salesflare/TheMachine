---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 43ca56f62af73100
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el día, en el navegador de tu Machine con tu sesión iniciada. No marca nada como leído. También llegan los mensajes de las conversaciones que archivaste y las solicitudes de mensajes; el spam no aparece.

Si tu Machine recibe primero un mensaje de LinkedIn a través de las [Notificaciones de Android](android.md), puede revisar LinkedIn antes durante el día. Hace como máximo una comprobación adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. El mensaje completo sustituye a la vista previa en la [Bandeja de entrada](inbox.md).

En la [Bandeja de entrada](inbox.md), **Visto** indica que el último mensaje que LinkedIn notificó como leído. The Machine solo usa los avisos de lectura que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte el aviso, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas nuevas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era director de ventas en Acme».

El cargo se obtiene de su titular, por ejemplo, «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a la persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo estáis conectados.

Lee los perfiles muy despacio: una página cada vez, con minutos de diferencia y unas pocas decenas al día, solo durante el día. Revisar unas 3.000 conexiones lleva unos cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta empieza cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y se envían en orden con el navegador de tu Machine con la sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Cuando un borrador está dirigido a un perfil, la vista previa del envío enlaza al nombre de usuario público de la persona destinataria o muestra **perfil de LinkedIn** si no se conoce ese nombre.

La bienvenida de LinkedIn que aparece más abajo sigue su propio horario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar de vez en cuando un mensaje que hayas aprobado difícilmente causará problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor sobre un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn vinculada. Vuelve a elegir el emoji para quitar la reacción.

## Bienvenida de LinkedIn

La opción **Dar la bienvenida a las nuevas altas** de **Secuencias de LinkedIn** da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

Usa **Dar la bienvenida a las nuevas altas** en **Secuencias de LinkedIn** para configurarla. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud con un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente dentro de tu horario laboral. Omite a las personas con las que ya estás conectado o a las que ya has invitado, y se detiene si alguien te escribe o su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la bienvenida se pausa hasta que vuelvas a aprobarlo. También se pausa si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad: **Bienvenida de LinkedIn** en la tarjeta te indica que necesita que intervengas y por qué. También tienes las opciones **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, proporcionándole `name` y `linkedin_url`.

## Secuencias de LinkedIn

Las secuencias de LinkedIn están disponibles al conectar LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebas. Si ya configuraste la bienvenida, conserva sus textos, personas y aprobación.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o en pausa y cuándo se enviará el próximo mensaje. Se abre automáticamente cuando necesita que intervengas; si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y, más adelante, un segundo.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora siguiente a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un solo texto: se envía como mensaje a una persona con la que ya estás conectado y como nota de la solicitud de conexión a las demás. Por eso, el contador que aparece debajo indica el espacio disponible para la nota. Se decide en el momento del envío: si alguien se ha conectado contigo mientras esperaba, recibe el mensaje.

Un paso que se envía después de que acepten continúa de forma natural. Cada uno de los demás pasos se envía a cualquiera, solo a quienes tengan una conexión o solo a quienes no la tengan. Puedes configurarlo para que se envíe de inmediato, unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y reordena los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para rellenarlos. Se omite a quien no tenga un valor conocido para uno de ellos y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué debes corregir y en qué campo; los textos quedan guardados. Los marcadores de posición necesitan sus llaves: si envías `first_name` sin ellas, se enviará como una palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te pregunta antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite superior al de tu cuenta: primero auméntalo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas cada vez. La lista muestra el paso y el estado de cada persona. **Detener** termina la secuencia de una persona; **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía su condición, por ejemplo, «Se ha omitido el paso 1: no hay conexión». No se ha enviado nada en ese paso. Si alguien se añade sin la frase personal que necesitan sus mensajes, aparece de inmediato **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya la has invitado, si no se encuentra su perfil, si su perfil tiene otro nombre o si pulsas **Detener**.

Una forma corta del nombre de pila cuenta como el mismo nombre, por ejemplo, Alex por Alexander o Bob por Robert. Sus mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en su perfil. Continuará desde donde se detuvo y no se volverá a enviar nada de lo que ya se haya enviado.

### Una frase personal

Pon `personal_line` entre llaves en una nota de invitación o un mensaje para escribir algo distinto para cada persona. Debajo de la nota, la ventana indica cuántos caracteres quedan.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, con cada persona. Apruebas una vez los textos que la acompañan. La frase se envía tal como está escrita, sin necesidad de aprobarla por separado.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, quién necesita una frase; después, quién va a continuación. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, y la secuencia sigue en marcha. **Detener** termina la secuencia para esa persona. Si alguien no tiene una frase, se omite: pulsa **Escribe una línea** para que pueda continuar. Actividad muestra lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación, debe caber en los 200 caracteres que permite LinkedIn junto con el resto del texto. Esto se comprueba cuando la añades.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de la Bandeja de entrada también cuentan para esos límites:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para personas nuevas, que nunca puede superar el de la cuenta.

La secuencia envía mensajes dentro de su horario de envío, tu horario laboral salvo que elijas otro, y los reparte de forma uniforme para que nunca envíe muchos de golpe. Un paso configurado para enviarse de inmediato también espera a ese horario: fuera de él, aparece «Se enviará a las 09:00» junto a la persona. Si se supera un límite, aparece «Esperando al límite por hora» o «Esperando al límite de mañana». No se pierde nada. Cada secuencia muestra el próximo envío previsto.

### Añadir personas con tu clave de API

Zapier, Make o un script tuyo pueden añadir personas con una clave de lectura y edición. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea una clave de lectura y edición con el nombre de la secuencia, válida durante un año, y se marca su casilla. Copia la clave enseguida: solo se muestra una vez. Guarda los cambios o vuelve a aprobar la secuencia si está activa. Las claves que hayas creado en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan y una persona no tiene ese valor, se omite y la respuesta lo indica.
- Si añades dos veces a una persona, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. No se cuentan las que ya están en la secuencia. Al superar el límite, la respuesta indica cuándo podrás volver a añadirlas.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve los nombres en una secuencia cuyos textos lo usan. Una IA conectada en Ask puede usar las mismas dos herramientas. Las IA conectadas con acceso de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**: si marcas su casilla, pueden añadir personas de la misma manera.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. La conexión se establece automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para verificar que no eres un robot, complétala en el navegador de tu Machine.

## Desconectarla

- En el panel: abre LinkedIn en **Conexiones**, pulsa **Detalles** y luego **Desconectar**. Dejará de leer los mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Configuración, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
