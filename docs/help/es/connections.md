---
title: Conexiones
area: connections
summary: Tus fuentes en un mismo lugar: cómo funcionan, cómo añadir una y cómo desconectarla.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: e7a2e62a69051081
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes agrupadas por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si una fuente necesita tu ayuda, su tipo aparece primero. Cada fuente aparece en una fila: indica cómo funciona (Conectada, Esperando la primera sincronización, Reconectándose automáticamente o Necesita tu ayuda) y qué ha llegado últimamente. Tócala para abrir su tarjeta y **Detalles**.

Si una sincronización falla y otra posterior lo soluciona, se muestra en gris. Solo se indica como problema el fallo más reciente, junto con el momento del próximo intento.

Los recuentos muestran todo lo que ha recibido, incluido su [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. En los calendarios se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal como la llama el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o a quién pertenece la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no los incluye ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se indica cómo distinguirlas, por ejemplo, por Slack o X, o por la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué recibe y, si puede actuar, que solo lo hace cuando pulsas **Enviar** o das el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparecen las opciones para cualquier caso: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee reuniones, por eso aparece en Calendario.

Cada tipo solo muestra sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y al final de cada tipo aparece **¿Falta alguna fuente? Pídela.** Mientras el formulario de una fuente esté abierto, solo se muestran el formulario y **Atrás**.

Si tu Machine detecta un motivo para añadir una fuente, **Sugerido para ti** aparece al principio de **Conexiones** y explica el motivo en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se terminó. La fuente también aparece en su grupo, marcada como **Sugerido**. Estos datos se cuentan en tu Machine; no salen de ella. Una fuente conectada nunca aparece como sugerida.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que al conectar una, también se conecta la otra.

En la lista se indica si ya has conectado una fuente, junto con su cuenta. Selecciónala para añadir otra junto a ella: su formulario lo indica y enlaza a la que ya tienes.

Rellena los datos que necesite, como una clave o una dirección, elige **Trabajo** y el nombre de la empresa o **Personal** (en el correo y los calendarios solo se pregunta si la dirección no lo deja claro) y pulsa **Conectar**. En sitios como LinkedIn o X, se abre el inicio de sesión en el navegador de tu Machine y el proceso continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que tienes que introducir. Los chats de Telegram y Signal muestran un código QR que tienes que escanear.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás donde lo dejaste. Una vez conectada, tu Machine empieza a leer la fuente enseguida y muestra cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciarlo aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde se muestra cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

En tu propio ordenador, estas fuentes permiten iniciar sesión una vez que vincules tu Machine a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar**, en una fuente o en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo en un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**. **Inferido** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft usan la dirección para decidirlo cuando está claro: un proveedor de correo como Gmail u Outlook.com indica que es Personal, y el dominio de tu equipo, que es Trabajo. Si no está claro, te preguntan una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Funciones

Una fuente puede recibir señales (lo que llega se convierte en tareas), hacer cosas para tus tareas (leer un documento, enviar o responder mensajes, o cambiar algo después de que des el visto bueno), o ambas cosas. Si hace ambas, **Detalles** incluye un control para cada función: **Trae señales** y **Puede hacer cosas**. Una de las dos debe estar activada. Para desactivar ambas, desconecta la fuente. Los chats solo tienen **Puede hacer cosas**.

Si desactivas **Trae señales**, la fuente no se sincroniza. Si desactivas **Puede hacer cosas**, tu Machine nunca lee, redacta ni cambia nada con ella.

## Quitar una fuente

Abre la fuente y ve a **Detalles**. Luego pulsa **Desconectar**. La fuente dejará de leerse. Lo que ya haya recibido se conservará. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Las cuentas de Google solo aparecen una vez, aunque Google Meet o Docs tuvieran su propio inicio de sesión. Cada cuenta aparece en su propio tipo: las de Google o Microsoft, en **Correo**; las de Slack, en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** muestra esas cuentas y, si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza por la opción correspondiente a la tarea, y **Otro nombre…** te permite elegir un nombre. Las tareas inician sesión con la cuenta que les corresponde. Si no está claro cuál es, el diálogo te pregunta una vez y recuerda la que elegiste para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su clasificación. Puedes cambiarla ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la clasificación de una cuenta, las tareas que la usaban vuelven a preguntarte cuál usar.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine, directamente en el diálogo, como cuando usas **Hazlo** en una tarea. Inicia sesión allí y tu Machine continúa con la exportación. Una línea indica qué tienes que hacer, como escribir la contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine la inicia una vez y abre ese enlace automáticamente cuando recibe el correo en un buzón conectado dentro de los próximos 10 minutos. Si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se acerca al campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminarlo manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si la sesión de `op` de 1Password está iniciada en tu Machine, lo lee desde ahí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, ni escribe ni lee su contraseña maestra, ni muestra la página a la asistente. Tú escribes la contraseña directamente en la página.

Un inicio de sesión guardado solo se usa en la dirección web que le corresponde: el mismo sitio, `https` y puerto. Nunca en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
