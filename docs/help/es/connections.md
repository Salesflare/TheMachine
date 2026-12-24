---
title: Conexiones
area: connections
summary: Tus fuentes en un mismo sitio: consulta cómo funciona cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b2b3c51a78abf999
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesite. Cada fuente aparece en una fila con su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha llegado últimamente. Tócala para ver su ficha y **Detalles**.

Si una sincronización falla, pero otra posterior lo soluciona, el fallo aparece en gris. Solo se muestra como problema el fallo más reciente, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido si tiene más información que traer. Si varias lecturas no encuentran nada nuevo, vuelve a su ritmo habitual. Si su código deja de funcionar, por ejemplo, después de una actualización, solo se detiene ese conector. En su ficha aparece **Hay que actualizar su código**. Pídele a The Machine por chat que lo arregle y volverá a leer por su cuenta.

Los recuentos muestran todo lo que ha importado, incluido su [historial](history.md), lo que ha llegado en las últimas 24 horas y lo que aún no se ha revisado. En un calendario se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal y como la nombra el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se indica cómo distinguirlas, por ejemplo, por Slack o X, o por la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué importa y, si puede actuar, que solo lo hace cuando pulsas **Enviar** o le das el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Analítica**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si todavía no hay ninguna conectada. Al final aparecen las opciones generales: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server importa reuniones, por eso aparece en Calendario.

Cada tipo ofrece solo sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece al principio de **Conexiones** cuando tu Machine detecta un motivo para añadir una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Estos recuentos se calculan en tu Machine, no sale nada de ella. Nunca se sugiere una fuente que ya esté conectada.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas usan el mismo inicio de sesión de Microsoft, así que al conectar una también se conecta la otra.

Si ya has conectado una fuente, aparece en la lista junto con su cuenta. Selecciónala para añadir otra. Su formulario lo indica y enlaza con la que ya tienes.

Rellena los datos que te pida, como una clave o una dirección, elige **Trabajo** con el nombre de la empresa o **Personal**. En el caso del correo y los calendarios, solo te lo pregunta si la dirección no lo deja claro. Después, pulsa **Conectar**. Si se trata de un sitio como LinkedIn o X, se abrirá el inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que tienes que introducir. Los chats de Telegram y Signal muestran un código QR para escanear.

Si se atasca el inicio de sesión de LinkedIn, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás desde el mismo paso. Cuando se conecte, tu Machine empezará a leer la fuente enseguida y mostrará cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión correspondiente, como **Iniciar sesión con Google**. Volverás al formulario, donde se mostrará el resultado. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X todavía están esperando a que inicies sesión, la otra conexión seguirá mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente cuya configuración también se ejecute en tu Machine, te pedirá que termines o detengas la que está pendiente.

En tu propio ordenador, estas mismas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

Al pulsar **Reconectar** en una fuente, se abre el mismo formulario. También se abre al pulsar **Reconectar** o **Terminar** en **Te necesita**. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo, para una empresa que indiques, o personal. Puedes cambiarlo en **Detalles**. El menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Deducido** indica que tu Machine lo ha determinado a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft toman la categoría de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es personal, y el dominio de tu equipo es de trabajo. Si una dirección incluye el nombre de una empresa que ya has conectado para trabajar, como acme.io junto a acme.com, se asigna a esa empresa.

Si no está claro, te lo pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante sus correos indican que es la otra categoría, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarla.

## Permisos

Una fuente puede importar información, que se convierte en tareas, hacer cosas para tus tareas, como leer un documento o enviar, responder o modificar algo cuando le des el visto bueno, o ambas cosas. En **Detalles** hay un interruptor para cada permiso, con el nombre que usa esa fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Documentos y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los permisos siempre está activado. Para detener ambos, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: siempre se importa todo lo que traen.

Si desactivas el primer interruptor, la fuente no se sincroniza. Si desactivas el segundo, tu Machine no leerá, redactará ni cambiará nada con esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente y ve a **Detalles**. Después, pulsa **Desconectar**. Dejará de leer, pero se conservará lo que ya haya importado.

En una Machine alojada, desconectar Google Meet, Google Tasks, Slack, Zoom, Stripe y Salesforce tarda uno o dos minutos. Si una cuenta de Google o Microsoft se comparte entre varias conexiones, aparece **Desconectar ↗** y se abre la página de configuración. Para Google Docs, Microsoft OneDrive, Teams y To Do aparece **Quitar ↗** y se abre la fila correspondiente.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Una cuenta de Google aparece una sola vez, aunque Google Meet o Docs tuviera su propio inicio de sesión. Cada cuenta aparece en su propio tipo: una cuenta de Google o Microsoft en **Correo**, y Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, aparecerán en **Inicios de sesión**. Si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un solo toque. Las contraseñas permanecen cifradas en tu Machine. Pulsa **Olvidar** para quitar un inicio de sesión.

Un sitio puede tener varias cuentas, por ejemplo, **Trabajo** y **Personal**. **Guardar como** empieza con la categoría de la propia tarea, y **Otro nombre…** te permite darle un nombre. La tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te lo pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiarla cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una categoría. Si cambias la categoría de un inicio de sesión, las tareas que lo usaban vuelven a preguntarte cuál elegir.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y aparece en el cuadro de diálogo, igual que cuando una tarea usa **Hazlo**. Inicia sesión allí y tu Machine avanzará hasta la exportación. Una línea indica qué tienes que hacer, por ejemplo, escribir la contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación. Tu Machine inicia el proceso una vez y abre el enlace automáticamente si el correo llega a un buzón conectado en un plazo de 10 minutos. Si no, te pedirá que confirmes y vuelvas a exportar. En el móvil, la vista se acerca al campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para completar el proceso manualmente. Tu Machine obtiene el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación 1Password en un ordenador y selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee desde allí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Después, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, ni escribe ni lee su contraseña maestra, y tampoco le muestra la página a la asistente. Tú escribes la contraseña directamente en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que llega: las revisiones recientes y lo que encontró en cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
