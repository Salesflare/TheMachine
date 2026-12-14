---
title: LinkedIn
area: connections
summary: Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 4b79ce58bc211945
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando durante tus horas de vigilia. No marca nada como leído. También recibe respuestas en conversaciones que has archivado y solicitudes de mensajes; el spam queda fuera.

En la [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa las confirmaciones que LinkedIn le proporciona durante la sincronización habitual. Si LinkedIn no comparte una confirmación, no aparece el marcador **Visto**.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus conexiones de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a nadie. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es Head of Sales en Acme; antes, Sales Lead en Acme».

El cargo se obtiene del titular de su perfil, como «Head of Sales en Acme» o «VP Sales and Strategy», nunca de un eslogan. Encuentra a la persona por el enlace a su perfil, o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. Su página también muestra desde cuándo estáis conectados.

Lee muy despacio: una página cada vez, con minutos de intervalo y unas pocas decenas de páginas al día, solo durante el día. Unas 3.000 conexiones llevan alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en la [Bandeja de entrada](inbox.md) o un mensaje que apruebes en una tarea. La respuesta se envía cuando pulsas **Enviar**, tanto desde la Bandeja de entrada como desde una tarea, y las respuestas se envían en orden desde el navegador de tu Machine, con la sesión iniciada. Puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado, sin volver a enviarla.

Si un borrador va dirigido a un perfil, la vista previa del envío enlaza al nombre público del destinatario o muestra **perfil de LinkedIn** si no se conoce.

La bienvenida de LinkedIn que aparece más abajo sigue su propio calendario cuando apruebas los textos.

LinkedIn no ofrece una forma oficial de hacer esto. Leer y enviar de vez en cuando un mensaje que has aprobado tiene muy pocas probabilidades de causar problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

Las reacciones aparecen en el mensaje correspondiente. Usa LinkedIn para reaccionar a un mensaje. Esta conexión no puede enviar reacciones.

## Bienvenida de LinkedIn

Aún no está disponible en todas las Machine. Da la bienvenida a las personas que añade una de tus conexiones, como un proceso de registro en Zapier: primero, una solicitud de conexión con una nota; luego, un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud con un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, selecciona la clave que añade personas. Si no tienes una clave de lectura y edición, sigue los pasos de **Añadir una clave** en **Ajustes**, **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los enviará automáticamente durante tu horario laboral. Omitirá a las personas con las que ya tienes conexión o a las que ya has invitado, y dejará de enviar mensajes a alguien cuando te escriba o su perfil tenga otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, la función se pausa hasta que vuelvas a aprobarlo. El modo prudente también la pausa, al igual que si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad: la tarjeta indica el motivo. En la tarjeta están **Pausar** y **Detener**.

La clave inicia la función para alguien con la herramienta `start_linkedin_welcome` y le proporciona su `name` y `linkedin_url`.

## Conectar

1. En el panel, abre **Conexiones**, luego **Chat** y selecciona LinkedIn.
2. Selecciona **Trabajo** (con su empresa) o **Personal** y pulsa **Conectar**.
3. Pulsa **Iniciar sesión** en LinkedIn e inicia sesión en el navegador de tu Machine. Se conectará automáticamente cuando hayas iniciado sesión.

En una Machine alojada, también puedes usar tu página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

A menudo, LinkedIn envía un código por correo la primera vez que tu Machine inicia sesión. Escríbelo en el cuadro de inicio de sesión, dentro de **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al inicio o no ocurre nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para detectar robots, complétala en el navegador de tu Machine.

## Quitar la conexión

- En el panel: abre **Conexiones**, selecciona LinkedIn, pulsa **Detalles** y luego **Desconectar**. Dejará de leer los mensajes. Se conservará lo que ya haya importado.
- En una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
