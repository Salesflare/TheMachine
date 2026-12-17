---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0a794613ad97357f
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando durante tus horas de vigilia. No marca nada como leído. También recibe respuestas de conversaciones que archivaste y solicitudes de mensajes; el spam queda fuera.

Los archivos, las fotos, los GIF, los vídeos y los mensajes de voz aparecen debajo del mensaje en [Bandeja de entrada](inbox.md) y en las tareas. Toca un archivo adjunto para abrir la conversación en LinkedIn. Las revisiones y las IA conectadas pueden ver qué se adjuntó. Tu Machine no descarga los archivos adjuntos.

Si LinkedIn muestra el nombre y el tamaño de un archivo, tu Machine los incluye. Las publicaciones compartidas, los perfiles y los mensajes reenviados aparecen con su título cuando LinkedIn lo incluye.

Si tu Machine recibe primero un mensaje de LinkedIn mediante las [Notificaciones de Android](android.md), puede consultar LinkedIn antes durante tus horas de vigilia. Hace como máximo una consulta adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. El mensaje completo sustituye a la vista previa en la [Bandeja de entrada](inbox.md).

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa los recibos que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a otras personas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era responsable de ventas en Acme».

El cargo se obtiene de su titular, por ejemplo, «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a la persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo tenéis conexión.

La lectura es muy lenta: una página cada vez, con varios minutos entre una y otra, unas pocas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones llevan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Puede enviar una respuesta desde la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta empieza cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y las respuestas se envían en orden desde el navegador de tu Machine con tu sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes antiguos. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió, sin volver a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si se desconoce ese nombre.

La bienvenida de LinkedIn que aparece más abajo sigue su propio horario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar algún mensaje que hayas aprobado es muy poco probable que cause problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Vuelve a elegir el mismo emoji para quitar la reacción.

## Bienvenida de LinkedIn

El ajuste predefinido **Dar la bienvenida a las nuevas altas** de **Secuencias de LinkedIn** da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

Usa **Dar la bienvenida a las nuevas altas** en **Secuencias de LinkedIn** para configurarlo. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue los pasos de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los mensajes se envían automáticamente durante tu horario laboral. Se salta a las personas con las que ya tienes conexión o a las que ya has invitado, y deja de enviar a una persona si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. También se pausa si la detienes, si LinkedIn cierra la sesión de tu Machine o si pide una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que tienes que intervenir y explica por qué. También tienes las opciones **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, proporcionándole `name` y `linkedin_url`.

## Secuencias de LinkedIn

Las secuencias de LinkedIn están disponibles cuando conectas LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebes. Si ya configuraste la bienvenida, conserva sus textos, personas y aprobación.

En la tarjeta de LinkedIn de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o pausadas y cuándo se enviará el próximo mensaje. Se abre automáticamente cuando una secuencia necesita que intervengas; si no, se queda como la dejaste.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y otro más adelante.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora posterior a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un solo texto: se envía como mensaje a alguien con quien tienes conexión y como nota de la solicitud de conexión a cualquier otra persona, por lo que el contador debajo indica el espacio disponible para la nota. Se decide al enviarlo: si alguien conecta contigo mientras espera, recibe el mensaje.

Un paso que se envía después de que acepten va justo después de esa aceptación. Los demás pasos pueden enviarse a cualquier persona, solo a quienes tengan conexión o solo a quienes no la tengan. Puedes configurarlos para que se envíen de inmediato, unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y reordena los pasos.

Escribe `first_name`, `name`, `company` o `personal_line` entre llaves para rellenar esos datos. Si no se conoce uno de los datos de una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué tienes que corregir y en qué campo. Los textos quedan guardados. Los marcadores de posición necesitan las llaves: `first_name` sin ellas se enviaría como una palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te pedirá confirmación.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite superior al de tu cuenta. Auméntalo primero con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas cada vez. La lista muestra el paso y el estado de cada persona. **Detener** termina la secuencia de una persona; **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía su condición, por ejemplo: «Se ha omitido el paso 1: no hay conexión». No se ha enviado nada en ese paso. Si se añade a alguien que necesita una frase personal para sus mensajes, aparece enseguida **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya tiene una invitación, si no se encuentra su perfil, si el perfil tiene otro nombre o si pulsas **Detener**.

Un diminutivo cuenta como el mismo nombre de pila, por ejemplo, Alex por Alexander o Bob por Robert. En sus mensajes se usa el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en su perfil. Continuará desde donde se detuvo y no se volverá a enviar nada de lo que ya se haya enviado.

### Una frase personal

Escribe `personal_line` entre llaves en una nota de invitación o un mensaje para que cada persona reciba una frase distinta. Debajo de la nota, la ventana muestra cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, junto con cada persona. Apruebas una vez los textos que la rodean. La frase se envía tal como está escrita, sin necesidad de aprobarla por separado.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita. Primero aparece quien necesita una frase y, después, quién va a recibir el siguiente mensaje. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** la cambia hasta que se envíe, y la secuencia sigue activa. **Detener** termina la secuencia para esa persona. Si alguien no tiene una frase, se omite: pulsa **Escribe una línea** para que continúe. En Actividad puedes ver qué se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación, la frase y el resto del texto deben caber en los 200 caracteres que permite LinkedIn. Esto se comprueba al añadirla.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de la Bandeja de entrada también cuentan:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora de personas nuevas, que nunca puede superar el de la cuenta.

La secuencia distribuye los envíos a lo largo del horario de envío que elijas, que por defecto es tu horario laboral. Incluso un paso configurado para enviarse de inmediato espera a que empiecen sus horas de envío y a que haya margen dentro de los límites. Cada secuencia muestra la hora prevista del próximo envío.

En **Personas**, solo la persona programada para recibir el siguiente mensaje muestra «Se envía a». Para las demás personas se muestra una hora aproximada: se redondea a cinco minutos si es hoy o mañana, y solo se indica el día de la semana si falta más tiempo. Las estimaciones pueden cambiar cuando las personas responden o aceptan, o cuando otros envíos consumen los límites de la cuenta. No se muestra ninguna estimación para quienes necesitan una frase, esperan una aceptación o tienen un envío previsto para más adelante.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de lectura y edición. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea y se marca una clave de lectura y edición con el nombre de la secuencia, válida durante un año. Cópiala enseguida: solo se muestra una vez. Guarda los cambios o vuelve a aprobar la secuencia si está activa. Las claves que hayas creado en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan y alguien no tiene ese dato, se omite y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Si superas el límite, la respuesta indica cuándo podrás volver a añadir personas.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve el nombre de una secuencia cuyos textos lo usen. Una IA conectada en Ask puede usar las mismas dos herramientas. Las IA conectadas con acceso de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**. Si están marcadas, pueden añadir personas de la misma manera.

## Conectarla

1. En el panel, abre **Conexiones**, después **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Si conectas una segunda cuenta de LinkedIn, tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

LinkedIn suele enviar un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al inicio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para detectar robots, complétala en el navegador de tu Machine.

## Desconectarla

- En el panel: abre **Conexiones**, abre LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer los mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Cerrar la sesión de Machine en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
