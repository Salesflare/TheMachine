---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine, con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: da88eff9942fa35b
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando, durante el día, en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído. También recibe las respuestas en conversaciones que archivaste y las solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa las confirmaciones que LinkedIn le da durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece el marcador **Visto**.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas nuevas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes era Sales Lead en Acme».

El cargo se obtiene del titular de su perfil, por ejemplo, «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Encuentra a cada persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo tienes conexión.

Lo lee muy despacio: una página cada vez, con varios minutos entre una y otra, unas cuantas decenas de páginas al día y solo durante el día. Leer unas 3.000 conexiones lleva alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. Para responder, pulsa **Enviar**, tanto desde la bandeja de entrada como desde una tarea. Las respuestas se envían por orden desde el navegador de tu Machine, con tu sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado sin volver a enviarla.

Cuando un borrador está dirigido a un perfil, la vista previa del envío enlaza al identificador público de la persona o muestra **perfil de LinkedIn** si no se conoce.

El mensaje de bienvenida de LinkedIn que aparece más abajo sigue su propio calendario después de que apruebes los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando un mensaje que hayas aprobado tiene muy pocas probabilidades de causar problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Usa LinkedIn para reaccionar a un mensaje. Esta conexión no puede enviar reacciones.

## Mensaje de bienvenida de LinkedIn

Aún no está disponible en todas las Machines. Envía un mensaje de bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para incluir el nombre de pila de la persona. El contador de la nota calcula su longitud con un nombre de pila largo.
3. Define el límite diario de invitaciones. En **Añade personas**, selecciona la clave que añade personas. Si no tienes una clave de Read & edit, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los mensajes se envían automáticamente durante tu horario laboral. Se omite a las personas con las que ya tienes conexión o a quienes ya has invitado, y se deja de enviar a una persona si te escribe o si su perfil tiene otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pone en pausa hasta que vuelvas a aprobarlo. También se pone en pausa si tienes cuidado, si LinkedIn cierra la sesión de tu Machine o si te pide una comprobación de seguridad: la tarjeta indica el motivo. En la tarjeta encontrarás **Pausar** y **Detener**.

La clave inicia el proceso para alguien que tenga la herramienta `start_linkedin_welcome`, con su `name` y `linkedin_url`.

## Secuencias de LinkedIn

Aún no está disponible en todas las Machines. Cuando está disponible, el mensaje de bienvenida de LinkedIn de arriba pasa a ser una de tus secuencias, con sus textos, personas y aprobaciones tal como estaban. Una secuencia envía automáticamente a cada persona que añadas los pasos que aprobaste, dentro de los límites establecidos.

En la tarjeta de LinkedIn, dentro de **Conexiones**, ve a **Secuencias de LinkedIn** y pulsa **Nueva secuencia**. Elige una de estas tres opciones:

- **Enviar mensajes a contactos existentes (2 mensajes)**: un mensaje y, más adelante, otro.
- **Conectar o enviar un mensaje y dar las gracias cuando acepten**: si ya tienes conexión, se envía un mensaje; si no, se envía una solicitud de conexión con una nota y, si la aceptan, un mensaje de agradecimiento durante la hora siguiente.
- **Dar la bienvenida a nuevos registros**: el mensaje de bienvenida de LinkedIn.

Cada paso es una invitación, una solicitud de conexión con una nota opcional o un mensaje. Se envía a cualquier persona, solo a contactos o solo a quienes no sean contactos. Puede enviarse de inmediato, unos minutos, horas o días después del paso anterior, o después de que acepten. Añade, quita y cambia el orden de los pasos. Pon `first_name`, `name` o `company` entre llaves para rellenarlos. Si no se conoce uno de esos datos de una persona, se la omite y se indica el motivo en la lista.

Pulsa **Aprobar y activar**. Si cambias un texto o un paso, se pone en pausa hasta que vuelvas a aprobarlo.

En **Personas**, pulsa **Añadir personas** y pega enlaces a perfiles de LinkedIn, uno por línea, o pulsa **Subir un CSV** con un enlace, un nombre y una empresa por línea. La lista muestra el paso y el estado de cada persona. **Detener** finaliza la secuencia de una persona y **Quitar** la elimina.

La secuencia de una persona se detiene si te escribe, si ya la has invitado, si no se encuentra su perfil o si pulsas **Detener**.

### Límites y horario de envío

Los **Límites** de la lista de secuencias se aplican a toda tu cuenta de LinkedIn, en todas las secuencias. También cuentan las respuestas de la bandeja de entrada:

- Solicitudes de conexión: 20 al día, 5 por hora
- Mensajes: 50 al día, 10 por hora

Cada secuencia también tiene su propio límite diario y por hora para las personas nuevas, que nunca supera los límites de la cuenta.

Las secuencias se envían durante el horario de envío: tu horario laboral, salvo que elijas otro. Los envíos se reparten de manera uniforme para que nunca se envíen de golpe. Los pasos configurados para enviarse de inmediato también esperan a ese horario: fuera de él, aparece «Se enviará a las 09:00». Si se alcanza un límite, aparece «En espera por el límite por hora» o «En espera hasta mañana por el límite diario». No se descarta nada. Cada secuencia muestra el próximo envío previsto.

### Añadir personas con tu clave de API

Zapier, Make o tu propio script pueden añadir personas con una clave de Read & edit. Crea una en **Ajustes**, **Apps**, selecciónala en **Añadir personas con tu clave de API** dentro de la secuencia y vuelve a aprobarla. Después, envía una solicitud por persona:

- `POST` a la dirección `/mcp` de tu Machine, con el encabezado `Authorization: Bearer` y tu clave, y `Content-Type: application/json`.
- El cuerpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company"}}}`
- `name` y `company` son opcionales. Añadir a alguien dos veces no cambia nada.

`list_linkedin_sequences` devuelve los nombres de tus secuencias. Una IA conectada en Ask puede usar las mismas dos herramientas.

## Conectar LinkedIn

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

LinkedIn suele enviar un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para saber si eres un robot, complétala en el navegador de tu Machine.

## Quitar LinkedIn

- En el panel: abre **Conexiones**, selecciona LinkedIn y pulsa **Detalles** y luego **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
