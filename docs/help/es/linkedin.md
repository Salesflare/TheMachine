---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador propio de tu Machine, con la sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 53b043f7998fb2b5
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando, durante tus horas de actividad, en el navegador propio de tu Machine, con tu sesión iniciada. No marca nada como leído. También llegan los mensajes de conversaciones que archivaste y las solicitudes de mensajes. El spam queda fuera.

En [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa los recibos que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte un recibo, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus contactos de LinkedIn que ya están en Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas nuevas. Si cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora, director de ventas en Acme; antes, responsable de ventas en Acme».

El cargo se obtiene del titular del perfil, como «Director de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Encuentra a cada persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de Graph tenga ese nombre completo. Su página también indica desde cuándo tenéis conexión.

Lee los datos muy despacio: una página cada vez, con varios minutos entre una y otra, unas decenas de páginas al día y solo durante el día. Unas 3.000 conexiones tardan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta desde [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebas en una tarea. Las respuestas de Bandeja de entrada se envían por orden desde el navegador de tu Machine con la sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado, pero no la vuelve a enviar.

Si un borrador va dirigido a un perfil, la vista previa del envío enlaza al identificador público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

El mensaje de bienvenida de LinkedIn que aparece más abajo sigue su propio horario después de que apruebes los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando uno que hayas aprobado difícilmente causará problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

## Mensaje de bienvenida de LinkedIn

Aún no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: una solicitud de conexión con una nota, un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Añade `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de la persona. El contador de la nota calcula su longitud con un nombre largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue las indicaciones de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a quienes ya has invitado, y deja de enviar mensajes a alguien si te escribe o su perfil muestra otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la función se pausa hasta que vuelvas a aprobarlo. El modo cuidadoso también la pausa, igual que si LinkedIn cierra la sesión de tu Machine o solicita una comprobación de seguridad. La tarjeta explica el motivo. En ella tienes las opciones **Pausar** y **Detener**.

La clave la activa para alguien que usa la herramienta `start_linkedin_welcome`, con sus `name` y `linkedin_url`.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conecta automáticamente cuando hayas iniciado sesión.

En una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Introdúcelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no ocurre nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para robots, complétala en el navegador de tu Machine.

## Quitarla

- En el panel: abre **Conexiones**, abre LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión desde LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
