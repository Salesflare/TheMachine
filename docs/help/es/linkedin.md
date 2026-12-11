---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: ada624dcd6942f0d
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando mientras estás despierto. No marca nada como leído. También llegan las solicitudes de mensajes y los mensajes de conversaciones archivadas. El spam queda fuera.

En [Bandeja de entrada](inbox.md), **Visto** marca el último mensaje que LinkedIn indica como leído. The Machine solo usa los avisos de lectura que LinkedIn le da durante la sincronización habitual. Si LinkedIn no comparte un aviso, no aparece el indicador **Visto**.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade personas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era jefe de ventas en Acme».

El cargo se obtiene del titular, como «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a cada persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que solo una persona de tu Graph tenga ese nombre completo. Su página también muestra desde cuándo sois contactos.

Lee los datos muy despacio: una página cada vez, con varios minutos entre una y otra, unas decenas de páginas al día y solo durante el día. Leer unos 3,000 contactos lleva alrededor de cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Puede enviar una respuesta desde [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebes en una tarea. Las respuestas de Bandeja de entrada se envían por orden desde el navegador de tu Machine con tu sesión iniciada. Para responder, puede reutilizar una pestaña en segundo plano mientras tu Machine lee mensajes anteriores. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se envió sin volver a enviarla.

El mensaje de bienvenida de LinkedIn que aparece abajo sigue su propio calendario cuando apruebas los textos.

LinkedIn no ofrece una forma oficial de hacer esto. Es muy poco probable que leer mensajes y enviar de vez en cuando uno que hayas aprobado cause problemas; los envíos masivos o automatizados pueden hacer que bloqueen una cuenta.

## Mensaje de bienvenida de LinkedIn

Aún no está disponible en todas las Machine. Da la bienvenida a las personas que añade una de tus conexiones, como un paso de registro en Zapier: primero, una solicitud de conexión con una nota; después, un mensaje 2 horas tras la aceptación y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe `first_name` entre llaves en cualquiera de los tres campos para insertar el nombre de pila de la persona. El contador de la nota calcula su longitud suponiendo un nombre de pila largo.
3. Establece el límite diario de invitaciones. En **Añade personas**, elige la clave que añade personas. Si no tienes una clave de lectura y edición, sigue **Añadir una clave** en **Ajustes** > **Apps**.
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a quienes ya hayas invitado, y deja de enviar mensajes a una persona si te escribe o si su perfil tiene otro nombre. Cada invitación y cada mensaje aparecen en Actividad.

Si cambias un texto, la función se pausa hasta que vuelvas a aprobarlo. El modo prudente también la pausa, al igual que si LinkedIn cierra la sesión de tu Machine o solicita una comprobación de seguridad. La tarjeta indica el motivo. En ella tienes las opciones **Pausar** y **Detener**.

La clave inicia la función para alguien que tenga la herramienta `start_linkedin_welcome` y le da `name` y `linkedin_url`.

## Conectarlo

1. En el panel, abre **Conexiones**, después **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal**, y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. La conexión se establece automáticamente cuando entras.

Si tienes una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn e inicia sesión cuando te lo pida. Después, pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Si añades una segunda cuenta de LinkedIn, tendrá su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Escríbelo en el cuadro de inicio de sesión, en **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al inicio o no ocurre nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para verificar que no eres un robot, complétala en el navegador de tu Machine.

## Quitar la conexión

- En el panel: abre **Conexiones**, selecciona LinkedIn y ve a **Detalles**. Después, pulsa **Desconectar**. Dejará de leer mensajes. Lo que ya haya importado se conservará.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión desde LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
