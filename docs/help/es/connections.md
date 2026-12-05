---
title: Conexiones
area: connections
summary: Tus fuentes en un mismo sitio: consulta su estado, añade otras o desconéctalas.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 528a0ac84b79a4f4
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesita. Cada fuente aparece en una fila: su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido hace poco. Tócala para ver su ficha y **Detalles**.

Si una sincronización falla pero otra posterior lo soluciona, se muestra en gris. Solo se indica como problema el fallo más reciente, junto con la fecha del próximo intento.

Los recuentos muestran todo lo que ha recibido, incluido el [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. En el caso de los calendarios, cuentan los eventos.

Cada fuente lleva el nombre que el servicio da a la cuenta: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, y también la dirección o el nombre de usuario si el nombre no los incluye. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra lo que las distingue, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué recibe y, si puede actuar, que solo lo hará cuando pulses **Enviar** o des tu visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final encontrarás una opción genérica: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee las reuniones, por eso está en Calendario.

Cada tipo solo muestra sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para añadir una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también sigue apareciendo en su propio grupo, marcada como **Sugerido**. Estos datos se calculan en tu Machine, no se envía nada fuera. Las fuentes conectadas nunca aparecen como sugerencias.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que conectar una también conecta la otra.

Si ya has conectado una fuente, se indica en la lista junto con la cuenta. Selecciónala para añadir otra junto a ella: el formulario lo indica y enlaza con la que ya tienes.

Rellena los datos que te pida, como una clave o una dirección, elige **Trabajo** con el nombre de la empresa o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo indica) y pulsa **Conectar**. En sitios como LinkedIn o X, se abre el inicio de sesión en el navegador de tu Machine y el proceso continúa automáticamente cuando inicias sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir; los chats de Telegram y Signal muestran un código QR que debes escanear.

**Cancelar** detiene el proceso. ¿Lo dejaste antes de que terminara? Vuelve a abrir **Conexiones** desde cualquier dispositivo y podrás continuar desde el mismo paso. Una vez conectada, tu Machine empieza a leer la fuente enseguida y muestra el estado de la primera sincronización.

En una Machine alojada, las fuentes con su propio inicio de sesión permiten iniciar sesión desde aquí: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde se indica cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

En tu propio ordenador, iniciarás sesión en estas mismas fuentes cuando tu Machine esté vinculada a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra forma de conectarse, como usar tu propia aplicación o una clave.

**Reconectar**, tanto en una fuente como en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**. **Deducido** significa que tu Machine lo ha determinado a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft se clasifican a partir de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com se considera Personal, y el dominio de tu equipo, Trabajo. Si no está claro, se te pregunta una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica que la categoría debería ser otra, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarla.

## Funciones

Una fuente puede recibir señales (lo que recibe se convierte en tareas), hacer cosas para tus tareas (leer un documento, o enviar, responder o cambiar algo después de que des tu visto bueno) o ambas cosas. Si tiene las dos funciones, **Detalles** incluye un interruptor para cada una: **Trae señales** y **Puede hacer cosas**. Una de las dos debe permanecer activada. Para desactivar ambas, desconecta la fuente. Los chats, Todoist, Microsoft To Do y Google Tasks solo tienen **Puede hacer cosas**.

Si desactivas **Trae señales**, la fuente no se sincroniza. Si desactivas **Puede hacer cosas**, tu Machine no leerá, redactará ni cambiará nada en esa fuente.

## Quitar una fuente

Abre la fuente, ve a **Detalles** y pulsa **Desconectar**. Dejará de leerla, pero conservará lo que ya haya recibido. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración muestran **Desconectar ↗**. Al pulsarlo, se abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has eliminado en los últimos 30 días, y cuándo lo hiciste. Hasta que el servicio lo confirme, aparece el estado Pendiente y se sigue intentando. Las cuentas de Google aparecen una sola vez, incluso si Google Meet o Docs tenían su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo**, y Slack en **Chat**.

## Inicios de sesión guardados

Cuando inicies sesión en sitios como LinkedIn o X, marca **Guardar para la próxima vez**. Después, los verás en **Inicios de sesión**. Si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un solo toque. Las contraseñas permanecen cifradas en tu Machine. Pulsa **Olvidar** para eliminar una.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la categoría de la propia tarea, y **Otro nombre…** te permite ponerle el nombre que quieras. La tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiar la categoría cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría de un inicio de sesión, las tareas que lo usaban vuelven a elegir una cuenta.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y se muestra en el cuadro de diálogo, igual que cuando una tarea usa **Hazlo**. Inicia sesión en esa página y tu Machine avanzará hasta la exportación. Una línea te indica qué tienes que hacer, como escribir la contraseña maestra. LastPass te envía por correo un enlace para confirmar la exportación. Tu Machine inicia el proceso una vez y abre el enlace cuando el correo llega a una bandeja conectada en un plazo de 10 minutos. Si no llega a tiempo, te pedirá que confirmes y vuelvas a exportar. En el móvil, la vista se amplía para mostrar dónde escribir. Si la página no tiene el aspecto esperado, se muestran instrucciones para terminar el proceso manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, los datos se leen desde allí (también los de `lpass` de LastPass).
- **Desde un archivo exportado**: un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en el gestor de contraseñas por ti, nunca escribe ni lee su contraseña maestra y nunca muestra la página a la asistente: escribe la contraseña en la página tú misma.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo procesa tu Machine lo que recibe: las revisiones recientes y lo que ha encontrado en cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
