---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 3584d889370abf25
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando durante el día en el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído. También recibe respuestas en conversaciones que archivaste y solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa las confirmaciones que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte ninguna confirmación, no aparece la marca **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era jefe de ventas en Acme».

El cargo se obtiene de su titular, por ejemplo, «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Los identifica por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. En su página también se muestra desde cuándo tienes conexión.

Lee los datos muy despacio: una página cada vez, con varios minutos de intervalo, unas decenas de páginas al día y solo durante el día. Unos 3.000 contactos tardan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebas en una tarea. Las respuestas de la Bandeja de entrada se envían por orden desde el navegador de tu Machine con la sesión iniciada. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado sin volver a enviarla.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario una vez que apruebas los textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer y enviar algún mensaje ocasional que hayas aprobado tiene muy pocas probabilidades de causar problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

## Bienvenida de LinkedIn

Aún no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un proceso de registro en Zapier: una solicitud de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe first_name entre llaves donde quieras que aparezca el nombre de pila. El resto no cambia.
3. Elige cuántas invitaciones enviar al día y la clave para añadir personas (**Ajustes**, **Apps**, **Añadir una clave**, con permiso de lectura y edición).
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a las que ya has invitado, y deja de escribirle a alguien si te escribe o si su perfil muestra otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que vuelvas a aprobarlo. Careful también la pausa. LinkedIn también la pausa si cierra la sesión de tu Machine o solicita una comprobación de seguridad: la tarjeta indica el motivo. En la tarjeta están **Pausar** y **Detener**.

La clave la inicia para alguien con la herramienta `start_linkedin_welcome`, proporcionándole `name` y `linkedin_url`.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conecta automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida; luego pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

LinkedIn suele enviarte un código por correo la primera vez que tu Machine inicia sesión. Introdúcelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para confirmar que no eres un robot, complétala en el navegador de tu Machine.

## Quitarla

- En el panel: abre **Conexiones**, selecciona LinkedIn y pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Se conservará lo que ya haya importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar su sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
