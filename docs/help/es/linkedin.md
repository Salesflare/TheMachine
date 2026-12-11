---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine, con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: f8232df6843b2bc8
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando, durante tus horas de vigilia, en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído. También se incluyen los mensajes de conversaciones archivadas y las solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa las confirmaciones que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes, Sales Lead en Acme».

El cargo se obtiene del titular de su perfil, como «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Los encuentra mediante el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo tenéis conexión.

La lectura es muy lenta: una página cada vez, con varios minutos entre una y otra, unas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones llevan aproximadamente cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta desde la [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebas en una tarea. Las respuestas de la bandeja de entrada se envían por orden desde el navegador de tu Machine con tu sesión iniciada. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario cuando apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Es muy poco probable que leer mensajes y enviar de vez en cuando un mensaje que has aprobado cause problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

## Bienvenida de LinkedIn

Todavía no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Pon `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud con un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue **Añadir una clave** en **Ajustes** > **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a quienes ya has invitado, y deja de enviar mensajes a una persona cuando te escribe o su perfil muestra otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la función se pausa hasta que vuelvas a aprobarlo. También se pausa si pulsas **Pausar**, y lo mismo ocurre si LinkedIn cierra la sesión de tu Machine o solicita una comprobación de seguridad: la tarjeta indica el motivo. En la tarjeta también están **Pausar** y **Detener**.

La clave la activa para alguien que use la herramienta `start_linkedin_welcome`, con sus `name` y `linkedin_url`.

## Conéctalo

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Escríbelo en el cuadro de diálogo de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras lo escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para verificar que no eres un robot, complétala en el navegador de tu Machine.

## Desconéctalo

- En el panel: **Conexiones**, abre LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cierra la sesión en LinkedIn

En LinkedIn, abre Ajustes > Inicio de sesión y seguridad > Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
