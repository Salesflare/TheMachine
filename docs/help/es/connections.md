---
title: Conexiones
area: connections
summary: Tus fuentes en un solo lugar: consulta cómo va cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: cff69004be616078
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesita. Cada fuente aparece en una fila: indica cómo va (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y qué ha recibido últimamente. Tócala para abrir su tarjeta y **Detalles**.

Si una sincronización falla, pero otra posterior lo compensa, se muestra en gris. Solo se indica como problema el fallo más reciente, junto con la fecha del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido cuando tiene más información que traer, y vuelve a su ritmo habitual si varias lecturas no encuentran nada nuevo. Si su código deja de funcionar, por ejemplo, tras una actualización, solo se detiene ese conector. En su tarjeta aparece **Hay que actualizar su código**: pídele a The Machine por chat que lo arregle y volverá a leer por su cuenta.

Los recuentos muestran todo lo que ha recibido, incluido su [historial](history.md), lo recibido en las últimas 24 horas y lo que aún no se ha revisado. En el caso de un calendario, cuentan sus eventos.

Cada fuente lleva el nombre que el servicio da a la cuenta: tu dirección, un perfil de X, un espacio de trabajo de Slack o el nombre de quien usa Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra qué las diferencia, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué recibe y, si puede realizar acciones, que solo lo hace cuando pulsas **Enviar** o das tu visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final encontrarás opciones genéricas: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee reuniones, así que está en Calendario.

Cada tipo solo muestra sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente esté abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para añadir una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Tu Machine detecta estos motivos en ella; no sale nada de tu Machine. Una fuente conectada nunca se sugiere.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que, al conectar una, se conecta la otra.

Si ya conectaste una fuente, aparece en la lista junto con su cuenta. Selecciónala para añadir otra al lado: su formulario lo indica y enlaza con la que ya tienes.

Rellena los datos que te pide, como una clave o una dirección, elige **Trabajo** con el nombre de tu empresa o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo deja claro) y pulsa **Conectar**. Si es un sitio como LinkedIn o X, se abrirá la página de inicio de sesión en el navegador de tu Machine y el proceso continuará por sí solo cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir; los chats de Telegram y Signal muestran un código QR que debes escanear.

Si se atasca el inicio de sesión de LinkedIn, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Abre **Conexiones** de nuevo desde cualquier dispositivo y continuarás en el mismo paso. Al conectarla, tu Machine empieza a leer la fuente al momento y muestra cómo va su primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde se muestra el resultado. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí sus códigos.

Si LinkedIn o X aún está esperando a que inicies sesión, la otra conexión seguirá mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente que también realiza la configuración en tu Machine, te pedirá que termines o detengas la que está pendiente.

En tu propio ordenador, las mismas fuentes permiten iniciar sesión una vez que tu Machine esté vinculada a tu cuenta: pulsa **Vincular esta Machine** la primera vez. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

Al pulsar **Reconectar** en una fuente, se abre el mismo formulario. Lo mismo ocurre con **Reconectar** y **Terminar** en **Te necesita**. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Adivinado** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft deducen la categoría a partir de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es Personal, y el dominio de tu equipo es Trabajo. Una dirección que incluye el nombre de una empresa que ya conectaste para el trabajo, como acme.io junto a acme.com, se asigna a esa empresa.

Si no está claro, te lo pregunta una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede recibir información (que se convierte en tareas), hacer cosas para tus tareas (leer un documento o enviar, responder o modificar algo después de que des tu visto bueno) o ambas cosas. **Detalles** incluye un interruptor para cada permiso, descrito con las palabras de esa fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los permisos siempre está activado: para detener ambos, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor; siempre reciben la información que les llega.

Si desactivas el primer interruptor, no se sincroniza. Si desactivas el segundo, tu Machine nunca leerá, redactará ni cambiará nada con esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Eliminar una fuente

Abre la fuente, pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya recibido se conserva. En una Machine alojada, el proceso tarda uno o dos minutos en Google Meet, Google Tasks, Slack, Zoom, Stripe y Salesforce. Si una cuenta de Google o Microsoft se comparte entre varias conexiones, aparece **Desconectar ↗** y se abre la página de configuración.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que eliminaste en los últimos 30 días y cuándo lo hiciste. Hasta que el servicio lo confirme, aparecerá como Pendiente y seguirá intentándolo. Una cuenta de Google aparece una sola vez, aunque Google Meet o Docs tuviera su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo**, y Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. A partir de entonces, la lista de **Inicios de sesión** los muestra y, si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina un inicio de sesión.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la categoría de la propia tarea, y **Otro nombre…** te permite ponerle un nombre. Las tareas inician sesión con la cuenta que les corresponde. Si no está claro cuál es, un cuadro de diálogo te lo pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiarla cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría, una tarea que haya usado ese inicio de sesión volverá a elegirlo.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: se abre la página de exportación en el navegador de tu Machine, justo en el cuadro de diálogo, como ocurre con **Hazlo** en una tarea. Inicia sesión allí y tu Machine continuará con la exportación. Una línea te indica qué te queda por hacer, como escribir la contraseña maestra. LastPass te envía por correo un enlace para confirmar la exportación: tu Machine la inicia una vez, abre el enlace por su cuenta cuando el correo llega a un buzón conectado dentro de 10 minutos y, si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminarlo a mano. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si la `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee desde ahí en su lugar (también la `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee tu contraseña maestra y nunca muestra la página a la asistente: tú escribes la contraseña directamente en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
