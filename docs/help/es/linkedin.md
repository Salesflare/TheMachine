---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con la sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: e5172dc8dbd27851
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el día en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído. También recibe respuestas en conversaciones que archivaste y solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa las confirmaciones que LinkedIn le da durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas nuevas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era jefe de ventas en Acme».

El cargo se obtiene del titular del perfil, como «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Encuentra a la persona mediante el enlace a su perfil o su nombre y empresa. Si no hay una empresa con la que comparar, basta con que haya una sola persona en tu Graph con ese nombre completo. En su página también aparece desde cuándo tenéis conexión.

Lee muy despacio: una página cada vez, con minutos de diferencia, unas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. Para empezar a responder, pulsa **Enviar**, tanto desde la Bandeja de entrada como desde una tarea. Las respuestas se envían por orden usando el navegador de tu Machine con la sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes antiguos. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

La bienvenida de LinkedIn que aparece más abajo sigue su propio horario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Es muy poco probable que leer y enviar algún mensaje aprobado te cause problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Usa LinkedIn para reaccionar a un mensaje. Esta conexión no puede enviar reacciones.

## Bienvenida de LinkedIn

Aún no está disponible en todas las Machine. Da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: envía una solicitud de conexión con una nota y, si la aceptan, un mensaje 2 horas después y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud usando un nombre de pila largo.
3. Define el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los mensajes se envían automáticamente durante tu horario laboral. Se omite a las personas con las que ya tienes conexión o a las que ya invitaste, y se deja de enviar a alguien si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que lo vuelvas a aprobar. También se pausa si tienes cuidado, si LinkedIn cierra la sesión de tu Machine o si te pide una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta te indica que necesita que intervengas y por qué. También tienes las opciones **Pausar** y **Detener**.

La clave inicia el proceso para alguien con la herramienta `start_linkedin_welcome`, y le proporciona `name` y `linkedin_url`.

## Secuencias de LinkedIn

Aún no está disponible en todas las Machine. Donde sí está disponible, la bienvenida de LinkedIn anterior pasa a ser una de tus secuencias, con sus textos, personas y aprobación tal como estaban. Una secuencia envía automáticamente a cada persona que añades los pasos que aprobaste, dentro de los límites establecidos.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Si está cerrada, indica cuántas secuencias están activas o en pausa y cuándo se enviará el siguiente mensaje. Se abre automáticamente cuando una secuencia necesita que intervengas; si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y otro más tarde.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: envía un mensaje si ya tenéis conexión; si no, envía una solicitud de conexión con una nota y da las gracias durante la hora siguiente a que la acepten.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso puede ser una invitación, una solicitud de conexión con una nota opcional o un mensaje. Puedes enviarlo a cualquier persona, solo a quienes tengan conexión contigo o solo a quienes no la tengan. Puedes enviarlo enseguida o unos minutos, horas o días después del paso anterior, o cuando acepten. Añade, quita y reordena los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para rellenarlos. Si no se conoce uno de los datos de una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué tienes que corregir y en qué campo. Tus textos se guardan. Los marcadores de posición necesitan sus llaves: `first_name` sin ellas se enviaría como esa palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te pregunta antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que la vuelvas a aprobar.

No se acepta un límite que supere el de tu cuenta. Primero, auméntalo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas cada vez. La lista muestra el paso y el estado de cada persona. **Detener** finaliza la secuencia de una persona y **Quitar** la elimina.

La secuencia de una persona se detiene si te escribe, si ya tiene una invitación, si no se encuentra el perfil o si pulsas **Detener**.

### Una frase personalizada

Pon `personal_line` entre llaves en una nota de invitación o un mensaje para escribir algo distinto a cada persona. Debajo de la nota, la ventana indica cuántos caracteres quedan.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, junto con cada persona. Apruebas una vez los textos que la rodean. La frase se envía tal como está escrita, sin una aprobación aparte.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, quienes necesitan una frase, y después, quién sigue. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, mientras la secuencia sigue activa. **Detener** finaliza la secuencia para esa persona. Si alguien no tiene una frase, se omite. Pulsa **Escribe una línea** para añadirla y continuar. Actividad muestra lo que se envió.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres, sin marcadores de posición ni enlaces. En una nota de invitación, debe caber en el límite de 200 caracteres de LinkedIn junto con el resto del texto. Se comprueba al añadirla.

### Límites y horario de envío

Los **Límites** de la lista de Secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de la Bandeja de entrada también cuentan:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas, que nunca puede superar el de la cuenta.

Las secuencias se envían durante el horario de envío que elijas, que por defecto es tu horario laboral. Los envíos se distribuyen de forma uniforme para evitar ráfagas. Los pasos configurados para enviarse enseguida también esperan a ese horario: fuera de él, aparece «Se envía a las 09:00». Si se alcanza un límite, aparece «A la espera del límite por hora» o «A la espera del límite de mañana». No se descarta nada. Cada secuencia muestra cuándo está previsto el siguiente envío.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de lectura y edición. Crea una en **Ajustes**, **Apps**, selecciónala en **Añadir personas con tu clave de API** en la secuencia y vuelve a aprobarla. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan, se omite a quien no tenga ese dato y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Si superas el límite, la respuesta indica cuándo podrás volver a añadir personas.

`list_linkedin_sequences` indica los nombres de tus secuencias y `needs_personal_line` los de aquellas cuyos textos lo usan. Una IA conectada en Ask puede usar las mismas dos herramientas.

## Conectar LinkedIn

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. La conexión se establece automáticamente cuando inicias sesión.

Si tienes una Machine alojada, también puedes usar la página de configuración app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviar un código por correo. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para saber si eres una persona, complétala en el navegador de tu Machine.

## Desconectar LinkedIn

- En el panel: abre **Conexiones**, selecciona LinkedIn y ve a **Detalles**. Después, pulsa **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
