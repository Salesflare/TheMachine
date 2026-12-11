---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos desde el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: fadbdf30eeb5ae97
---
## Qué lee

Tus mensajes de LinkedIn. Los lee de vez en cuando, durante el día, desde el navegador de tu Machine, con tu sesión iniciada. No marca nada como leído. También recibe respuestas en conversaciones que has archivado y solicitudes de mensajes. El spam queda fuera.

## Cargos y empresas

También mantiene actualizados los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade gente. Cuando cambia el cargo o la empresa de alguien, su cronología lo indica, por ejemplo: «Ahora es director de ventas en Acme; antes, responsable de ventas en Acme».

El cargo se obtiene de su titular, como «Director de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Busca a cada persona por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con el nombre completo si solo una persona de tu Graph lo tiene. En su página también aparece desde cuándo estáis conectados.

Lee muy despacio: una página cada vez, con varios minutos entre una y otra, unas decenas de páginas al día y solo durante el día. Unos 3.000 contactos tardan unos cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Una respuesta en [Bandeja de entrada](inbox.md) cuando pulsas **Enviar**, o un mensaje que apruebas en una tarea. Las respuestas de la bandeja de entrada se envían por orden desde el navegador de tu Machine con la sesión iniciada. Si LinkedIn no confirma una respuesta, tu Machine comprueba si se ha enviado sin volver a enviarla.

El mensaje de bienvenida de LinkedIn que aparece más abajo sigue su propio calendario cuando apruebas los textos.

LinkedIn no ofrece una forma oficial de hacer esto. Es muy poco probable que leer y enviar algún mensaje que hayas aprobado cause problemas. El envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Mensaje de bienvenida de LinkedIn

Todavía no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: una invitación de conexión con una nota, seguida de un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn, dentro de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe first_name entre llaves donde debe aparecer el nombre. No cambia nada más.
3. Elige cuántas invitaciones enviar al día y la clave que añade a la gente (**Ajustes**, **Apps**, **Añadir una clave**, con Read & edit).
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya estás conectado o a las que ya has invitado, y deja de escribirle a alguien si te escribe o si su perfil muestra otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que lo vuelvas a aprobar. También se pausa si hay algún problema, si LinkedIn cierra la sesión de tu Machine o si te pide una comprobación de seguridad. La tarjeta indica el motivo. En ella están **Pausar** y **Detener**.

La clave lo inicia para alguien con la herramienta `start_linkedin_welcome` y le da `name` y `linkedin_url`.

## Conectarla

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal**, y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conecta automáticamente cuando hayas iniciado sesión.

Si tienes una Machine alojada, también puedes usar la página de configuración en app.themachine.computer/setup: ve a **Más fuentes**, abre LinkedIn, inicia sesión cuando te lo pida y pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

La primera vez que tu Machine inicia sesión, LinkedIn suele enviarte un código por correo. Escríbelo en el cuadro de inicio de sesión, debajo de **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada en dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una comprobación para detectar robots, complétala en el navegador de tu Machine.

## Quitarla

- En el panel: abre **Conexiones**, abre LinkedIn y selecciona **Detalles** y luego **Desconectar**. Dejará de leer. Se conserva lo que ya haya importado.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en la página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
