---
title: Conexiones
area: connections
summary: Tus fuentes en un solo lugar: consulta cómo va cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: aa0ea9a16d7dbaf9
---
## Cómo va todo

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si una fuente necesita tu atención, su tipo aparece primero. Cada fuente es una fila que indica cómo va (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y qué ha recibido hace poco. Tócala para abrir su tarjeta y **Detalles**.

Si una sincronización falla, pero una posterior lo soluciona, se muestra en gris. Solo se indica como problema si el último intento sigue fallando, y se muestra cuándo volverá a intentarlo.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido si tiene más información que importar, y vuelve a su ritmo habitual si varias lecturas no encuentran nada nuevo.

Los recuentos muestran todo lo que ha importado, incluido su [historial](history.md), lo que ha recibido en las últimas 24 horas y lo que aún no se ha revisado. Un calendario cuenta sus eventos.

Cada fuente lleva el nombre de su cuenta, tal como la llama el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se indica cómo distinguirlas, por ejemplo, Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué aporta y, si puede realizar acciones, que solo las hará después de que pulses **Enviar** o des tu visto bueno.

## Añadir una

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparecen opciones para cualquier otro caso: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server importa reuniones, por eso está en Calendario.

Cada tipo ofrece solo sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y todos los tipos terminan con **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para usar una fuente, con el motivo indicado en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su grupo, marcada como **Sugerido**. Estos datos se cuentan en tu Machine, nada sale de ella. Las fuentes conectadas nunca se sugieren.

Microsoft Teams aparece dos veces: en **Chat**, para los chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de las reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que conectar una también conecta la otra.

Si ya has conectado una fuente, aparece indicado en la lista, junto con su cuenta. Selecciónala para añadir otra: su formulario lo indica y enlaza con la que ya tienes.

Introduce los datos que necesite, como una clave o una dirección, elige **Trabajo** y la empresa correspondiente o **Personal** (en Correo y Calendario solo se pregunta si la dirección no lo indica) y pulsa **Conectar**. Si la fuente es un sitio como LinkedIn o X, se abrirá su página de inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir. Los chats de Telegram y Signal muestran un código QR que debes escanear.

Si no puedes avanzar al iniciar sesión en LinkedIn, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Lo dejaste a medias? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás en el mismo paso. Una vez conectada, tu Machine empezará a leer la fuente enseguida y mostrará cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde se indica cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí sus códigos.

Si LinkedIn o X sigue esperando a que inicies sesión, la otra conexión seguirá mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente que también configura todo en tu Machine, te pedirá que termines la configuración pendiente o la detengas.

En tu propio ordenador, estas mismas fuentes permiten iniciar sesión una vez que hayas vinculado tu Machine a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar** en una fuente o en **Te necesita** abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se considera de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Adivinado** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft lo deducen a partir de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es Personal; el dominio de tu equipo es Trabajo. Si la dirección incluye el nombre de una empresa que ya has conectado para trabajar, como acme.io junto a acme.com, se asigna a esa empresa.

Si no está claro, te pregunta una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante los correos indican que debería ser la otra opción, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede importar información (que se convierte en tareas), realizar acciones para tus tareas (leer un documento, o enviar, responder o cambiar algo después de que des tu visto bueno), o ambas cosas. **Detalles** incluye un interruptor para cada opción, con el nombre que usa esa fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Documentos y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los interruptores siempre queda activado. Para detener ambas opciones, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: todo lo que importan siempre se importa.

Si desactivas el primer interruptor, la fuente no se sincroniza. Si desactivas el segundo, tu Machine nunca lee, redacta ni cambia nada en ella. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente, pulsa **Detalles** y luego **Desconectar**. Dejará de leerla, pero conservará lo que ya había importado. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has eliminado en los últimos 30 días, junto con la fecha. Hasta que el servicio lo confirme, aparecerá como Pendiente y seguirá intentándolo. Una cuenta de Google aparece una sola vez, incluso si Google Meet o Docs tenían su propio inicio de sesión. Cada cuenta aparece en su tipo correspondiente: una cuenta de Google o Microsoft en **Correo**, Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** mostrará tus cuentas y, si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** usa de forma predeterminada la categoría de la propia tarea, y **Otro nombre…** te permite darle un nombre. Las tareas inician sesión con la cuenta que les corresponde. Si no está claro cuál es, un cuadro de diálogo te preguntará una vez cuál usar y lo recordará para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiar la categoría ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría de un inicio de sesión, las tareas que lo usaban volverán a preguntarte cuál elegir.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: se abre su página de exportación en el navegador de tu Machine, que se muestra directamente en el cuadro de diálogo, como cuando una tarea está en el paso **Hazlo**. Inicia sesión allí y tu Machine continuará con la exportación. Una línea te indicará qué te queda por hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine inicia el proceso una vez y abre el enlace automáticamente si el correo llega a una bandeja conectada en un plazo de 10 minutos. Si no, te pedirá que confirmes y vuelvas a exportar. En el móvil, la vista se acerca al campo donde tienes que escribir. Si la página no es la esperada, se mostrarán los pasos para completar la exportación manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee desde allí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee tu contraseña maestra y nunca muestra la página a la asistente: tú escribes la contraseña en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine la información que recibe: las revisiones recientes y lo que ha encontrado cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
