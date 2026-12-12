---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 85753d5501fe6ba0
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el día, en el navegador de tu Machine con sesión iniciada como tú. No marca nada como leído. También recibe respuestas en conversaciones que archivaste y solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa los comprobantes que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un comprobante, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas. Si cambia el cargo o la empresa de alguien, lo verás en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes era Sales Lead en Acme».

El cargo se obtiene de su titular, por ejemplo, «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Busca a cada persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo tienes conexión con esa persona.

Lee muy despacio: una página cada vez, con varios minutos entre una y otra, unas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan aproximadamente cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebas en una tarea. Las respuestas de la Bandeja de entrada se envían en orden desde el navegador de tu Machine con sesión iniciada. Mientras tu Machine lee mensajes antiguos, las respuestas pueden reutilizar una pestaña en segundo plano. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

Si un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre de usuario público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

El mensaje de bienvenida de LinkedIn que aparece abajo sigue su propio calendario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando uno que hayas aprobado tiene muy pocas probabilidades de causar problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

Usa LinkedIn para reaccionar a un mensaje. Esta conexión no puede enviar reacciones.

## Mensaje de bienvenida de LinkedIn

Todavía no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un proceso de bienvenida en Zapier: primero, una solicitud de conexión con una nota; luego, un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para incluir el nombre de pila de la persona. El contador de la nota calcula su longitud teniendo en cuenta un nombre de pila largo.
3. Define el límite diario de invitaciones. En **Añade personas**, selecciona la clave que añade personas. Si no tienes una clave de lectura y edición, sigue los pasos de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los mensajes se envían automáticamente durante tu horario laboral. Se omite a las personas con las que ya tienes conexión o a las que ya has invitado, y se deja de enviar mensajes a una persona si te escribe o si su perfil muestra otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que vuelvas a aprobarlo. También se pausa si activas el modo Cuidadoso, si LinkedIn cierra la sesión de tu Machine o si solicita una comprobación de seguridad. La tarjeta indica el motivo. En ella están **Pausar** y **Detener**.

La clave lo inicia para alguien con la herramienta `start_linkedin_welcome` y le asigna `name` y `linkedin_url`.

## Conectar LinkedIn

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona LinkedIn.
2. Selecciona **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conecta automáticamente cuando hayas iniciado sesión.

En una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Introdúcelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no ocurre nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para confirmar que no eres un robot, complétala en el navegador de tu Machine.

## Quitar LinkedIn

- En el panel: abre **Conexiones**, selecciona LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión de LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
