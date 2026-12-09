---
title: LinkedIn
area: connections
summary: Tus mensajes de LinkedIn, leídos en el navegador de tu Machine con tu sesión iniciada. Solo responde cuando lo apruebas.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 39e672638573ec11
---
## Qué lee

Lee tus mensajes de LinkedIn en el navegador de tu Machine, con tu sesión iniciada, de vez en cuando mientras estás despierto. No marca nada como leído. También recibe respuestas en conversaciones que archivaste y solicitudes de mensajes; el spam queda fuera.

## Cargos y empresas

También mantiene al día los cargos y las empresas de tus contactos de LinkedIn que ya están en tu Graph, a partir de tu lista de Conexiones. No abre sus perfiles ni añade a otras personas. Cuando cambia el cargo o la empresa de alguien, aparece en su cronología, por ejemplo: «Ahora es responsable de ventas en Acme; antes era jefe de ventas en Acme».

El cargo se obtiene de su titular, como «Responsable de ventas en Acme» o «Vicepresidente de ventas y estrategia», nunca de un eslogan. Los identifica por el enlace a su perfil o por su nombre y empresa. Si no hay una empresa con la que comparar, basta con que su nombre completo sea único en tu Graph. Su página también muestra desde cuándo tienes conexión con esa persona.

Lee muy despacio: una página cada vez, con varios minutos entre una y otra, unas cuantas decenas de páginas al día y solo durante el día. Leer unas 3.000 conexiones lleva unos cuatro días. Si LinkedIn pone trabas, se detiene hasta el día siguiente.

## Qué puede enviar

Puede responder a un mensaje o enviar uno nuevo a un perfil que indiques, pero solo después de que lo apruebes en la tarea. Hasta entonces, solo prepara borradores. La única excepción es el mensaje de bienvenida de LinkedIn que aparece abajo, una vez que apruebes sus textos.

LinkedIn no ofrece una forma oficial de hacerlo. Leer mensajes y enviar de vez en cuando uno que hayas aprobado tiene muy pocas probabilidades de causar problemas; el envío masivo o automatizado puede hacer que bloqueen una cuenta.

## Mensaje de bienvenida de LinkedIn

Aún no está disponible en todas las Machine. Da la bienvenida a las personas que añade uno de tus contactos, como un paso de registro en Zapier: envía una solicitud de conexión con una nota, luego un mensaje 2 horas después de que la acepten y otro 3 días más tarde.

1. En la tarjeta de LinkedIn de **Conexiones**, pulsa **Configurar**.
2. Escribe la nota y los dos mensajes. Escribe first_name entre llaves donde quieras que aparezca el nombre de pila. No cambia nada más.
3. Elige cuántas invitaciones enviar al día y la clave para añadir personas (**Ajustes**, **Apps**, **Añadir una clave**, con permiso de lectura y edición).
4. Pulsa **Aprobar y activar**.

A partir de entonces, los envía automáticamente durante tu horario laboral. Omite a las personas con las que ya tienes conexión o a quienes ya has invitado, y deja de enviar mensajes a una persona cuando te escriba o su perfil tenga otro nombre. Cada invitación y mensaje aparece en Actividad.

Si cambias un texto, se pausa hasta que vuelvas a aprobarlo. El modo prudente también lo pausa, al igual que si LinkedIn cierra la sesión de tu Machine o te pide una comprobación de seguridad: la tarjeta indica el motivo. En la tarjeta tienes **Pausar** y **Detener**.

La clave lo activa para alguien con la herramienta `start_linkedin_welcome`, con su `name` y `linkedin_url`.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Chat** y elige LinkedIn.
2. Elige **Trabajo** (con su empresa) o **Personal**, y pulsa **Conectar**.
3. Pulsa **Iniciar sesión en LinkedIn** e inicia sesión en el navegador de tu Machine. Se conecta automáticamente cuando hayas iniciado sesión.

Si usas una Machine alojada, también puedes ir a tu página de configuración en app.themachine.computer/setup: abre **Más fuentes**, selecciona LinkedIn e inicia sesión cuando te lo pida. Luego pulsa **Conectar**. En tu propio ordenador, `assistant connect linkedin` hace lo mismo desde un terminal.

Una segunda cuenta de LinkedIn tiene su propio navegador. Si LinkedIn cierra la sesión de tu Machine, consulta [Se cerró la sesión en un sitio](signed-out.md).

## Si LinkedIn te pide un código

A menudo, la primera vez que tu Machine inicia sesión, LinkedIn envía un código por correo. Escríbelo en el cuadro de inicio de sesión, debajo de **Código**, y pulsa **Iniciar sesión**. La página no cambia mientras escribes.

Si LinkedIn vuelve al principio o no pasa nada durante dos minutos, espera un minuto y pulsa **Reintentar**. Si LinkedIn muestra una verificación para robots, complétala en el navegador de tu Machine.

## Quitar la conexión

- En el panel: abre **Conexiones**, selecciona LinkedIn y pulsa **Detalles** y luego **Desconectar**. Dejará de leer los mensajes. Lo que ya haya importado se conserva.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a LinkedIn en tu página de configuración.

## Cerrar la sesión en LinkedIn

En LinkedIn, abre Ajustes, Inicio de sesión y seguridad, Dónde has iniciado sesión y cierra la sesión del navegador de tu Machine.
