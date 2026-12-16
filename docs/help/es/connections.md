---
title: Conexiones
area: connections
summary: Tus fuentes, todas en un mismo sitio: consulta su estado, añade una nueva o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 1a8df9f5e0d59ba9
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesite. Cada fuente aparece en una fila: su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido últimamente. Tócala para abrir su ficha y **Detalles**.

Si una sincronización posterior ha compensado un error, el error aparece en gris. Solo se muestra como problema el error más reciente, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido cuando tiene más datos que recoger; si varias lecturas no encuentran nada nuevo, vuelve a su ritmo habitual.

Los recuentos muestran todo lo que ha recibido, incluido su [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. Los calendarios cuentan sus eventos.

Cada fuente lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o la persona a la que pertenece la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, y también la dirección o el nombre de usuario si el nombre no los incluye. Si hay dos fuentes del mismo tipo con el mismo nombre, también se indica cómo distinguirlas, por ejemplo, Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué recibe y, si puede actuar, que solo lo hace cuando pulsas **Enviar** o das el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si todavía no hay ninguna conectada. Al final aparecen las opciones para cualquier otra fuente: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee las reuniones, por eso aparece en Calendario.

Cada tipo solo ofrece sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para recomendarte una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no terminó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Tu Machine cuenta estos datos sin que nada salga de ella. Las fuentes conectadas nunca aparecen como sugerencias.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que al conectar una también se conecta la otra.

Si ya has conectado una fuente, aparecerá en la lista junto con su cuenta. Elígela para añadir otra a su lado: su formulario lo indica y enlaza a la que ya tienes.

Indica los datos necesarios, como una clave o una dirección; elige **Trabajo** con la empresa correspondiente o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo deja claro) y pulsa **Conectar**. Si la fuente es un sitio como LinkedIn o X, se abrirá la página de inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir; los chats de Telegram y Signal muestran un código QR que debes escanear.

Pulsa **Cancelar** para dejar de añadir la fuente. ¿Te has ido antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás desde el mismo paso. Una vez conectada, tu Machine empezará a leer la fuente de inmediato y te mostrará el estado de la primera sincronización.

En una Machine alojada, puedes iniciar sesión desde aquí en las fuentes que tienen su propio inicio de sesión: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde verás cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu teléfono Android también muestran aquí sus códigos.

En tu propio ordenador, puedes iniciar sesión en esas mismas fuentes cuando tu Machine esté vinculada a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar**, tanto en una fuente como en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Detectado** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft usan la dirección para determinarlo cuando está claro: un proveedor de correo como Gmail u Outlook.com se considera Personal, y el dominio de tu equipo, Trabajo. Si no está claro, se te pregunta una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede recibir datos (que se convierten en tareas), hacer cosas para tus tareas (leer un documento o enviar, responder o modificar algo después de que des tu visto bueno), o ambas cosas. **Detalles** incluye un interruptor para cada permiso, con el texto propio de cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Documentos y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los permisos siempre está activado. Para detener ambos, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: siempre se reciben los datos que envían.

Si desactivas el primer interruptor, la fuente no se sincroniza. Si desactivas el segundo, tu Machine nunca lee, redacta ni modifica nada en ella. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente y ve a **Detalles**. Luego pulsa **Desconectar**. Dejará de leerla, pero conservará lo que ya haya recibido. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que hayas quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se siguen haciendo intentos. Una cuenta de Google aparece una sola vez, incluso si Google Meet o Docs tenía su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo** y una de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** los mostrará y, cuando un sitio cierre la sesión de tu Machine, podrás volver a iniciarla con un solo toque. Las contraseñas se mantienen cifradas en tu Machine. Pulsa **Olvidar** para eliminar un inicio de sesión.

Un sitio puede tener varias cuentas, por ejemplo, **Trabajo** y **Personal**. **Guardar como** empieza con la categoría asignada a la tarea, y **Otro nombre…** te permite ponerle un nombre. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, un cuadro de diálogo te pregunta una vez y recuerda la cuenta elegida para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiar la categoría cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría de un inicio de sesión usado por una tarea, la tarea volverá a elegirlo.

**Importar** permite añadir inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y se muestra en el cuadro de diálogo, igual que al pulsar Hazlo en una tarea. Inicia sesión allí y tu Machine continuará con la exportación. Una línea indica qué te falta hacer, como escribir la contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine inicia el proceso una vez y abre el enlace automáticamente cuando el mensaje llega a un buzón conectado en un plazo de 10 minutos. Si no llega a tiempo, te pedirá que confirmes y vuelvas a exportar. En el móvil, la vista se acerca al campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminar la exportación a mano. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación 1Password en un ordenador y luego selecciona ese archivo. Si has iniciado sesión en `op` de 1Password desde tu Machine, lo leerá desde allí (también con `lpass` de LastPass).
- **Desde un archivo exportado**: un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Luego marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee su contraseña maestra y nunca muestra la página a la asistente. Tienes que escribir la contraseña tú misma en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. Nunca se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine los datos recibidos: las revisiones recientes y lo que ha encontrado en cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, con información sobre lo que lee y lo que puede enviar.
