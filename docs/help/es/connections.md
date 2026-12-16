---
title: Conexiones
area: connections
summary: Tus fuentes, en un solo lugar: consulta su estado, añade una nueva o desconecta una.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: ffa2cda150d048b3
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesite. Cada fuente aparece en una fila: su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido hace poco. Tócala para abrir su ficha y **Detalles**.

Si una sincronización posterior compensa una que ha fallado, el fallo aparece en gris. Solo se muestra como problema el fallo más reciente, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre las lecturas habituales. Puede leer más rápido si tiene más información que recopilar, pero vuelve a su ritmo habitual si varias lecturas seguidas no encuentran nada nuevo.

El recuento muestra todo lo que ha recibido, incluido su [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. En un calendario se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o la persona a la que pertenece en Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si dos fuentes del mismo tipo tienen el mismo nombre, también se indica cómo distinguirlas, por ejemplo, Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué recibe y, si puede realizar acciones, que solo las realiza cuando pulsas **Enviar** o das tu visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparecen las opciones generales: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server consulta reuniones, así que está en Calendario.

Cada tipo solo ofrece sus propias fuentes. En una Machine alojada, **Correo** también ofrece **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y todos los tipos terminan con **¿Falta alguna fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para sugerirte una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Tu Machine cuenta esos motivos, pero nada sale de ella. Nunca se sugiere una fuente que ya esté conectada.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para sus notas de reunión. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que conectar una también conecta la otra.

Si ya has conectado una fuente, aparece indicada en la lista junto con su cuenta. Selecciónala para añadir otra junto a ella: su formulario lo indica y enlaza con la que ya tienes.

Rellena los datos que necesite, como una clave o una dirección; elige **Trabajo** y la empresa correspondiente, o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo deja claro); y pulsa **Conectar**. En sitios como LinkedIn o X, se abre el inicio de sesión en el navegador de tu Machine y el proceso continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que tienes que introducir. Los chats de Telegram y Signal muestran un código QR que tienes que escanear.

Si el inicio de sesión de LinkedIn se bloquea, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Has salido antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás desde el mismo paso. Una vez conectada, tu Machine empieza a leer la fuente de inmediato y muestra cómo va la primera sincronización.

En una Machine alojada, las fuentes que requieren un inicio de sesión propio permiten iniciarlo aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde verás cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X todavía está esperando que inicies sesión, la otra conexión sigue mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente que también ejecuta su configuración en tu Machine, se te pedirá que termines o detengas la que está pendiente.

En tu propio ordenador, estas mismas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otro método, como usar tu propia aplicación o una clave.

**Reconectar**, en una fuente o en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se considera de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Inferido** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft determinan la categoría a partir de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com corresponde a Personal; el dominio de tu equipo, a Trabajo. Si no está claro, te pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede recibir información (que se convierte en tareas), realizar acciones para tus tareas (leer un documento, enviar o responder mensajes, o hacer cambios después de que des tu visto bueno) o ambas cosas. En **Detalles** hay un interruptor para cada opción, con las palabras propias de cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los interruptores siempre está activado. Para detener ambas opciones, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: la información que reciben siempre se importa.

Si desactivas el primer interruptor, la fuente no se sincroniza. Si desactivas el segundo, tu Machine no lee, prepara borradores ni modifica nada en esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Eliminar una fuente

Abre la fuente y selecciona **Detalles** y después **Desconectar**. Dejará de leerla, pero conservará lo que ya haya recibido. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has eliminado en los últimos 30 días y cuándo lo hiciste. Hasta que el servicio lo confirme, aparecerá el estado Pendiente y se seguirán haciendo intentos. Una cuenta de Google solo aparece una vez, aunque Google Meet o Docs tuviera su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo** y una cuenta de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** cuando inicies sesión. Después, **Inicios de sesión** muestra las cuentas guardadas. Si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la categoría de la propia tarea; **Otro nombre…** te permite ponerle el nombre que quieras. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te lo pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiarla ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría, la tarea que usaba ese inicio de sesión vuelve a preguntar cuál usar.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: se abre su página de exportación en el navegador de tu Machine, que aparece directamente en el cuadro de diálogo, igual que al usar Hazlo en una tarea. Inicia sesión ahí y tu Machine continúa con la exportación. Una línea indica lo que tienes que hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine la inicia una vez y abre el enlace automáticamente cuando el correo llega a un buzón conectado en un plazo de 10 minutos. Si no llega a tiempo, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el campo donde tienes que escribir. Si la página tiene un aspecto distinto del esperado, se muestran instrucciones para terminar el proceso manualmente. Tu Machine obtiene el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación de 1Password en un ordenador y después elige ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee directamente desde ahí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca las cuentas que quieras conservar. Tu Machine nunca inicia sesión en el gestor de contraseñas por ti, ni escribe o lee su contraseña maestra, ni muestra la página a la asistente. La contraseña la escribes tú directamente en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y el mismo puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que ha encontrado en cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
