---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde después de que lo apruebes.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0bc5fd26d15bee23
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el horario de actividad, en el navegador de tu Machine con tu sesión iniciada. No marca nada como leído. También recibe las respuestas de las conversaciones que has archivado y las solicitudes de mensajes; el spam queda fuera.

Los archivos, las fotos, los GIF, los vídeos y los mensajes de voz aparecen debajo del mensaje en [Bandeja de entrada](inbox.md) y en las tareas. Toca un archivo adjunto para abrir la conversación en LinkedIn. Las revisiones y las IA conectadas pueden ver qué se ha adjuntado. Tu Machine no descarga los archivos adjuntos.

Los archivos muestran su nombre y tamaño cuando LinkedIn los proporciona. Las publicaciones compartidas, los perfiles y los mensajes reenviados aparecen identificados cuando LinkedIn incluye su título.

Si tu Machine recibe primero un mensaje de LinkedIn mediante las [Notificaciones de Android](android.md), puede consultar LinkedIn antes durante el horario de actividad. Hace como mucho una consulta adicional cada cinco minutos por conexión. Si el navegador está ocupado, vuelve a intentarlo al poco tiempo. En [Bandeja de entrada](inbox.md), la vista previa se sustituye por el mensaje completo.

En [Bandeja de entrada](inbox.md), **Visto** indica el último mensaje que LinkedIn dice que se ha leído. Machine solo usa las confirmaciones que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a otras personas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes era Sales Lead en Acme». La primera vez que lee los datos de alguien, solo completa su información.

El cargo se obtiene de su titular, por ejemplo, «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Busca a la persona mediante el enlace a su perfil o su nombre y empresa. Si no hay una empresa con la que comparar, basta con que el nombre completo corresponda a una sola persona de tu Graph. En su página también aparece desde cuándo tenéis conexión.

La lectura es muy lenta: una página cada vez, con minutos de diferencia, unas cuantas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan aproximadamente cuatro días. Si LinkedIn pone algún impedimento, se detiene hasta el día siguiente.

## Cambios de empleo y cumpleaños

Esta función sigue en pruebas y está desactivada. En una Machine que ejecutas tú, `linkedin_catch_up` en `config.json` la activa.

Una vez al día, también lee la página Catch up de LinkedIn: quién ha cambiado de empleo y quién cumple años. Esa información se añade a las personas que ya están en tu Graph. No incluye aniversarios laborales.

Un cambio de empleo solo crea una tarea si alguien con quien tienes trato de verdad se ha ido a otra empresa y no habéis hablado desde entonces. Incluye un borrador breve en el lugar donde sueles escribirle, y solo se envía cuando lo envías tú. Como máximo, crea una al día y dos a la semana; la mayoría de las semanas, ninguna.

El nuevo empleo se obtiene del titular de la persona, así que la tarea puede llegar hasta una semana más tarde. La primera vez que lee la página, no crea ninguna tarea.

Si LinkedIn no permite leer esa página durante tres días seguidos, deja de intentarlo. La tarjeta de LinkedIn en **Conexiones** te lo indica y muestra **Volver a activar**. Si LinkedIn te pide iniciar sesión, espera hasta que lo hagas.

Un cumpleaños cuenta para la rutina **Cumpleaños** de [Rutinas](routines.md), igual que uno de tu calendario. Nunca sustituye uno que hayas añadido tú.

## Qué puede enviar

Una respuesta en [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. Para iniciar una respuesta, pulsa **Enviar**, tanto desde Bandeja de entrada como desde una tarea. Las respuestas se envían por orden desde el navegador de tu Machine con tu sesión iniciada. Pueden reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado sin volver a enviarla.

Cuando un borrador va dirigido a un perfil, la vista previa del envío incluye un enlace al nombre de usuario público del destinatario o muestra **Perfil de LinkedIn** si se desconoce su nombre de usuario.

La bienvenida de LinkedIn que aparece más abajo sigue su propio horario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Es muy poco probable que la lectura y algún mensaje ocasional que hayas aprobado causen problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje al que responden. Pasa el cursor por encima de un mensaje o mantenlo pulsado para reaccionar desde tu cuenta de LinkedIn conectada. Pulsa **Quitar reacción** en ese mismo lugar para retirarla.

## Bienvenida de LinkedIn

El ajuste preestablecido **Dar la bienvenida a las nuevas altas** de **Secuencias de LinkedIn** da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: primero envía una solicitud de conexión con una nota, después un mensaje cuando la acepten, al cabo de 2 horas, y otro 3 días más tarde.

Usa **Dar la bienvenida a las nuevas altas** en **Secuencias de LinkedIn** para configurarlo. Si las secuencias están desactivadas, usa la bienvenida independiente:

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, abre **Bienvenida de LinkedIn** y pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, selecciona la clave que añade personas. Si no tienes una clave de lectura y edición, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de ese momento, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a las que ya has invitado, y deja de escribir a alguien si esa persona te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que lo vuelvas a aprobar. También se pausa si algo no va bien, si LinkedIn cierra la sesión de tu Machine o si te pide una comprobación de seguridad: **Bienvenida de LinkedIn** en la tarjeta te indica que tienes que intervenir y por qué. También tienes las opciones **Pausar** y **Detener**.

La clave inicia la secuencia para alguien con la herramienta `start_linkedin_welcome`, proporcionando `name` y `linkedin_url`.

## Secuencias de LinkedIn

Puedes usar secuencias de LinkedIn cuando conectas LinkedIn. Cada secuencia nueva permanece desactivada hasta que la apruebas. Si ya has configurado la bienvenida, conserva sus textos, personas y aprobación.

En la tarjeta de LinkedIn, dentro de **Conexiones**, abre **Secuencias de LinkedIn**. Cuando está cerrada, indica cuántas secuencias están activas o en pausa y cuándo será el próximo envío. Se abre automáticamente cuando una secuencia necesita que intervengas; si no, se queda como la dejaste.

Si el navegador de tu Machine está ocupado o no se puede acceder a LinkedIn, la secuencia vuelve a intentarlo automáticamente: al cabo de media hora, de dos horas y el siguiente día laborable. Solo entonces se pausa. Nunca se envía nada dos veces: si no está claro si algo se envió, no se vuelve a enviar.

### Cuando una secuencia se pausa sola

Te avisa una sola vez, con una tarea y una notificación en un día laborable: qué secuencia se ha pausado, por qué, cuántas personas están esperando y qué botón lo soluciona. Al cabo de tres días laborables, te lo recuerda una vez. La tarea se cierra sola cuando la secuencia vuelve a funcionar. La fila de LinkedIn en **Conexiones** también lo indica, por ejemplo: «2 secuencias en pausa».

- No se puede acceder a LinkedIn durante un día laborable: vuelve a intentarlo una vez al día y continúa cuando lo consigue. **Reanudar** lo intenta de inmediato.
- Has cerrado la sesión de LinkedIn: pulsa **Inicia sesión en LinkedIn**. La secuencia se reanuda automáticamente unas horas después de iniciar sesión.
- Se ha alcanzado el límite de LinkedIn: la secuencia se reanuda automáticamente al cabo de una semana. Primero, reduce a la mitad el límite diario de la cuenta. Vuelve a subirlo en **Límites**.
- LinkedIn te pide una comprobación de seguridad: pulsa **Abrir LinkedIn**, completa la comprobación y, después, pulsa **Reanudar**. La secuencia no se reanuda sin que intervengas. Todas las secuencias de esa cuenta de LinkedIn esperan, y también la lectura de cambios de empleo y cumpleaños, hasta que LinkedIn vuelva a funcionar con normalidad.
- Una secuencia que se reanuda automáticamente indica cuándo. Para mantenerla desactivada hasta que pulses **Reanudar**, ábrela con **Editar** y pulsa **Déjala en pausa**.
- **Enviar mensajes que apruebes** estaba desactivado para LinkedIn, en **Detalles**. Se activa cuando vuelvas a activar la opción.
- La cuenta de LinkedIn ya no está conectada: conecta LinkedIn y vuelve a aprobar la secuencia en **Editar**.

Las secuencias que pauses tú seguirán pausadas hasta que las reanudes.

Si solo falla repetidamente el perfil de una persona, la secuencia continúa sin ella. En **Personas**, aparece «No se pudo acceder, 2 intentos». Vuelve a añadir su enlace para intentarlo otra vez.

Pulsa **Nueva secuencia** y elige una de estas tres opciones:

- **Enviar mensajes a conexiones existentes (2 mensajes)**: un mensaje y, más adelante, un segundo.
- **Conectar o enviar un mensaje, dar las gracias cuando acepten**: un paso de **Mensaje o invitación** y un mensaje de agradecimiento durante la hora siguiente a la aceptación.
- **Dar la bienvenida a las nuevas altas**: la bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Un paso de **Mensaje o invitación** tiene un solo texto: se envía como mensaje a alguien con quien ya tienes conexión y como nota de solicitud de conexión a cualquier otra persona. Por eso, el contador que aparece debajo indica el espacio disponible para la nota. La secuencia decide qué enviar en el momento del envío: si alguien conecta contigo mientras espera, recibe el mensaje.

Un paso posterior a la aceptación se envía a continuación. Para los demás pasos, puedes elegir enviarlos a cualquiera, solo a personas con conexión o solo a personas sin conexión. También puedes elegir enviarlos de inmediato, unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y cambia el orden de los pasos.

Pon `first_name`, `name`, `company` o `personal_line` entre llaves para completar esos datos. Si se desconoce alguno de esos valores para una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Primero se guarda la secuencia. Si hay algo que impide activarla, la ventana indica qué tienes que corregir y en qué campo. Los textos se guardan igualmente. Los marcadores de posición necesitan las llaves: si no las llevan, `first_name` se enviaría como esa palabra, así que no se acepta. Si cierras la ventana con cambios sin guardar, se te preguntará antes.

Si cambias un texto o un paso, la secuencia se pausa hasta que la vuelvas a aprobar.

No se acepta un límite superior al de tu cuenta. Primero, súbelo con **Límites** en la tarjeta de LinkedIn.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o pulsa **Subir un CSV** con un enlace, un nombre y una empresa por línea. Puedes añadir hasta 500 personas cada vez. La lista muestra el paso y el estado de cada persona. **Detener** termina la secuencia de una persona; **Quitar** la elimina.

La lista indica cuándo se ha omitido un paso porque no se cumplía su condición, por ejemplo: «Paso 1 omitido: no hay conexión». No se ha enviado nada en ese paso. Si se añade a alguien que necesita una frase personal para sus mensajes y no la tiene, aparece **No hay frase personal: añade una para enviar** de inmediato.

La secuencia se detiene para una persona si te escribe, si ya la has invitado, si no se encuentra su perfil, si su perfil tiene otro nombre o si pulsas **Detener**.

Un diminutivo del nombre de pila cuenta como el mismo nombre, por ejemplo, Alex por Alexander o Bob por Robert. Los mensajes usan el nombre con el que se añadió a la persona. Si la secuencia se detiene porque el perfil tiene otro nombre, vuelve a añadirla con el nombre que aparece en su perfil. Continuará desde donde se detuvo y no se volverá a enviar nada de lo que ya se haya enviado.

### Una frase personal

Pon `personal_line` entre llaves en una nota de invitación o un mensaje para escribir algo distinto a cada persona. Debajo de la nota, la ventana muestra cuántos caracteres quedan disponibles.

Quien añade a la persona escribe la frase: tú, en un CSV con el encabezado `link,name,company,personal_line`, o una clave, para cada persona. Solo tienes que aprobar una vez los textos que la rodean. La frase se envía tal como está escrita, sin una aprobación aparte.

En **Personas** aparecen los mensajes de cada persona tal como se enviarán, con su frase en negrita: primero, los de quienes necesitan una frase, y después, los de las demás personas. Más abajo, pulsa **Mostrar mensajes**. **Editar frase** te permite cambiarla hasta que se envíe, y la secuencia sigue en marcha. **Detener** termina la secuencia para esa persona. Se omite a quien no tenga frase: pulsa **Escribe una línea** para que continúe. En Actividad puedes ver lo que se ha enviado.

La frase debe ser una sola línea de texto sin formato, de hasta 300 caracteres y sin marcadores de posición ni enlaces. En una nota de invitación, tiene que caber en el límite de 200 caracteres de LinkedIn junto con el resto del texto. Este límite se comprueba al añadir la frase.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. También cuentan las respuestas de Bandeja de entrada:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas. Nunca puede superar el límite de la cuenta.

La secuencia reparte los envíos a lo largo del horario de envío, que será tu horario laboral salvo que elijas otro. Incluso si un paso está configurado para enviarse de inmediato, esperará a que llegue su horario y haya límites disponibles. Cada secuencia muestra la hora prevista del próximo envío.

En **Personas**, solo aparece «Se envía a» para la persona a la que le toca el próximo envío. Para las demás personas aparece una hora estimada, redondeada a cinco minutos si el envío es hoy o mañana, y solo con el día de la semana si es más adelante. La hora estimada puede cambiar si las personas responden o aceptan, o si otros envíos usan los límites de la cuenta. No aparece ninguna hora estimada para las personas que necesitan una frase, esperan una aceptación o tienen un envío programado para más adelante.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de lectura y edición. En la secuencia, dentro de **Quién puede añadir personas**, pulsa **Clave nueva**. Se crea una clave de lectura y edición con el nombre de la secuencia, válida durante un año, y queda marcada. Copia la clave enseguida: solo se muestra una vez. Guarda los cambios o, si la secuencia está activa, vuelve a aprobarla. Las claves que hayas creado en **Ajustes**, **Apps** también aparecen en la misma lista. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` y `personal_line` son opcionales. Omite `personal_line` si los textos no lo usan. Si lo usan, se omite a quien no tenga ese dato y la respuesta lo indica.
- Añadir dos veces a la misma persona no cambia nada, tampoco su frase.
- Una clave puede añadir hasta 500 personas al día. Las personas que ya estén en la secuencia no cuentan. Al superar ese límite, la respuesta indica cuándo se podrá volver a añadir.

`list_linkedin_sequences` devuelve los nombres de tus secuencias, y `needs_personal_line` devuelve los nombres para una secuencia cuyos textos lo usan. Una IA conectada en Preguntar puede usar las mismas dos herramientas. Las IA conectadas con permisos de lectura y edición, como ChatGPT o Claude, también aparecen en **Quién puede añadir personas**: si las marcas, pueden añadir personas de la misma manera.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Inicia sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. La conexión se establece automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes ir a tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando se te pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión de un sitio](signed-out.md).

## Si LinkedIn te pide un código

A menudo, LinkedIn envía un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de diálogo de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para verificar que no eres un robot, complétala en el navegador de tu Machine.

## Desconectarla

- En el panel: abre **Conexiones**, selecciona LinkedIn, pulsa **Detalles** y, después, **Desconectar**. Dejará de leer los mensajes. Se conserva todo lo que ya haya importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
