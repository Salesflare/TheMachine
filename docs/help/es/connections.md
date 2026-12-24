---
title: Conexiones
area: connections
summary: Tus fuentes en un mismo sitio: consulta cómo va cada una, añade otra o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 8e318965ad361eb8
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesite. Cada fuente aparece en una fila: indica cómo va (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y qué ha recibido últimamente. Tócala para ver su tarjeta y **Detalles**.

Si una sincronización falla y otra posterior lo soluciona, el fallo aparece en gris. Solo se muestra como problema el fallo más reciente, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre las lecturas habituales. Puede leer más rápido cuando tiene más contenido que importar, y vuelve a su ritmo habitual si varias lecturas no encuentran nada nuevo. Si su código deja de funcionar, por ejemplo, después de una actualización, solo se detiene ese conector. En su tarjeta aparece **Hay que actualizar su código**: pídele a The Machine por el chat que lo arregle y volverá a leer por su cuenta.

Los recuentos muestran todo lo que ha importado, también su [historial](history.md), lo que ha llegado en las últimas 24 horas y lo que aún no se ha revisado. Los calendarios cuentan sus eventos.

Cada fuente lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o la persona titular de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra cómo distinguirlas, por ejemplo, Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué importa y, si puede actuar, que solo lo hará cuando pulses **Enviar** o le des el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no tienes ninguna conectada. Las opciones generales aparecen al final: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server importa reuniones, así que aparece en Calendario.

Cada tipo solo ofrece sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para recomendar una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración sin terminar. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Estos recuentos se hacen en tu Machine: no sale nada de ella. Las fuentes conectadas nunca aparecen como sugerencias.

Microsoft Teams aparece dos veces: en **Chat**, para los chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de las reuniones. Ambas usan el mismo inicio de sesión de Microsoft, así que al conectar una también se conecta la otra.

La lista indica si ya has conectado una fuente y muestra su cuenta. Selecciónala para añadir otra junto a ella: su formulario lo indica y enlaza a la que ya tienes.

Introduce los datos necesarios, como una clave o una dirección, elige **Trabajo** y la empresa correspondiente o **Personal** (el correo y los calendarios solo preguntan si la dirección no lo deja claro) y pulsa **Conectar**. Si se trata de un sitio como LinkedIn o X, se abrirá la página de inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando inicies sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir. Telegram y Signal muestran un código QR que debes escanear.

Si se bloquea el inicio de sesión de LinkedIn, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Vuelve a abrir **Conexiones** desde cualquier dispositivo para continuar desde el mismo paso. Una vez conectada, tu Machine empezará a leer la fuente enseguida y te mostrará cómo va la primera sincronización.

En una Machine alojada, las fuentes que requieren iniciar sesión lo hacen aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde verás cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X siguen esperando a que inicies sesión, la otra conexión seguirá mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente que también configura la conexión en tu Machine, tendrás que terminar o detener la que está pendiente.

En tu propio ordenador, las mismas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta: la primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra forma, como usar tu propia aplicación o una clave.

Al pulsar **Reconectar** en una fuente se abre el mismo formulario. Lo mismo ocurre con **Reconectar** y **Terminar** en **Te necesita**. En tu propio ordenador, `assistant connect` hace lo mismo desde el terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo, para una empresa que indiques, o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Adivinado** significa que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft toman esta clasificación de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com es Personal; el dominio de tu equipo es Trabajo. Si la dirección incluye el nombre de una empresa que ya has conectado para trabajar, como acme.io junto a acme.com, se asigna a esa empresa.

Si no, te pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante el correo indica que debería ser la otra opción, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarla.

## Permisos

Una fuente puede importar contenido, que se convierte en tareas; hacer cosas para tus tareas, como leer un documento o enviar, responder o cambiar algo después de que des tu visto bueno; o ambas cosas. En **Detalles** hay un interruptor para cada opción, con el nombre propio de cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los interruptores siempre está activado. Para detener ambas opciones, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: todo lo que importan se recibe siempre.

Si desactivas el primer interruptor, no se sincroniza. Si desactivas el segundo, tu Machine nunca leerá, redactará ni modificará nada con esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente, pulsa **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva.

En una Machine alojada, la desconexión tarda uno o dos minutos en Google Meet, Google Tasks, Slack, Zoom, Stripe y Salesforce. Las cuentas de Google o Microsoft que pueden compartirse entre varias conexiones muestran **Desconectar ↗**, que abre la página de configuración. Google Docs, Microsoft OneDrive, Teams y To Do muestran **Quitar ↗**, que abre la fila correspondiente en esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Una cuenta de Google aparece una sola vez, incluso si Google Meet o Docs tenían su propio inicio de sesión. Cada cuenta aparece en su tipo: las cuentas de Google o Microsoft en **Correo** y Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** muestra esos sitios y, si alguno cierra la sesión de tu Machine, podrás volver a iniciarla con un toque. Las contraseñas permanecen cifradas en tu Machine. **Olvidar** elimina un inicio de sesión.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la opción correspondiente a la tarea, y **Otro nombre…** permite asignarle un nombre. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiarla cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría, la próxima vez que una tarea use ese inicio de sesión te pedirá que elijas de nuevo.

**Importar** permite importar inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y aparece en el propio cuadro de diálogo, igual que cuando una tarea te pide que pulses Hazlo. Inicia sesión allí y tu Machine continuará hasta la exportación. Una línea te indica qué te queda por hacer, como escribir tu contraseña maestra. LastPass envía un enlace por correo para confirmar la exportación: tu Machine la inicia una vez y abre el enlace cuando el correo llega a un buzón conectado, siempre que lo haga en menos de 10 minutos. Si no, te pide que confirmes y exportes de nuevo. En el móvil, la vista se amplía hasta el campo donde debes escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminar manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación de 1Password en un ordenador y selecciónalo. Si has iniciado sesión en `op` de 1Password en tu Machine, lo importará desde allí (también con `lpass` de LastPass).
- **Desde un archivo exportado**: usa un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Luego, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión en el gestor de contraseñas por ti, escribe ni lee tu contraseña maestra, ni muestra la página a la asistente: escribe tú la contraseña en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró en cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
