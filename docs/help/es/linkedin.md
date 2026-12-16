---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: d1de85cbbf8f6f49
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el día, en el navegador de tu Machine con tu sesión iniciada. No marca nada como leído. También recibe respuestas en conversaciones que hayas archivado y solicitudes de mensajes; el spam queda fuera.

Si tu Machine recibe primero un mensaje de LinkedIn a través de [Notificaciones de Android](android.md), puede consultar LinkedIn antes durante el día. Hace como máximo una consulta adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. El mensaje completo sustituye a la vista previa en la [Bandeja de entrada](inbox.md).

En la [Bandeja de entrada](inbox.md), **Visto** indica el último mensaje que LinkedIn confirma como leído. The Machine solo usa las confirmaciones que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes, Sales Lead en Acme».

El cargo se obtiene de su titular, por ejemplo, «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Busca a cada persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que el nombre completo corresponda a una sola persona de tu Graph. En su página también se muestra desde cuándo estáis conectados.

Lee muy despacio: una página cada vez, con minutos de diferencia, unas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones llevan alrededor de cuatro días. Si LinkedIn pone dificultades, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta empieza cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y se envía por orden con el navegador de tu Machine con tu sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió, pero no vuelve a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío enlaza al identificador público de la persona o muestra **perfil de LinkedIn** si no se conoce ese identificador.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario después de que apruebes los textos.

LinkedIn no ofrece una forma oficial de hacer esto. Leer y enviar de vez en cuando un mensaje que hayas aprobado difícilmente te causará problemas. Los envíos masivos o automatizados pueden bloquear una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor sobre un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Elige el mismo emoji de nuevo para quitarlo.

## Bienvenida de LinkedIn

Todavía no está disponible en todas las Machines. Da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: envía una solicitud de conexión con una nota, luego un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Define el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de Read & edit, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de ese momento, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a las que ya has invitado, y se detiene si alguien te escribe o su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. También se pausa si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que necesita que intervengas y por qué. También tienes las opciones **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, proporcionándole `name` y `linkedin_url`.

## Secuencias de LinkedIn

Todavía no está disponible en todas las Machines. En las que sí, la bienvenida de LinkedIn anterior se convierte en una de tus secuencias, con sus textos, personas y aprobación tal como estaban. Una secuencia envía por su cuenta a cada persona que añadas los pasos que hayas aprobado, dentro de sus límites.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o en pausa y cuándo se enviará el siguiente mensaje. Se abre automáticamente cuando necesita que intervengas. Si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y, más adelante, un segundo.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora posterior a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un solo texto: se envía como mensaje a las personas con las que ya tienes conexión y como nota de solicitud de conexión a las demás. Por eso, el contador de debajo indica el espacio disponible para la nota. La decisión se toma al enviar: si alguien conecta contigo mientras espera, recibe el mensaje.

Un paso posterior a la aceptación se envía de forma natural. Cada uno de los demás pasos se envía a cualquiera, solo a las personas con las que ya tienes conexión o solo a aquellas con las que no la tienes. Puede enviarse enseguida, unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y reordena los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para rellenar esos datos. Si no se conoce alguno de ellos, se omite a esa persona y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué tienes que corregir y en qué campo. Los textos se conservan. Los marcadores de posición necesitan las llaves: `first_name` sin ellas se enviaría como una palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, primero se te pregunta.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite superior al de tu cuenta. Primero, súbelo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 de una vez. La lista muestra el paso y el estado de cada persona. **Detener** pone fin a la secuencia de una persona y **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía su condición, por ejemplo, «Paso 1 omitido: no hay conexión». No se ha enviado nada en ese paso. Si alguien se añade sin una frase personal que necesiten sus mensajes, aparece enseguida **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya tiene una invitación, si no se encuentra su perfil, si el perfil tiene otro nombre o si pulsas **Detener**.

Una forma abreviada del nombre de pila cuenta como el mismo nombre, como Alex para Alexander o Bob para Robert. Los mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en su perfil. Continuará desde donde se detuvo y no se repetirá nada de lo que ya se haya enviado.

### Una frase personal

Pon `personal_line` entre llaves en una nota de invitación o un mensaje para escribir algo distinto para cada persona. Debajo de la nota, la ventana muestra cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, con cada persona. Apruebas una sola vez los textos que la rodean. La frase se envía tal como está escrita, sin una aprobación aparte.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, quien necesita una frase; después, quién va a continuación. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, mientras la secuencia sigue en marcha. **Detener** pone fin a la secuencia para esa persona. Si alguien no tiene una frase, se omite. Pulsa **Escribe una línea** para que continúe. En Actividad se muestra lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación debe caber en el límite de 200 caracteres de LinkedIn junto con el resto del texto. Se comprueba al añadirla.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de la Bandeja de entrada también cuentan:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas. Nunca puede superar los límites de la cuenta.

La secuencia envía mensajes durante el horario de envío que elijas, o durante tu horario laboral si no eliges otro. Los reparte de forma uniforme para que nunca se envíen de golpe. Los pasos configurados para enviarse enseguida también esperan a que empiece ese horario: fuera de él, aparece «Se envía a las 09:00». Si se supera un límite, aparece «Espera al límite por hora» o «Espera al límite de mañana». No se descarta ningún envío. Cada secuencia muestra su próximo envío previsto.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de Read & edit. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea y marca una clave de Read & edit con el nombre de la secuencia y una duración de un año. Copia la clave enseguida: solo se muestra una vez. Guarda la secuencia o vuelve a aprobarla si está activa. Las claves que hayas creado en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan y una persona no tiene ese dato, se la omite y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Quienes ya estén en la secuencia no cuentan. Al superar ese límite, la respuesta indica cuándo se podrá volver a añadir personas.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve los datos de una secuencia cuyos textos lo usen. Una IA conectada en Ask puede usar las mismas dos herramientas. Las IA conectadas con Read & edit, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**. Si las marcas, podrán añadir personas de la misma manera.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Sign in to LinkedIn** e inicia sesión en el navegador de tu Machine. Se conecta automáticamente cuando hayas iniciado sesión.

Si usas una Machine alojada, también puedes hacerlo desde tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

A menudo, LinkedIn envía un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el diálogo de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para robots, complétala en el navegador de tu Machine.

## Desconectarla

- En el panel: abre **Conexiones**, selecciona LinkedIn y pulsa **Detalles** y luego **Desconectar**. Dejará de leer mensajes. Se conserva lo que ya haya importado.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
