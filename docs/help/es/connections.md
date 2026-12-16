---
title: Conexiones
area: connections
summary: Tus fuentes en un solo lugar: cómo va cada una, cómo añadir otra o desconectarla.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 27c0bd1c6072fdcc
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesita. Cada fuente aparece en una fila: cómo va (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y qué ha recibido hace poco. Tócala para abrir su tarjeta y **Detalles**.

Si una sincronización falla, pero otra posterior lo soluciona, se muestra en gris. Solo se indica como problema el último intento fallido, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido si tiene más contenido que importar, pero vuelve a su ritmo habitual si varias lecturas no encuentran nada nuevo.

Los recuentos muestran todo lo que ha importado, incluido su [historial](history.md), lo que ha llegado en las últimas 24 horas y lo que aún no se ha revisado. Los calendarios cuentan sus eventos.

Cada fuente lleva el nombre que el servicio da a la cuenta: tu dirección, un perfil de X, un espacio de trabajo de Slack o el nombre de la persona cuya cuenta de Signal o Telegram es. Debajo del nombre aparece primero **Trabajo** o **Personal**, y también la dirección o el nombre de usuario si el nombre no los indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra el dato que permite distinguirlas, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué importa y, si puede realizar acciones, que solo las hace después de que pulses **Enviar** o des tu visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro** o debajo de la lista si todavía no hay ninguna conectada. Al final aparecen las opciones genéricas: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server importa reuniones, así que está en Calendario.

Cada tipo ofrece solo sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece al principio de **Conexiones** cuando tu Machine detecta un motivo para añadir una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se terminó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Tu Machine cuenta estas sugerencias sin que nada salga de ella. Nunca se sugiere una fuente que ya esté conectada.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que al conectar una se conecta también la otra.

Si ya has conectado una fuente, aparece como tal en la lista, junto con su cuenta. Selecciónala para añadir otra junto a ella: su formulario lo indica y enlaza con la que ya tienes.

Rellena los datos necesarios, como una clave o una dirección, elige **Trabajo** y la empresa correspondiente o **Personal** (Correo y Calendario solo lo preguntan si la dirección no lo deja claro) y pulsa **Conectar**. Un sitio como LinkedIn o X abre su inicio de sesión en el navegador de tu Machine y continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que tienes que introducir; los chats de Telegram y Signal muestran un código QR que tienes que escanear.

Si el inicio de sesión de LinkedIn se queda bloqueado, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás en el mismo paso. Cuando se conecte la fuente, tu Machine empieza a leerla enseguida y muestra cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciar sesión desde aquí: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde verás cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X sigue esperando a que inicies sesión, la otra conexión sigue mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente que también configura todo en tu Machine, te pedirá que termines o detengas la que está pendiente.

En tu propio ordenador, las mismas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia app o una clave.

**Reconectar** en una fuente y en **Te necesita** abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Deducido** significa que tu Machine lo ha determinado a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

En el caso del correo y los calendarios de Google y Microsoft, la clasificación se deduce de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es personal; el dominio de tu equipo es de trabajo. Si no está claro, te lo pregunta una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica que debería ser la otra opción, la tarea **Saca más partido a The Machine** te pregunta una vez si quieres cambiarlo.

## Permisos

Una fuente puede importar contenido (que se convierte en tareas), realizar acciones para tus tareas (leer un documento, o enviar, responder o cambiar algo después de que des tu visto bueno), o ambas cosas. **Detalles** incluye un interruptor para cada opción, con el texto propio de cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Documentos y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los interruptores siempre está activado. Para detener ambas opciones, desconecta la fuente. En un chat, una app de tareas y Obsidian solo existe el segundo interruptor: todo lo que importan se importa siempre.

Si desactivas el primer interruptor, la fuente no se sincroniza. Si desactivas el segundo, tu Machine no lee, redacta ni modifica nada con esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente y ve a **Detalles**. Después, pulsa **Desconectar**. Dejará de leerla, pero conservará lo que ya haya importado. En una Machine alojada, si la página de configuración gestiona el inicio de sesión de una fuente (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce), verás **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparecerán como pendientes y se seguirá intentando. Una cuenta de Google aparece una sola vez, incluso si Google Meet o Docs tenían su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo** y una de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** los muestra y, si un sitio cierra la sesión de tu Machine, puedes volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina un inicio de sesión.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la opción propia de la tarea, y **Otro nombre…** te permite elegir un nombre. La tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una vez, con sus cuentas debajo: el nombre de usuario y un menú con su clasificación. Puedes cambiar la clasificación ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la clasificación de un inicio de sesión que ya ha usado una tarea, esta volverá a elegirlo.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y se muestra directamente en el cuadro de diálogo, igual que al usar Hazlo en una tarea. Inicia sesión en esa página y tu Machine continúa hasta la exportación. Una línea te indica qué te falta hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine inicia el proceso una vez y abre el enlace por su cuenta cuando el correo llega a un buzón conectado en un plazo de 10 minutos. Si no, te pedirá que confirmes y vuelvas a exportar. En el móvil, la vista se acerca al campo donde tienes que escribir. Si la página tiene un aspecto distinto al esperado, se muestran los pasos para terminar a mano. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la app de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo leerá desde allí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en el gestor de contraseñas por ti, nunca escribe ni lee su contraseña maestra y nunca muestra la página a la asistente: tú escribes la contraseña en la página.

Los inicios de sesión guardados solo se usan en su propia dirección web: el mismo sitio, `https` y puerto. No se usan en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que llega: las revisiones recientes y lo que ha encontrado cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
