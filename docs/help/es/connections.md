---
title: Conexiones
area: connections
summary: Tus fuentes, todas en un mismo lugar: consulta su estado, añade una o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b647e26b49b1ff89
---
## Cómo están

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si un tipo tiene una fuente que te necesita, se abre primero. Cada fuente aparece en una fila: indica su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y qué ha recibido últimamente. Tócala para ver su tarjeta y **Detalles**.

Si una sincronización falla, pero otra posterior lo soluciona, se muestra en gris. Solo se señala como problema el último intento si ha fallado, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido si tiene más contenido que traer. Si varias lecturas no encuentran nada nuevo, vuelve a su ritmo habitual. Si su código deja de funcionar, por ejemplo, tras una actualización, solo se detiene ese conector. En su tarjeta aparece **Hay que actualizar su código**: pídele a The Machine en el chat que lo arregle y volverá a leer por su cuenta.

Los recuentos muestran todo lo que ha traído, incluido su [historial](history.md), lo que ha llegado en las últimas 24 horas y lo que aún no se ha revisado. En un calendario se cuentan los eventos.

Cada fuente lleva el nombre de la cuenta, tal como la llama el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el propio nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra el dato que las distingue, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también explica en una línea qué incorpora y, si puede hacer cosas, que solo actúa cuando pulsas **Enviar** o le das el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparece una opción para otros casos: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee reuniones, así que está en Calendario.

Cada tipo muestra solo sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y todos los tipos terminan con **¿Falta una fuente? Pídela.** Cuando el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece encima de **Conexiones** cuando tu Machine detecta un motivo para añadir una fuente. El motivo se explica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Este recuento se hace en tu Machine; no se envía nada fuera. Las fuentes conectadas nunca se sugieren.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas usan el mismo inicio de sesión de Microsoft, así que al conectar una también se conecta la otra.

Si ya has conectado una fuente, se indica en la lista junto con su cuenta. Selecciónala para añadir otra al lado: el formulario lo indica y enlaza con la que ya tienes.

Completa los datos necesarios, como una clave o una dirección, elige **Trabajo** y la empresa correspondiente o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo deja claro) y pulsa **Conectar**. Si es un sitio como LinkedIn o X, se abre su inicio de sesión en el navegador de tu Machine y el proceso continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir, y Telegram y Signal muestran un código QR para escanear.

Si el inicio de sesión de LinkedIn se queda bloqueado, elige **Usa el navegador de tu Machine** para continuar desde donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás en el mismo paso. Una vez conectada, tu Machine empieza a leer la fuente de inmediato y muestra el estado de la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde se muestra el resultado. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X todavía espera a que inicies sesión, la otra conexión sigue mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para volver al inicio de sesión pendiente. Si intentas añadir otra fuente que también configura todo desde tu Machine, te pedirá que termines o canceles la que está pendiente.

En tu propio ordenador, esas mismas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar** en una fuente y en **Te necesita** abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo, para una empresa que indiques, o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Estimado** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft se clasifican según la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es Personal; el dominio de tu equipo es Trabajo. Si una dirección incluye el nombre de una empresa que ya has conectado para el trabajo, como acme.io junto a acme.com, se asigna a esa empresa.

Si no está claro, se te pregunta una vez, justo después de iniciar sesión. **Cambiar** permite elegirlo. Si más adelante un correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede incorporar contenido (que se convierte en tareas), realizar acciones para tus tareas (leer un documento, o enviar, responder o cambiar algo cuando le des el visto bueno), o ambas cosas. En **Detalles** hay un interruptor para cada permiso, con el texto propio de cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los permisos siempre está activado. Para detener ambos, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: siempre se incorpora lo que reciben.

Si desactivas el primer interruptor, no se sincroniza. Si desactivas el segundo, tu Machine nunca lee, prepara borradores ni modifica nada en esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente y selecciona **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya incorporado se queda. En una Machine alojada, Google Meet, Google Tasks, Slack, Zoom, Stripe y Salesforce tardan uno o dos minutos en desconectarse. Una cuenta de Google o Microsoft que compartan varias conexiones muestra **Desconectar ↗**. Al pulsarlo, se abre la página de configuración.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que hayas quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Una cuenta de Google aparece una sola vez, aunque Google Meet o Docs tuviera su propio inicio de sesión. Cada cuenta aparece en su tipo correspondiente: una cuenta de Google o Microsoft en **Correo**, Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** cuando inicies sesión. Después, **Inicios de sesión** los muestra y, cuando un sitio cierre la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas se mantienen cifradas en tu Machine. **Olvidar** elimina un inicio de sesión.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la opción de trabajo o personal de la propia tarea, y **Otro nombre…** permite ponerle el nombre que quieras. La tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, un cuadro de diálogo te preguntará una vez y recordará tu elección para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su clasificación. Puedes cambiarla cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si una tarea usaba ese inicio de sesión, volverá a elegirlo cuando cambies su clasificación.

**Importar** permite importar inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y aparece directamente en el cuadro de diálogo, como ocurre con **Hazlo** en una tarea. Inicia sesión y tu Machine avanzará hasta la exportación. Una línea indica qué te falta hacer, como escribir la contraseña maestra. LastPass envía un enlace por correo para confirmar la exportación: tu Machine la inicia una vez, abre el enlace automáticamente si el correo llega a un buzón conectado en menos de 10 minutos y, si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminar manualmente. Tu Machine obtiene el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo leerá desde allí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas, nunca escribe ni lee su contraseña maestra y nunca le muestra la página a la asistente: escribe tú misma la contraseña en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y el mismo puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine el contenido que llega: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, con información sobre lo que lee y lo que puede enviar.
