---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 5c1d33bb537cbeb2
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando, mientras estás despierto, en el navegador de tu Machine con tu sesión iniciada. No marca nada como leído. También recibe las respuestas de conversaciones que archivaste y las solicitudes de mensajes; el spam queda fuera.

Los archivos, las fotos, los GIF, los vídeos y los mensajes de voz aparecen debajo del mensaje en [Bandeja de entrada](inbox.md) y en las tareas. Toca un archivo adjunto para abrir la conversación en LinkedIn. Las revisiones y las IA conectadas pueden ver qué se adjuntó. Tu Machine no descarga los archivos adjuntos.

Si LinkedIn se lo indica, los archivos muestran su nombre y tamaño. Las publicaciones compartidas, los perfiles y los mensajes reenviados aparecen identificados cuando LinkedIn incluye su título.

Si tu Machine recibe primero un mensaje de LinkedIn mediante las [Notificaciones de Android](android.md), puede consultar LinkedIn antes mientras estás despierto. Hace como mucho una comprobación adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. El mensaje completo sustituye a la vista previa en la [Bandeja de entrada](inbox.md).

En la [Bandeja de entrada](inbox.md), **Visto** indica que LinkedIn marca como leído el último mensaje. Machine solo usa los recibos que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es director de ventas en Acme; antes era responsable de ventas en Acme».

El cargo se obtiene del titular, por ejemplo, «Director de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Los encuentra por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también aparece desde cuándo estáis conectados.

La lectura es muy lenta: una página cada vez, con minutos de diferencia, unas pocas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta se pone en marcha cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y se envía por orden con el navegador de tu Machine con tu sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes antiguos. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Si un borrador va dirigido a un perfil, la vista previa de envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

La bienvenida de LinkedIn que aparece más abajo sigue su propio horario cuando apruebas sus textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar de vez en cuando un mensaje que hayas aprobado difícilmente dará problemas; el envío masivo o automatizado puede bloquear una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor por un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Vuelve a elegir el emoji para quitarlo.

## Bienvenida de LinkedIn

El ajuste preestablecido **Dar la bienvenida a las nuevas altas** de **Secuencias de LinkedIn** da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje dos horas después de que la acepten y otro tres días más tarde.

Usa **Dar la bienvenida a las nuevas altas** en **Secuencias de LinkedIn** para configurarlo. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Configura el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, ve a **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de ese momento, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya estás conectado o a las que ya invitaste, y se detiene si alguien te escribe o su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la bienvenida se pausa hasta que vuelvas a aprobarla. También se pausa si tiene algún problema, si LinkedIn cierra la sesión de tu Machine o si pide una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que tienes que intervenir y explica el motivo. También puedes **Pausar** o **Detener** la bienvenida.

La clave inicia la bienvenida para alguien con la herramienta `start_linkedin_welcome`, dándole `name` y `linkedin_url`.

## Secuencias de LinkedIn

Las secuencias de LinkedIn están disponibles cuando conectas LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebes. Si ya configuraste la bienvenida, conserva sus textos, personas y aprobación.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o en pausa y cuándo será el próximo envío. Se abre automáticamente cuando una secuencia requiere tu atención; de lo contrario, se queda como la dejaste.

Si el navegador de tu Machine está ocupado o se está reiniciando, la secuencia espera y vuelve a intentarlo automáticamente. Solo se pausa cuando tienes que intervenir: ábrela con **Editar** para ver el motivo y pulsa **Reanudar** cuando lo hayas solucionado.

Pulsa **Nueva secuencia** y elige uno de estos tres tipos:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y, más adelante, otro.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora posterior a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. El paso **Mensaje o invitación** tiene un solo texto: se envía como mensaje a alguien con quien ya estás conectado y como nota de solicitud de conexión a cualquier otra persona. Por eso, el contador de debajo indica cuánto espacio hay para la nota. Se decide en el momento del envío: si alguien se conecta contigo mientras espera, recibirá el mensaje.

Un paso posterior a la aceptación se envía justo después. Los demás pasos se envían a cualquier persona, solo si ya está conectada contigo o solo si no lo está. Pueden enviarse inmediatamente, unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y reordena los pasos.

Escribe `first_name`, `name`, `company` o `personal_line` entre llaves para rellenarlos. Si no se conoce el valor de alguno para una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué tienes que corregir y en qué campo. Los textos se guardan igualmente. Los marcadores de posición necesitan sus llaves: `first_name` sin ellas se enviaría como esa palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te pregunta antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite que supere el de tu cuenta. Primero auméntalo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, nombre y empresa por línea. Puedes añadir hasta 500 de una vez. La lista muestra el paso y el estado de cada persona. **Detener** pone fin a la secuencia de una persona y **Quitar** la elimina.

La lista indica cuándo se omitió un paso porque no se cumplía la condición, por ejemplo, «Paso 1 omitido: no está conectado». No se envió nada en ese paso. Si alguien se añade sin la frase personal que necesitan sus mensajes, aparece enseguida **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya está invitada, si no se encuentra su perfil, si su perfil tiene otro nombre o si pulsas **Detener**.

Un diminutivo cuenta como el mismo nombre de pila, por ejemplo, Alex por Alexander o Bob por Robert. Sus mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en su perfil. La secuencia continúa desde donde se detuvo y no vuelve a enviar nada de lo que ya se envió.

### Una frase personal

Escribe `personal_line` entre llaves en una nota de invitación o un mensaje para personalizarlo para cada persona. Debajo de la nota, la ventana muestra cuántos caracteres quedan para esa frase.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, con cada persona. Apruebas una vez los textos que la rodean. La frase se envía tal como está escrita, sin una aprobación aparte.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, quienes necesitan una frase, y después, quién va a continuación. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe y la secuencia sigue activa. **Detener** pone fin a la secuencia para esa persona. Si alguien no tiene frase, se omite: pulsa **Escribe una línea** para que continúe. Actividad muestra lo que se envió.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación debe caber en el límite de 200 caracteres de LinkedIn junto con el resto del texto. Esto se comprueba al añadirla.

### Límites y horario de envío

Los **Límites** de la lista de Secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. También cuentan las respuestas de la Bandeja de entrada:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas, que nunca puede superar el de la cuenta.

La secuencia distribuye los envíos a lo largo de su horario de envío. Por defecto, es tu horario laboral, salvo que elijas otro. Incluso los pasos configurados para enviarse inmediatamente esperan a que les llegue el turno dentro del horario y los límites. Cada secuencia muestra cuándo está previsto el próximo envío.

En **Personas**, solo se indica «Se envía a» para la persona cuyo envío está programado a continuación. Para las siguientes aparece una estimación, redondeada a cinco minutos si es hoy o mañana, y solo al día de la semana si es más adelante. Las estimaciones pueden cambiar si las personas responden o aceptan, o si otros envíos utilizan los límites de la cuenta. No se muestra ninguna estimación para una persona que necesita una frase, espera una aceptación o tiene un turno demasiado lejano.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de lectura y edición. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea una clave de lectura y edición con el nombre de la secuencia, válida durante un año, y queda seleccionada. Cópiala enseguida: solo se muestra una vez. Guarda los cambios o vuelve a aprobar la secuencia si está activa. Las claves que hayas creado en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan, se omite a quien no lo tenga y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Al superar el límite, la respuesta indica cuándo se podrá volver a usar.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve el de una secuencia cuyos textos lo usen. Una IA conectada en Preguntar puede usar las mismas dos herramientas. Las IA conectadas con permisos de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**. Si están seleccionadas, pueden añadir personas de la misma forma.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal**, y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes ir a la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Si conectas una segunda cuenta de LinkedIn, tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Sesión cerrada en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviar un código por correo. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para confirmar que no eres un robot, complétala en el navegador de tu Machine.

## Desconectarla

- En el panel: abre **Conexiones**, abre LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer tus mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
