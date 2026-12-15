---
title: LinkedIn
area: connections
summary: Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 872f6de61a76c8b5
---
## Qué lee

Lee tus mensajes de LinkedIn. Lo hace de vez en cuando durante tus horas de actividad, en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído. También recibe las respuestas de las conversaciones que archivaste y las solicitudes de mensajes. El spam no se incluye.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa los recibos que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas nuevas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era jefe de ventas en Acme».

El cargo se obtiene del titular del perfil, como «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a cada persona mediante el enlace a su perfil o por nombre y empresa. Si no hay una empresa con la que comparar, basta con el nombre completo si solo hay una persona en Graph con ese nombre. En su página también se indica desde cuándo tenéis conexión.

La lectura es muy lenta: una página cada vez, con varios minutos entre una y otra, y unas pocas decenas de páginas al día, solo durante el día. Leer unos 3.000 contactos lleva unos cuatro días. Si LinkedIn pone algún impedimento, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. Para empezar a responder, pulsa **Enviar**, tanto desde la bandeja de entrada como desde una tarea. Las respuestas se envían en orden desde el navegador de tu Machine con la sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Si un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario cuando apruebas sus textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando uno que hayas aprobado es muy poco probable que cause problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Para reaccionar a un mensaje, usa LinkedIn. Esta conexión no puede enviar reacciones.

## Bienvenida de LinkedIn

Todavía no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: una solicitud de conexión con una nota, un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota estima su longitud teniendo en cuenta un nombre de pila largo.
3. Define el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue los pasos de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de ese momento, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a las que ya has invitado, y deja de enviar mensajes a una persona si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. También se pausa si la Machine detecta un problema o si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que necesita que intervengas y explica por qué. También tienes las opciones **Pausar** y **Detener**.

La clave inicia el proceso para alguien con la herramienta `start_linkedin_welcome`, proporcionándole `name` y `linkedin_url`.

## Secuencias de LinkedIn

Todavía no está disponible en todas las Machine. En las que sí lo está, la bienvenida de LinkedIn anterior pasa a ser una de tus secuencias, con sus textos, personas y aprobaciones tal como estaban. Una secuencia envía automáticamente a cada persona que añadas los pasos que hayas aprobado, dentro de los límites establecidos.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Si está cerrada, indica cuántas secuencias están activas o en pausa y cuándo se enviará el próximo mensaje. Se abre automáticamente cuando una secuencia necesita que intervengas. Si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y otro más adelante.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora posterior a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. El paso **Mensaje o invitación** tiene un solo texto: se envía como mensaje a alguien con quien ya tienes conexión y como nota de la solicitud de conexión a cualquier otra persona. Por eso, el contador que aparece debajo indica el espacio disponible para la nota. La opción se decide al enviar: si alguien conecta contigo mientras espera, recibe el mensaje.

Un paso posterior a la aceptación se envía justo después. Cualquier otro paso se envía a cualquier persona, solo a personas con las que ya tienes conexión o solo a personas con las que no tienes conexión. Puede enviarse enseguida o algunos minutos, horas o días después del paso anterior, o tras la aceptación. Puedes añadir, quitar y reordenar pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para rellenarlos. Si no se conoce alguno de esos datos de una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si hay algún problema que impide activarla, la ventana indica qué debes corregir y en qué campo. Los textos se quedan guardados. Los marcadores de posición necesitan llaves: si no las llevan, `first_name` se enviaría tal cual y no se acepta. Si cierras la ventana con cambios sin guardar, se te pregunta antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite superior al de tu cuenta. Primero, auméntalo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o pulsa **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas cada vez. La lista muestra el paso y el estado de cada persona. **Detener** finaliza la secuencia de una persona y **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía una condición, por ejemplo: «Paso 1 omitido: no hay conexión». No se ha enviado nada en ese paso. Si alguien se añade sin la frase personal que necesitan sus mensajes, aparece de inmediato **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya tiene una invitación, si no se encuentra su perfil, si el perfil tiene otro nombre o si pulsas **Detener**.

Un nombre abreviado cuenta como el mismo nombre de pila, por ejemplo, Alex para Alexander o Bob para Robert. Los mensajes usan el nombre con el que se añadió a la persona. Si la secuencia de alguien se detuvo porque el perfil tiene otro nombre, vuelve a añadir a esa persona con el nombre que aparece en su perfil. La secuencia continúa desde donde se detuvo y no se vuelve a enviar nada de lo que ya se haya enviado.

### Una frase personal

Pon `personal_line` entre llaves en una nota de invitación o en un mensaje para decir algo distinto a cada persona. Debajo de la nota, la ventana muestra cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, con cada persona. Solo tienes que aprobar una vez los textos que la rodean. La frase se envía tal cual, sin una aprobación aparte.

En **Personas** puedes ver los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, las personas que necesitan una frase, y después, quién va a continuación. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, mientras la secuencia sigue activa. **Detener** finaliza la secuencia para esa persona. Si alguien no tiene una frase, se omite. Pulsa **Escribe una línea** para que pueda continuar. Actividad muestra lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación, debe caber en el límite de 200 caracteres de LinkedIn junto con el resto del texto. Esto se comprueba al añadirla.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de la bandeja de entrada también cuentan:

- Solicitudes de conexión: 20 al día, 5 a la hora
- Mensajes: 50 al día, 10 a la hora

Cada secuencia también tiene su propio límite diario y por hora de personas nuevas, que nunca puede superar el de la cuenta.

Las secuencias se envían durante su horario de envío, que por defecto es tu horario laboral, a menos que elijas otro. Los envíos se distribuyen de manera uniforme durante ese horario para que no se acumulen. Un paso configurado para enviarse enseguida también espera a que empiece ese horario. Fuera de ese horario, se muestra «Se envía a las 09:00». Si se supera un límite, se muestra «A la espera del límite por hora» o «A la espera del límite de mañana». No se descarta ningún envío. Cada secuencia muestra cuándo está previsto el siguiente.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de lectura y edición. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea una clave de lectura y edición con el nombre de la secuencia, válida durante un año, y queda marcada. Cópiala enseguida: solo se muestra una vez. Guarda los cambios o vuelve a aprobar la secuencia si está activa. Las claves creadas en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan, se omite a quien no tenga ese dato y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Si superas el límite, la respuesta indica cuándo podrás volver a añadir.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve los nombres de las que usan ese marcador en sus textos. Una IA conectada en Ask puede usar las mismas dos herramientas. Las IA conectadas con permisos de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**. Si las marcas, pueden añadir personas de la misma manera.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. La conexión se establece automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde el terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

LinkedIn suele enviar un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de diálogo de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para robots, complétala en el navegador de tu Machine.

## Quitarla

- En el panel: abre **Conexiones**, selecciona LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
