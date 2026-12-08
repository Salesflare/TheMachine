---
title: Conexiones
area: connections
summary: Tus servicios en un solo lugar: consulta cómo va cada uno, añade uno o desconéctalo.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b7398ec52b046278
---
## Cómo va cada uno

La pestaña **Conexiones** muestra tus servicios por categoría, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca una categoría para abrirla y **Conexiones** para volver. Primero se abre la categoría que tenga un servicio que te necesite. Cada servicio aparece en una fila: muestra cómo va (Conectado, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y qué ha recibido últimamente. Tócalo para ver su tarjeta y **Detalles**.

Si una sincronización posterior ha compensado una sincronización fallida, esta aparece en gris. Solo se muestra como problema un fallo que siga siendo el más reciente, junto con la fecha del próximo intento.

Los recuentos muestran todo lo que ha recibido, incluido su [historial](history.md), lo que ha recibido en las últimas 24 horas y lo que aún no se ha revisado. En un calendario se cuentan los eventos.

Cada servicio lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos servicios de la misma categoría con el mismo nombre, también se muestra cómo distinguirlos, por ejemplo, Slack o X, o la dirección del espacio de trabajo.

Cada servicio también indica en una línea qué incorpora y, si puede realizar acciones, que solo las lleva a cabo después de que pulses **Enviar** o des tu visto bueno.

## Añadir un servicio

Abre una categoría (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige un servicio en **Añadir otro**, o debajo de la lista si aún no hay ninguno conectado. Al final aparecen las opciones genéricas: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee las reuniones, por eso está en Calendario.

Cada categoría solo ofrece sus propios servicios. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y al final de cada categoría aparece **¿Falta un servicio? Pídelo.** Mientras el formulario de un servicio esté abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para añadir un servicio. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. El servicio también aparece en su propio grupo, marcado como **Sugerido**. Tu Machine cuenta todo esto en ella; no sale de ahí. Nunca se sugiere un servicio que ya esté conectado.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que al conectar una, se conecta la otra.

En la lista, los servicios que ya has conectado aparecen con la cuenta correspondiente. Selecciónalos para añadir otro junto a ellos: el formulario lo indica y enlaza con el que ya tienes.

Rellena los datos necesarios (una clave o una dirección), elige **Trabajo** y la empresa correspondiente, o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo indica) y pulsa **Conectar**. Si se trata de un sitio como LinkedIn o X, se abrirá su página de inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando inicies sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir; los chats de Telegram y Signal muestran un código QR que debes escanear.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás desde el mismo paso. Una vez conectado, tu Machine empieza a leer el servicio enseguida y muestra cómo va la primera sincronización.

En una Machine alojada, los servicios con inicio de sesión propio permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión correspondiente, como **Iniciar sesión con Google**. Volverás a este formulario, donde se indica cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

En tu propio ordenador, puedes iniciar sesión en esos mismos servicios cuando tu Machine esté vinculada a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunos también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar**, tanto en un servicio como en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada servicio se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Estimado** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft se clasifican según su dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es Personal; el dominio de tu empresa es Trabajo. Si no está claro, se te pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Un servicio puede incorporar información (que se convierte en tareas), hacer cosas para tus tareas (leer un documento, enviar o responder mensajes, o cambiar algo después de que des tu visto bueno), o ambas cosas. En **Detalles** hay un interruptor para cada opción, con el texto propio de cada servicio:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Una opción siempre está activada. Para detener ambas, desconecta el servicio. En los chats, las aplicaciones de tareas y Obsidian solo está disponible el segundo interruptor: todo lo que incorporan se recibe siempre.

Si desactivas el primer interruptor, el servicio no se sincroniza. Si desactivas el segundo, tu Machine no leerá, redactará ni modificará nada en él. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar un servicio

Abre el servicio y selecciona **Detalles** y después **Desconectar**. Dejará de leerlo. Lo que ya había incorporado se conserva. En una Machine alojada, los servicios cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo lo hiciste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Una cuenta de Google aparece una sola vez, aunque Google Meet o Docs tuviera su propio inicio de sesión. Cada cuenta aparece en su categoría: las de Google o Microsoft en **Correo** y las de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** muestra esas cuentas y, si un sitio cierra la sesión de tu Machine, puedes volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza por el ámbito de la propia tarea, y **Otro nombre…** te permite ponerle el nombre que quieras. Las tareas inician sesión con la cuenta que les corresponde. Si no está claro cuál es, un cuadro de diálogo te preguntará una vez y recordará la elección para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con el ámbito. Puedes cambiarlo allí en cualquier momento. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias el ámbito de una cuenta, las tareas que la usaban volverán a preguntarte cuál elegir.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y se muestra directamente en el cuadro de diálogo, igual que cuando una tarea está en marcha. Inicia sesión allí y tu Machine continuará hasta la exportación. Una línea te indica qué tienes que hacer, como escribir tu contraseña maestra. LastPass envía un enlace por correo para confirmar la exportación: tu Machine inicia el proceso una vez, abre el enlace por su cuenta si el correo llega a un buzón conectado en un plazo de 10 minutos y, si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se acerca automáticamente al campo donde tienes que escribir. Si la página no tiene el aspecto esperado, aparecerán los pasos para completar el proceso manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee desde allí (también puede hacerlo con `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee su contraseña maestra y nunca le muestra la página a la asistente: tú escribes la contraseña directamente en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que ha encontrado en cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
