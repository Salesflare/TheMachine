---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 9900d0d2cebeedc5
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el día, en el navegador de tu Machine con tu sesión iniciada. No marca nada como leído. También recibe respuestas en conversaciones archivadas y solicitudes de mensajes; el spam queda fuera.

Los archivos, las fotos, los GIF, los vídeos y los mensajes de voz aparecen debajo del mensaje en [Bandeja de entrada](inbox.md) y en las tareas. Toca un archivo adjunto para abrir la conversación en LinkedIn. Las revisiones y las IA conectadas pueden ver qué se ha adjuntado. Tu Machine no descarga los archivos adjuntos.

Si LinkedIn proporciona el nombre y el tamaño de los archivos, se muestran. Las publicaciones compartidas, los perfiles y los mensajes reenviados aparecen con una etiqueta cuando LinkedIn incluye su título.

Si tu Machine recibe primero un mensaje de LinkedIn a través de las [Notificaciones de Android](android.md), puede comprobar LinkedIn antes durante el día. Hace como máximo una comprobación adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. El mensaje completo sustituye a la vista previa en [Bandeja de entrada](inbox.md).

En [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. Machine solo usa los recibos que LinkedIn proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de contactos. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme, antes Sales Lead en Acme».

El cargo se obtiene del titular del perfil, como «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Encuentra a la persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa para comparar, basta con que su nombre completo lo tenga una sola persona de tu Graph. Su página también indica desde cuándo tenéis conexión.

La lectura es muy lenta: una página cada vez, con varios minutos entre una y otra, unas pocas docenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan aproximadamente cuatro días. Si LinkedIn se opone, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta empieza cuando pulsas **Enviar**, tanto desde Bandeja de entrada como desde una tarea, y se envía por orden desde el navegador de tu Machine con tu sesión iniciada. Las respuestas pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado sin volver a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce su nombre.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario cuando apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar de vez en cuando un mensaje que hayas aprobado tiene muy pocas probabilidades de causar problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Pasa el cursor sobre un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Vuelve a elegir el emoji para quitarlo.

## Bienvenida de LinkedIn

El ajuste preestablecido **Dar la bienvenida a las nuevas altas** de **Secuencias de LinkedIn** da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

Usa **Dar la bienvenida a las nuevas altas** en **Secuencias de LinkedIn** para configurarlo. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de Read & edit, sigue los pasos de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a quienes ya has invitado, y deja de enviar a una persona si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la secuencia se pausa hasta que vuelvas a aprobarla. También se pausa si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad: en ese caso, **Bienvenida de LinkedIn** en la tarjeta indica que necesita que intervengas y explica el motivo. También puedes **Pausar** o **Detener** la secuencia.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, y le proporciona `name` y `linkedin_url`.

## Secuencias de LinkedIn

Las secuencias de LinkedIn están disponibles cuando conectas LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebes. Si ya has configurado la bienvenida, conserva sus textos, personas y aprobación.

En la tarjeta de LinkedIn, dentro de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o pausadas y cuándo se enviará el próximo mensaje. Se abre automáticamente cuando una secuencia necesita que intervengas; de lo contrario, se queda como la dejaste.

Si el navegador de tu Machine está ocupado o se está reiniciando, una secuencia espera y vuelve a intentarlo automáticamente. Solo se pausa cuando tienes que intervenir: ábrela con **Editar** para ver el motivo y pulsa **Reanudar** cuando lo hayas solucionado.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y otro más tarde.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora siguiente a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un único texto: se envía como mensaje a alguien con quien tienes conexión y como nota de solicitud de conexión a cualquier otra persona. Por eso, el contador de debajo indica cuánto espacio queda para la nota. La decisión se toma en el momento del envío: si alguien conecta contigo mientras espera, recibirá el mensaje.

Un paso posterior a la aceptación se envía justo después de que la persona acepte. Los demás pasos se envían a cualquiera, solo a personas con conexión o solo a personas sin conexión, de inmediato o unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y reordena los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para rellenarlos. Si no se conoce uno de esos datos de una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si algo impide activarla, la ventana indica qué tienes que corregir y en qué campo. Los textos se quedan guardados. Los marcadores de posición necesitan las llaves: `first_name` sin ellas se enviaría como esa palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te pedirá confirmación.

Si cambias un texto o un paso, la secuencia se pausa hasta que vuelvas a aprobarla.

No se acepta un límite superior al de tu cuenta. Primero, súbelo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega los enlaces a perfiles de LinkedIn, uno por línea, o **Subir un CSV** con un enlace, nombre y empresa por línea. Puedes añadir hasta 500 de una vez. La lista muestra el paso y el estado de cada persona. **Detener** finaliza la secuencia de una persona y **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía su condición, por ejemplo, «Paso 1 omitido: no hay conexión». No se ha enviado nada en ese paso. Si una persona añadida necesita una frase personal para sus mensajes y no la tiene, aparece de inmediato **No hay frase personal: añade una para enviar**.

La secuencia de una persona se detiene si te escribe, si ya la has invitado, si no se encuentra su perfil, si su perfil tiene otro nombre o si pulsas **Detener**.

Un diminutivo cuenta como el mismo nombre, por ejemplo, Alex para Alexander o Bob para Robert. Los mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detuvo porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en el perfil. Continuará desde donde se detuvo y no se volverá a enviar nada de lo que ya se haya enviado.

### Una frase personal

Pon `personal_line` entre llaves en una nota de invitación o un mensaje para enviar un texto distinto a cada persona. Debajo de la nota, la ventana indica cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, junto con cada persona. Solo tienes que aprobar una vez los textos que la rodean. La frase se envía tal cual, sin una aprobación aparte.

En **Personas** se muestran los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero aparece quien necesita una frase y después, quien va a continuación. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** permite cambiarla hasta que se envíe, y la secuencia sigue activa. **Detener** finaliza la secuencia para esa persona. Si alguien no tiene una frase, se omite: pulsa **Escribe una línea** para que pueda continuar. Actividad muestra lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres, sin marcadores de posición ni enlaces. En una nota de invitación, debe caber dentro del límite de 200 caracteres de LinkedIn junto con el resto del texto. Esto se comprueba al añadirla.

### Límites y horario de envío

**Límites** en la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. Las respuestas de Bandeja de entrada también cuentan:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas, que nunca puede superar el de la cuenta.

La secuencia reparte los envíos a lo largo de su horario de envío, que es tu horario laboral salvo que elijas otro. Incluso un paso configurado para enviarse de inmediato espera hasta que llegue su horario y haya límites disponibles. Cada secuencia muestra la hora prevista del próximo envío.

En **Personas**, solo la persona que tiene previsto ir a continuación muestra «Se envía a las». Para las personas posteriores se muestra una hora aproximada, redondeada a cinco minutos para hoy o mañana, y solo el día de la semana para fechas posteriores. Las estimaciones pueden cambiar si las personas responden o aceptan, o si otros envíos usan los límites de la cuenta. No se muestra ninguna estimación para quien necesita una frase, está esperando que acepten o tiene el envío programado para más adelante.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de Read & edit. En la secuencia, en **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea una clave de Read & edit con el nombre de la secuencia y una duración de un año, y se marca. Copia la clave enseguida: solo se muestra una vez. Guarda la secuencia o vuelve a aprobarla si está activa. Las claves creadas en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan, se omite a quien no tenga ese dato y la respuesta lo indica.
- Añadir a alguien dos veces no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya están en la secuencia no cuentan. Al superar ese límite, la respuesta indica cuándo podrás volver a añadir personas.

`list_linkedin_sequences` proporciona los nombres de tus secuencias y `needs_personal_line` indica cuáles usan esa opción. Una IA conectada en Ask puede usar las mismas dos herramientas. Las IA conectadas con Read & edit, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**: si están marcadas, pueden añadir personas de la misma forma.

## Conectar LinkedIn

1. En el panel, abre **Conexiones**, después **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes ir a la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando se te pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde el terminal.

Si conectas una segunda cuenta de LinkedIn, tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión de un sitio](signed-out.md).

## Si LinkedIn te pide un código

A menudo, LinkedIn envía un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de diálogo de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no ocurre nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para detectar robots, complétala en el navegador de tu Machine.

## Desconectar LinkedIn

- En el panel: abre **Conexiones**, LinkedIn, **Detalles** y después **Desconectar**. Dejará de leer los mensajes. Se conserva lo que ya haya importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión de LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
