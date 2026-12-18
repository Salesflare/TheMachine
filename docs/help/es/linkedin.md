---
title: LinkedIn
area: connections
summary: Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: dcd941fe557c4f75
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando mientras estás despierto. No marca nada como leído. También recibe los mensajes de conversaciones que archivaste y las solicitudes de mensajes. El spam queda fuera.

Los archivos, las fotos, los GIF, los vídeos y los mensajes de voz aparecen debajo del mensaje en [Bandeja de entrada](inbox.md) y en las tareas. Toca un archivo adjunto para abrir la conversación en LinkedIn. Las revisiones y las IA conectadas pueden ver qué se adjuntó. Tu Machine no descarga los archivos adjuntos.

Si LinkedIn proporciona el nombre y el tamaño de los archivos, se muestran. Las publicaciones compartidas, los perfiles y los mensajes reenviados aparecen identificados con su título cuando LinkedIn lo incluye.

Si tu Machine recibe primero un mensaje de LinkedIn mediante las [Notificaciones de Android](android.md), puede consultar LinkedIn antes mientras estás despierto. Hace como máximo una consulta adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. El mensaje completo sustituye a la vista previa en [Bandeja de entrada](inbox.md).

En [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. Machine solo usa los recibos que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es director de ventas en Acme; antes era responsable de ventas en Acme».

El cargo se obtiene del titular de su perfil, como «Director de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a la persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo estáis conectados.

La lectura es muy lenta: una página cada vez, con varios minutos entre una y otra, unas pocas decenas de páginas al día y solo durante el día. Leer unas 3.000 conexiones lleva alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta se envía cuando pulsas **Enviar**, tanto desde Bandeja de entrada como desde una tarea, y se envían en orden desde el navegador de tu Machine, con la sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes antiguos. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Cuando un borrador está dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

La bienvenida de LinkedIn que aparece más abajo sigue su propio horario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar de vez en cuando un mensaje que hayas aprobado tiene muy pocas probabilidades de causar problemas; los envíos masivos o automatizados pueden hacer que bloqueen la cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor por un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Vuelve a elegir el emoji para quitarlo.

## Bienvenida de LinkedIn

El ajuste **Dar la bienvenida a las nuevas altas** de **Secuencias de LinkedIn** da la bienvenida a las personas que añade una de tus conexiones, como un paso de alta en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que acepten y otro 3 días más tarde.

Usa **Dar la bienvenida a las nuevas altas** en **Secuencias de LinkedIn** para configurarlo. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn, en **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Define el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, se envían automáticamente durante tu horario laboral. Se omite a las personas con las que ya estás conectado o a las que ya invitaste, y se detiene para alguien si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. También se pausa si la pausas manualmente, si LinkedIn cierra la sesión de tu Machine o si pide una comprobación de seguridad. En ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que necesita que intervengas y explica el motivo. También tienes las opciones **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, y proporciona su `name` y `linkedin_url`.

## Secuencias de LinkedIn

Las secuencias de LinkedIn están disponibles cuando conectas LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebes. Si ya configuraste la bienvenida, conserva sus textos, personas y aprobación.

En la tarjeta de LinkedIn, en **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o pausadas y cuándo se enviará el siguiente mensaje. Se abre automáticamente cuando una secuencia necesita que intervengas. Si no, se queda como la dejaste.

Si el navegador de tu Machine está ocupado o se está reiniciando, la secuencia espera y vuelve a intentarlo automáticamente. Solo se pausa cuando tienes que intervenir: ábrela con **Editar** para ver el motivo y pulsa **Reanudar** cuando lo hayas solucionado.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y otro más tarde.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora siguiente a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un solo texto: se envía como mensaje a las personas con las que ya estás conectado y como nota de solicitud de conexión a las demás. Por eso, el contador que aparece debajo indica el espacio disponible para la nota. La decisión se toma al enviar: si alguien se conecta contigo mientras espera, recibe el mensaje.

Un paso posterior a la aceptación se envía justo después. Los demás pasos se envían a cualquiera, solo a personas con las que ya estés conectado o solo a personas con las que no lo estés. Pueden enviarse de inmediato o minutos, horas o días después del paso anterior o de la aceptación. Añade, quita y cambia el orden de los pasos.

Escribe `first_name`, `name`, `company` o `personal_line` entre llaves para rellenarlos. Si no se conoce el valor de alguno de ellos, se omite a esa persona y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué debes corregir y en qué campo. Los textos se guardan de todos modos. Los marcadores de posición necesitan las llaves: si se enviara `first_name` sin ellas, aparecería esa palabra tal cual, por lo que no se acepta. Si cierras la ventana con cambios sin guardar, se te preguntará antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite superior al de tu cuenta. Primero, auméntalo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas a la vez. La lista muestra el paso y el estado de cada persona. **Detener** termina la secuencia para una persona y **Quitar** la elimina.

La lista indica cuándo se omitió un paso porque no se cumplía la condición, por ejemplo: «Se omitió el paso 1: no está conectado». No se envió nada en ese paso. Si alguien se añade sin la frase personal que necesitan sus mensajes, aparece enseguida **No hay frase personal: añade una para enviar**.

La secuencia para una persona cuando te escribe, cuando ya tiene una invitación, cuando no se encuentra su perfil, cuando su perfil tiene otro nombre o cuando pulsas **Detener**.

Una forma abreviada del nombre de pila cuenta como el mismo nombre, como Alex para Alexander o Bob para Robert. Los mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en su perfil. Continúa desde donde se detuvo y no vuelve a enviar nada de lo que ya se envió.

### Una frase personal

Escribe `personal_line` entre llaves en una nota de invitación o un mensaje para personalizarlo para cada persona. Debajo de la nota, la ventana muestra cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, con cada persona. Solo tienes que aprobar una vez los textos que la rodean. La frase se envía tal como está escrita, sin una aprobación aparte.

**Personas** muestra los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, quienes necesitan una frase y, después, las siguientes personas. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envía, y la secuencia sigue activa. **Detener** termina la secuencia para esa persona. Si alguien no tiene una frase, se omite. Pulsa **Escribe una línea** para que continúe. Actividad muestra lo que se envió.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación, la frase y el resto del texto deben caber en los 200 caracteres que permite LinkedIn. Esto se comprueba al añadirla.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de Bandeja de entrada también cuentan:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora de personas nuevas, que nunca puede superar el de la cuenta.

La secuencia reparte los envíos a lo largo de su horario de envío, tu horario laboral salvo que elijas otro. Incluso un paso configurado para enviarse de inmediato espera a que llegue su horario y haya límites disponibles. Cada secuencia muestra cuándo está previsto el siguiente envío.

En **Personas**, solo se muestra «Se envía a» para la persona a la que le toca enviar el siguiente mensaje. Para las siguientes personas se muestra una estimación, redondeada a cinco minutos si es hoy o mañana, y solo al día de la semana si falta más tiempo. Las estimaciones pueden cambiar si alguien responde o acepta, o si otros envíos consumen los límites de la cuenta. No hay estimación para quien necesite una frase, esté esperando una aceptación o tenga una fecha demasiado lejana.

### Añadir personas con tu clave de API

Zapier, Make o un script propio pueden añadir personas con una clave de lectura y edición. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea una clave de lectura y edición con el nombre de la secuencia, válida durante un año y marcada en la lista. Copia la clave enseguida: solo se muestra una vez. Guarda la secuencia o vuelve a aprobarla si está activa. Las claves que hayas creado en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan y alguien no tiene ese valor, se omite y la respuesta lo indica.
- Si añades a alguien dos veces, no cambia nada, ni siquiera su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Al superar el límite, la respuesta indica cuándo podrás volver a añadir personas.

`list_linkedin_sequences` devuelve los nombres de tus secuencias y `needs_personal_line` devuelve el de una secuencia cuyos textos lo usen. Una IA conectada en Preguntar puede usar las mismas dos herramientas. Las IA conectadas con acceso de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**. Si están marcadas, pueden añadir personas del mismo modo.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con el nombre de la empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando se te pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviar un código por correo. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para confirmar que no eres un robot, complétala en el navegador de tu Machine.

## Desconectarlo

- En el panel: abre **Conexiones**, selecciona LinkedIn, **Detalles** y luego **Desconectar**. Dejará de leer tus mensajes. Lo que ya haya recibido se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión, y cierra la sesión del navegador de tu Machine.
