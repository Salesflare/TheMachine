---
title: Conexiones
area: connections
summary: Tus fuentes en un solo lugar: consulta cómo va cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f500a88455b30ef0
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesita. Cada fuente aparece en una fila: su estado (Conectada, A la espera de la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido hace poco. Tócala para abrir su ficha y **Detalles**.

Si una sincronización posterior compensa un error, se muestra en gris. Solo aparece como problema el error más reciente, junto con la fecha del próximo intento.

Los recuentos muestran todo lo que ha recibido, incluido su [historial](history.md), lo que ha recibido en las últimas 24 horas y lo que aún no se ha revisado. En el caso de los calendarios, se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal como la nombra el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el identificador si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra lo que las distingue, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué recibe y, si puede realizar acciones, que solo las lleva a cabo después de que pulses **Enviar** o des tu visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparecen las opciones generales: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee las reuniones, por eso está en Calendario.

Cada tipo solo ofrece sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente esté abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece encima de **Conexiones** cuando tu Machine detecta un motivo para recomendar una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se terminó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Estos datos se cuentan en tu Machine, no sale nada de ella. Nunca se sugieren fuentes conectadas.

Microsoft Teams aparece dos veces: en **Chat**, para los chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de las reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que, al conectar una, se conecta la otra.

Si ya has conectado una fuente, aparece en la lista junto con su cuenta. Selecciónala para añadir otra al lado. El formulario lo indica y enlaza con la que ya tienes.

Rellena los datos que necesite, como una clave o una dirección, elige **Trabajo** con el nombre de la empresa o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo indica) y pulsa **Conectar**. En sitios como LinkedIn o X, se abre el inicio de sesión en el navegador de tu Machine y el proceso continúa automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código para introducir; los chats de Telegram y Signal, un código QR para escanear.

**Cancelar** interrumpe la conexión. ¿Te has ido antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo y continuarás desde el mismo paso. Una vez conectada, tu Machine empieza a leer la fuente de inmediato y muestra cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás al formulario, que muestra cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu teléfono Android también muestran aquí sus códigos.

En tu propio ordenador, estas fuentes permiten iniciar sesión cuando hayas vinculado tu Machine a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar**, tanto en una fuente como en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo, para una empresa que indiques, o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Inferido** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft deducen la clasificación a partir de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es personal; el dominio de tu equipo es de trabajo. Si no está claro, te preguntan una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede recibir información (que se convierte en tareas), hacer cosas para tus tareas (leer un documento, o enviar, responder o cambiar algo después de que des tu visto bueno) o ambas cosas. **Detalles** incluye un interruptor para cada opción, con el texto específico de la fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Documentos y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer comentarios y menciones**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los interruptores siempre está activado. Para detener ambas opciones, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: siempre se recibe lo que envían.

Si desactivas el primer interruptor, la fuente no se sincroniza. Si desactivas el segundo, tu Machine nunca lee, prepara borradores ni cambia nada en esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente y selecciona **Detalles** y, después, **Desconectar**. Dejará de leerla. Lo que ya haya recibido se conserva. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Las cuentas de Google aparecen una sola vez, también cuando Google Meet o Docs tenían su propio inicio de sesión. Cada cuenta aparece en su tipo: las de Google o Microsoft en **Correo** y las de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** muestra esas cuentas y, cuando un sitio cierra la sesión de tu Machine, esta vuelve a iniciarla con un solo toque. Las contraseñas se guardan cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza por el lado de la tarea, y **Otro nombre…** te permite ponerle tu propio nombre. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te pregunta una vez y recuerda la respuesta para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su clasificación. Puedes cambiarla cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la clasificación, la tarea que usaba ese inicio de sesión vuelve a preguntarte cuál usar.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: se abre su página de exportación en el navegador de tu Machine, dentro del cuadro de diálogo, igual que con **Hazlo** en una tarea. Inicia sesión y tu Machine seguirá hasta la opción de exportación. Una línea indica qué tienes que hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine inicia el proceso una vez, abre el enlace automáticamente cuando llega a un buzón conectado en un plazo de 10 minutos y, si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminar manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación de 1Password en un ordenador y, después, elige ese archivo. Si `op` de 1Password tiene la sesión iniciada en tu Machine, esta lo lee desde allí (también `lpass` de LastPass).
- **Desde un archivo exportado**: un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Después, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee tu contraseña maestra y nunca muestra la página a la asistente. Escribes la contraseña directamente en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que ha encontrado cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
