---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Las respuestas solo se envían cuando las apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 36d0692b0a6698c9
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando mientras estás despierto. No marca nada como leído. También llegan los mensajes de conversaciones que archivaste y las solicitudes de mensajes; el spam queda fuera.

Si tu Machine recibe primero un mensaje de LinkedIn a través de las [Notificaciones de Android](android.md), puede consultar LinkedIn antes mientras estás despierto. Hace como máximo una comprobación adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo poco después. El mensaje completo sustituye a la vista previa en la [Bandeja de entrada](inbox.md).

En la [Bandeja de entrada](inbox.md), **Visto** indica el último mensaje que LinkedIn marca como leído. The Machine solo usa los recibos que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es director de ventas en Acme; antes era responsable de ventas en Acme».

El cargo se obtiene del titular de su perfil, por ejemplo «Director de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a la persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también aparece desde cuándo tenéis conexión.

La lectura es muy lenta: una página cada vez, con varios minutos de diferencia, unas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta se empieza a enviar cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y se envían por orden usando el navegador de tu Machine con la sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió, sin volver a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si se desconoce.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario cuando apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Es muy poco probable que leer mensajes y enviar de vez en cuando uno que hayas aprobado cause problemas; los envíos masivos o automatizados pueden bloquear una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Vuelve a elegir el emoji para quitarlo.

## Bienvenida de LinkedIn

Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: envía una solicitud de contacto con una nota, luego un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

Encontrarás la plantilla de bienvenida para nuevos registros en **Secuencias de LinkedIn**. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de la persona. El contador de la nota calcula su longitud con un nombre largo.
3. Define el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue las indicaciones de **Añadir una clave** en **Ajustes** > **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a las que ya has invitado, y se detiene si alguien te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. También se pausa si la pones en pausa manualmente, si LinkedIn cierra la sesión de tu Machine o si solicita una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta te indica que necesita tu atención y por qué. También tienes las opciones **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, que le proporciona `name` y `linkedin_url`.

## Secuencias de LinkedIn

Las secuencias están disponibles al conectar LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebes. Si ya configuraste la bienvenida, se conservan sus textos, personas y aprobación.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Si está cerrada, indica cuántas secuencias están activas o en pausa y cuándo será el próximo envío. Se abre automáticamente cuando una secuencia necesita tu atención; si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y, más adelante, un segundo.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora siguiente a que acepten.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de contacto con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un único texto: se envía como mensaje a alguien con quien tienes conexión y como nota de la solicitud de contacto a cualquier otra persona. Por eso, el contador de debajo indica el espacio disponible para la nota. La opción se decide al enviarlo: si alguien conecta contigo mientras espera, recibe el mensaje.

Un paso configurado para después de que acepten se envía justo después de la aceptación. Para los demás pasos, puedes elegir enviarlos a cualquiera, solo a contactos o solo a personas con las que no tienes conexión. Puedes programarlos para que se envíen enseguida o unos minutos, horas o días después del paso anterior o de la aceptación. Añade, quita y cambia el orden de los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para insertar esos datos. Si no se conoce alguno de ellos, se omite a la persona y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué debes corregir y en qué campo. Los textos se quedan guardados. Los marcadores de posición necesitan las llaves: `first_name` sin ellas se enviaría como una palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te pregunta antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite que supere el de tu cuenta. Primero, auméntalo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega los enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas a la vez. En la lista aparece el paso y el estado de cada persona. **Detener** termina la secuencia de una persona; **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía su condición, por ejemplo, «Paso 1 omitido: sin conexión». No se ha enviado nada en ese paso. Si a alguien que añades le falta una frase personal necesaria para sus mensajes, aparece enseguida **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya está invitada, si no se encuentra su perfil, si su perfil tiene otro nombre o si pulsas **Detener**.

Una versión corta del nombre cuenta como el mismo nombre, por ejemplo, Alex por Alexander o Bob por Robert. Sus mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre de su perfil. Continuará desde donde se detuvo y no se volverá a enviar nada de lo que ya se haya enviado.

### Una frase personal

Pon `personal_line` entre llaves en una nota de invitación o un mensaje para personalizarlo para cada persona. Debajo de la nota, la ventana indica cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, junto con los datos de cada persona. Apruebas una vez los textos que la rodean. La frase se envía tal cual, sin necesidad de aprobarla por separado.

En **Personas** aparecen los mensajes de cada persona tal como se enviarán, con su frase en negrita. Primero aparece quien necesita una frase y después quién sigue. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, sin detener la secuencia. **Detener** termina la secuencia para esa persona. Si alguien no tiene frase, se omite: pulsa **Escribe una línea** para que continúe. En Actividad puedes ver lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación, la frase y el resto del texto deben caber en los 200 caracteres que permite LinkedIn. Esto se comprueba cuando la añades.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. También cuentan las respuestas de la Bandeja de entrada:

- Solicitudes de contacto: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas, que nunca puede superar el de la cuenta.

La secuencia envía los mensajes durante su horario de envío, que corresponde a tu horario laboral salvo que elijas otro. Los distribuye de forma uniforme para no enviarlos todos de golpe. Si un paso está configurado para enviarse enseguida, también espera a ese horario: fuera de él, la persona verá «Se envía a las 09:00». Si se alcanza un límite, verá «En espera del límite por hora» o «En espera del límite de mañana». No se descarta nada. En cada secuencia aparece el próximo envío previsto.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de lectura y edición. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea y marca una clave de lectura y edición que lleva el nombre de la secuencia y dura un año. Copia la clave enseguida: solo se muestra una vez. Guarda la secuencia o vuelve a aprobarla si está activa. Las claves que hayas creado en **Ajustes** > **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan y alguien no tiene ese dato, se omite y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Si superas el límite, la respuesta indica cuándo podrás volver a añadir personas.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve una secuencia que use ese dato en sus textos. Una IA conectada puede usar las mismas dos herramientas en Ask. Las IA conectadas con permisos de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**. Si marcas una, podrá añadir personas del mismo modo.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

En una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviar un código por correo. Introdúcelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al principio o no ocurre nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para confirmar que no eres un robot, complétala en el navegador de tu Machine.

## Desconectarlo

- En el panel: abre **Conexiones**, selecciona LinkedIn y ve a **Detalles** > **Desconectar**. Dejará de leer tus mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión de LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
