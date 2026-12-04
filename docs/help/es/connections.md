---
title: Conexiones
area: connections
summary: Tus fuentes en un solo lugar: consulta el estado de cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 264081b7f0c6074e
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, y separa **Inicios de sesión** y **Revisiones** con una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si una fuente necesita tu atención, su tipo aparece primero. Cada fuente ocupa una fila: muestra su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido últimamente. Tócala para abrir su ficha y **Detalles**.

Si una sincronización falla, pero otra posterior lo soluciona, el fallo aparece en gris. Solo se muestra como problema el último fallo, junto con la fecha del próximo intento.

Los recuentos muestran todo lo que ha recibido, también su [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. En el caso de un calendario, cuentan sus eventos.

Cada fuente lleva el nombre que el servicio le da a la cuenta: tu dirección, un perfil de X, un espacio de trabajo de Slack o a quién pertenece en Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, y también la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también aparece lo que las distingue, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también explica en una línea qué aporta y, si puede realizar acciones, que solo las realiza cuando pulsas **Enviar** o das tu visto bueno.

## Añadir una

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparece una opción genérica: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee las reuniones, así que está en Calendario.

Cada tipo ofrece solo sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta alguna fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece al principio de **Conexiones** cuando tu Machine detecta un motivo para recomendarte una fuente. El motivo se indica en una línea: correo de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Estos recuentos se calculan en tu Machine; nada sale de ella. Nunca se sugiere una fuente que ya esté conectada.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas usan el mismo inicio de sesión de Microsoft, así que, al conectar una, también se conecta la otra.

Si ya conectaste una fuente, aparece en la lista junto con su cuenta. Selecciónala para añadir otra al lado: el formulario lo indica y enlaza la que ya tienes.

Rellena los datos que te pida (una clave o una dirección), elige **Trabajo** con el nombre de la empresa o **Personal** (el correo y los calendarios solo te lo preguntan si la dirección no lo indica) y pulsa **Conectar**. Un sitio como LinkedIn o X abre su inicio de sesión en el navegador de tu Machine y continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código para introducir; los chats de Telegram y Signal, un código QR para escanear.

**Cancelar** detiene el proceso. Si saliste antes de terminar, vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás donde lo dejaste. Una vez conectada, tu Machine empieza a leer la fuente enseguida y muestra el estado de la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión te permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás a este formulario, que muestra cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

En tu propio ordenador, estas fuentes te permiten iniciar sesión una vez que vincules tu Machine a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar**, en una fuente o en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**. **Inferido** significa que tu Machine lo dedujo a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft lo deducen de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com indica **Personal**; el dominio de tu equipo indica **Trabajo**. Si no está claro, te preguntan una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te pregunta una vez si quieres cambiarlo.

## Capacidades

Una fuente puede aportar señales (lo que recibes se convierte en tareas), hacer cosas para tus tareas (leer un documento o enviar, responder o cambiar algo cuando des tu visto bueno), o ambas cosas. Si ofrece ambas, **Detalles** incluye un interruptor para cada una: **Trae señales** y **Puede hacer cosas**. Siempre queda una activada: para desactivar las dos, desconecta la fuente. Los chats, Todoist y Microsoft To Do solo tienen **Puede hacer cosas**.

Si desactivas **Trae señales**, la fuente no se sincroniza. Si desactivas **Puede hacer cosas**, tu Machine nunca lee, redacta ni cambia nada en ella.

## Quitar una

Abre la fuente, ve a **Detalles** y pulsa **Desconectar**. Dejará de leerla, pero conservará lo que ya había recibido. En una Machine alojada, las fuentes cuyo inicio de sesión controla la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que desconectaste en los últimos 30 días, y cuándo lo hiciste. Hasta que el servicio lo confirme, indica «Pendiente» y sigue intentándolo. Una cuenta de Google aparece una sola vez, incluso si Google Meet o Google Docs tenían su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo**, y una de Slack en **Chat**.

## Inicios de sesión guardados

Para sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** los muestra y, si un sitio cierra la sesión de tu Machine, puedes volver a iniciarla con un toque. Las contraseñas se mantienen cifradas en tu Machine. **Olvidar** elimina un inicio de sesión.

Un sitio puede tener varias cuentas, por ejemplo, **Trabajo** y **Personal**. **Guardar como** parte de la categoría de la tarea y **Otro nombre…** te permite elegir un nombre. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, un cuadro de diálogo te pregunta una vez y recuerda tu elección para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiarla ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría de un inicio de sesión que usaba una tarea, la tarea vuelve a elegirlo.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: se abre la página de exportación en el navegador de tu Machine y se muestra en el cuadro de diálogo, igual que con **Hazlo** en una tarea. Inicia sesión allí y tu Machine continúa con la exportación. Una indicación te dice qué tienes que hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine la inicia una vez y abre el enlace automáticamente si el correo llega a un buzón conectado en un plazo de 10 minutos. Si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminar la exportación a mano. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación de 1Password en un ordenador y, después, selecciona ese archivo. Si has iniciado sesión en `op` de 1Password en tu Machine, lo lee desde allí; también puede hacerlo con `lpass` de LastPass.
- **Desde un archivo exportado**: importa un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee su contraseña maestra y nunca muestra la página a la asistente: tú escribes la contraseña directamente en la página.

Un inicio de sesión guardado solo se utiliza en su propia dirección web: el mismo sitio, `https` y puerto. No se utiliza en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
