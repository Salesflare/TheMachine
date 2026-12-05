---
title: Conexiones
area: connections
summary: Tus fuentes, en un solo lugar: consulta el estado de cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f0b908e223714763
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si un tipo tiene una fuente que te necesita, se abre primero. Cada fuente aparece en una fila con su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido últimamente. Tócala para abrir su tarjeta y **Detalles**.

Si una sincronización fallida se recupera con la siguiente, se muestra en gris. Solo se indica como problema la última sincronización si ha fallado, junto con la hora del próximo intento.

Los recuentos muestran todo lo que ha incorporado, también su [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. En un calendario se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, y también la dirección o el nombre de usuario si el nombre no lo indica. Si hay dos fuentes del mismo tipo con el mismo nombre, se añade algo para distinguirlas, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué aporta y, si puede actuar, que solo lo hará cuando pulses **Enviar** o des el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro** o debajo de la lista, si todavía no has conectado ninguna. Al final aparecen las opciones genéricas: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee reuniones, por eso está en Calendario.

Cada tipo solo muestra sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece encima de **Conexiones** cuando tu Machine detecta un motivo para sugerir una fuente, con una breve explicación: correo de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su grupo, marcada como **Sugerido**. Estos datos se calculan en tu Machine; no sale nada de ella. Nunca se sugiere una fuente que ya esté conectada.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas usan el mismo inicio de sesión de Microsoft, así que al conectar una también se conecta la otra.

Si ya has conectado una fuente, aparece en la lista junto con su cuenta. Selecciónala para añadir otra: el formulario lo indica y enlaza con la que ya tienes.

Rellena los datos que te pide (una clave o una dirección), elige **Trabajo** con el nombre de tu empresa o **Personal** (en el caso del correo y los calendarios, solo te pregunta si la dirección no lo indica) y pulsa **Conectar**. Si es un sitio como LinkedIn o X, se abre el inicio de sesión en el navegador de tu Machine y el proceso continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que tienes que introducir. En los chats de Telegram y Signal, se muestra un código QR que tienes que escanear.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás desde el mismo paso. Una vez conectada, tu Machine empieza a leer la fuente de inmediato y muestra cómo va la primera sincronización.

En una Machine alojada, puedes iniciar sesión aquí mismo en las fuentes que tienen su propio inicio de sesión: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde se mostrará el resultado. Los códigos de GitHub, WhatsApp, Codex y los chats de Telegram también aparecen aquí, al igual que el de tu móvil Android.

En tu propio ordenador, iniciarás sesión en esas mismas fuentes cuando vincules tu Machine a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia app o una clave.

**Reconectar**, tanto en una fuente como en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**. **Calculado** significa que tu Machine lo dedujo a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft se clasifican a partir de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com se considera personal, y el dominio de tu equipo, de trabajo. Si no está claro, te pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante un correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Funciones

Una fuente puede incorporar señales (lo que recibe se convierte en tareas), hacer cosas para tus tareas (leer un documento o enviar, responder o cambiar algo cuando des tu visto bueno), o ambas cosas. Si hace ambas, **Detalles** muestra un interruptor para cada función: **Trae señales** y **Puede hacer cosas**. Una de las dos debe seguir activada. Para desactivarlas ambas, desconecta la fuente. Los chats, Todoist, Microsoft To Do, Google Tasks y Obsidian solo tienen **Puede hacer cosas**.

Si desactivas **Trae señales**, la fuente deja de sincronizarse. Si desactivas **Puede hacer cosas**, tu Machine no lee, redacta ni cambia nada con esa fuente. En Obsidian, **Puede hacer cosas** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente, ve a **Detalles** y pulsa **Desconectar**. Dejará de leerla, pero conservará lo que ya había incorporado. En una Machine alojada, las fuentes cuyo inicio de sesión gestiona la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparecerá como pendiente y se seguirá intentando. Una cuenta de Google aparece una sola vez, incluso si Google Meet o Docs tenían su propio inicio de sesión. Cada cuenta aparece en su tipo: una cuenta de Google o Microsoft en **Correo**, y una de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** los mostrará y, si el sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas se mantienen cifradas en tu Machine. **Olvidar** elimina un inicio de sesión.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con el ámbito de la tarea, y **Otro nombre…** te permite ponerle el nombre que quieras. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con el ámbito de cada cuenta. Puedes cambiarlo ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias el ámbito de una cuenta, las tareas que la usaban vuelven a elegir.

**Importar** trae inicios de sesión de un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine, dentro del cuadro de diálogo, como ocurre con el botón Hazlo de una tarea. Inicia sesión allí y tu Machine continuará con la exportación. Una línea te indica qué te queda por hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación. Tu Machine la inicia una vez y abre el enlace por su cuenta si el correo llega a un buzón conectado en los siguientes 10 minutos. Si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para completar la exportación manualmente. Tu Machine obtiene el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la app de 1Password en un ordenador y selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo importa desde allí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en el gestor de contraseñas por ti, ni escribe o lee la contraseña maestra, ni muestra la página a la asistente. Escribes tú la contraseña en la página.

Un inicio de sesión guardado solo se utiliza en su propia dirección web: el mismo sitio, `https` y puerto. No se utiliza en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

En esta sección hay un artículo para cada conexión. En él se explica qué lee y qué puede enviar.
