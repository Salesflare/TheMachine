---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 13113164f80d026a
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando, durante el día, en el navegador de tu Machine con tu sesión iniciada. No marca nada como leído. También incluye las conversaciones archivadas y las solicitudes de mensajes, pero no el spam.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa las confirmaciones de lectura que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Si cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es director de ventas en Acme; antes era jefe de ventas en Acme».

El cargo se obtiene del titular de su perfil, por ejemplo, «Director de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Los identifica por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de Graph tenga ese nombre completo. Su página también muestra desde cuándo estáis conectados.

Lee muy despacio: una página cada vez, con varios minutos de diferencia, unas pocas docenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebas en una tarea. Las respuestas de la bandeja de entrada se envían por orden desde el navegador de tu Machine con tu sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado sin volver a enviarla.

Si un borrador está dirigido a un perfil, la vista previa del envío incluye un enlace al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

La bienvenida de LinkedIn que aparece abajo sigue su propio calendario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Es muy poco probable que leer mensajes y enviar de vez en cuando uno que hayas aprobado cause problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje al que corresponden. Usa LinkedIn para reaccionar a un mensaje. Esta conexión no puede enviar reacciones.

## Bienvenida de LinkedIn

Todavía no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: primero, una solicitud de conexión con una nota; después, un mensaje 2 horas después de que acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud con un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, selecciona la clave que añade personas. Si no tienes una clave de lectura y edición, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a las que ya has invitado. Deja de enviar mensajes a una persona si te escribe o si su perfil muestra otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que vuelvas a aprobarlo. El modo cuidadoso también lo pausa, al igual que si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad. La tarjeta indica el motivo. En ella tienes las opciones **Pausar** y **Detener**.

La clave inicia el proceso para alguien con la herramienta `start_linkedin_welcome` y le da `name` y `linkedin_url`.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona LinkedIn.
2. Selecciona **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida; luego pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una verificación para comprobar que no eres un robot, complétala en el navegador de tu Machine.

## Quitar la conexión

- En el panel: abre **Conexiones**, selecciona LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer los mensajes. Lo que ya haya importado se conservará.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión de LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
