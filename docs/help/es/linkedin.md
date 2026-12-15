---
title: LinkedIn
area: connections
summary: Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 00be4c664004ad20
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando mientras estás despierto. No marca nada como leído. También incluye mensajes de conversaciones que archivaste y solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa los recibos que LinkedIn le envía durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes, Sales Lead en Acme».

El cargo se obtiene de su titular, por ejemplo, «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Encuentra a la persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. Su página también muestra desde cuándo estáis conectados.

Lee muy despacio: una página cada vez, con varios minutos entre una y otra, unas decenas de páginas al día y solo durante el día. Leer unas 3.000 conexiones lleva unos cuatro días. Si LinkedIn pone obstáculos, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta se envía cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y las respuestas se envían en orden usando el navegador de tu Machine con la sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío enlaza al identificador público del destinatario o muestra **perfil de LinkedIn** si no se conoce su identificador.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar de vez en cuando un mensaje que hayas aprobado difícilmente causará problemas; los envíos masivos o automatizados pueden provocar el bloqueo de una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Usa LinkedIn para reaccionar a un mensaje. Esta conexión no puede enviar reacciones.

## Bienvenida de LinkedIn

Todavía no está disponible en todas las Machines. Da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: envía una solicitud de conexión con una nota y, después de que la acepten, un mensaje a las 2 horas y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula la longitud aproximada usando un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya estás conectado o a las que ya has invitado, y deja de escribir a una persona si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. La opción Careful también la pausa, igual que si LinkedIn cierra la sesión de tu Machine o solicita una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que necesita que intervengas y explica el motivo. También tienes las opciones **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, proporcionándole su `name` y su `linkedin_url`.

## Secuencias de LinkedIn

Todavía no está disponible en todas las Machines. Donde está disponible, la bienvenida de LinkedIn de arriba pasa a ser una de tus secuencias, con sus textos, personas y aprobaciones tal como estaban. Una secuencia envía automáticamente a cada persona que añadas los pasos que hayas aprobado, dentro de los límites establecidos.

En la tarjeta de LinkedIn, dentro de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o pausadas y cuándo será el próximo envío. Se abre automáticamente cuando una secuencia necesita que intervengas; si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y otro más tarde.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un mensaje si ya estáis conectados; si no, una solicitud de conexión con una nota y un mensaje de agradecimiento durante la hora siguiente a que la acepten.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Se envía a cualquiera, solo a personas con las que estés conectado o solo a personas con las que no estés conectado. Puede enviarse inmediatamente, o tras unos minutos, horas o días desde el paso anterior, o después de que acepten. Puedes añadir, quitar y cambiar el orden de los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para completar los datos. Si no se conoce el valor de alguien, se omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué hay que corregir y en qué campo; los textos se quedan guardados. Los marcadores necesitan las llaves: `first_name` sin ellas se enviaría como esa palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te preguntará antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se aceptan límites superiores a los de tu cuenta. Para aumentarlos primero, usa **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas cada vez. La lista muestra el paso y el estado de cada persona. **Detener** finaliza la secuencia de una persona; **Quitar** la elimina.

La secuencia de una persona se detiene si te escribe, si ya la has invitado, si no se encuentra el perfil, si el perfil tiene otro nombre o si pulsas **Detener**.

Una forma abreviada del nombre de pila cuenta como el mismo nombre, como Alex para Alexander o Bob para Robert. Sus mensajes usan el nombre con el que se añadió. Si la secuencia de alguien se detuvo porque el perfil tiene otro nombre, vuelve a añadirlo con el nombre que aparece en su perfil. La secuencia continúa desde donde se detuvo y no se vuelve a enviar nada de lo que ya se haya enviado.

### Una frase personalizada

Pon `personal_line` entre llaves en una nota de invitación o en un mensaje para escribir algo distinto a cada persona. Debajo de la nota, la ventana muestra cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, junto con cada persona. Apruebas una sola vez los textos que la rodean. La frase se envía tal como está escrita, sin necesidad de aprobarla por separado.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero quienes necesitan una frase y luego quién va después. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, mientras la secuencia sigue en marcha. **Detener** termina la secuencia para esa persona. Si alguien no tiene una frase, se omite. Pulsa **Escribe una línea** para que continúe. Actividad muestra lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres, sin marcadores ni enlaces. En una nota de invitación, debe caber en el límite de 200 caracteres de LinkedIn junto con el resto del texto. Esto se comprueba cuando la añades.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias, y también cuentan las respuestas de la Bandeja de entrada:

- Solicitudes de conexión: 20 al día, 5 a la hora
- Mensajes: 50 al día, 10 a la hora

Cada secuencia también tiene su propio límite diario y por hora para nuevas personas, que nunca puede superar el de la cuenta.

La secuencia envía mensajes durante su horario de envío, que por defecto es tu horario laboral, salvo que elijas otro. Los reparte de manera uniforme para que nunca se envíen de golpe. Los pasos configurados para enviarse inmediatamente también esperan a ese horario: fuera de él, aparece «Se envía a las 09:00». Si se supera un límite, aparece «Espera al límite por hora» o «Espera al límite de mañana». No se pierde ningún envío. Cada secuencia muestra la hora prevista del siguiente.

### Añadir personas con tu clave de API

Zapier, Make o un script propio pueden añadir personas con una clave de lectura y edición. Crea una en **Ajustes**, **Apps**, marca la opción en **Añade personas con tu clave de API** dentro de la secuencia y vuelve a aprobarla. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan, se omite a quien no tenga ese dato y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Si superas el límite, la respuesta indica cuándo podrás volver a añadir.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve los datos de una secuencia cuyos textos lo usen. Una IA conectada en Ask puede usar las mismas dos herramientas.

## Conectar

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

A menudo, LinkedIn envía un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para saber si eres un robot, complétala en el navegador de tu Machine.

## Desconectarlo

- En el panel: abre **Conexiones**, selecciona LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se queda.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
