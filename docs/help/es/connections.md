---
title: Conexiones
area: connections
summary: Todas tus fuentes en un mismo sitio: consulta su estado, añade una o desconéctala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 7c198b338b3d385a
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Primero se abre el tipo que tenga una fuente que te necesite. Cada fuente aparece en una fila: su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido últimamente. Tócala para ver su ficha y **Detalles**.

Si una sincronización falla, pero otra posterior lo soluciona, el fallo aparece en gris. Solo se muestra como problema el fallo más reciente, junto con la hora del próximo intento.

Un conector creado por tu Machine espera al menos un minuto entre las lecturas normales. Puede leer más rápido cuando tiene más información que recopilar. Si en varias lecturas no encuentra nada nuevo, vuelve a su ritmo habitual. Si su código deja de funcionar, por ejemplo, después de una actualización, solo deja de funcionar ese conector. En su ficha aparece **Hay que actualizar su código**. Pídele a The Machine por el chat que lo arregle y volverá a leer por sí solo.

El recuento incluye todo lo que ha recopilado, también su [historial](history.md), lo que ha recibido en las últimas 24 horas y lo que aún no se ha revisado. En el caso de los calendarios, se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o la persona a la que pertenece la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, y luego la dirección o el nombre de usuario, si no se indica ya en el nombre. Si hay dos fuentes del mismo tipo con el mismo nombre, también se indica qué las diferencia, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué datos recopila y, si puede realizar acciones, que solo las realiza después de que pulses **Enviar** o des tu visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparecen las opciones genéricas: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server se usa para leer reuniones, así que aparece en Calendario.

Cada tipo solo muestra sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para recomendarte una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. El recuento se hace en tu Machine; no se envía nada fuera de ella. Nunca se sugieren fuentes ya conectadas.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas opciones usan el mismo inicio de sesión de Microsoft, así que al conectar una se conecta también la otra.

Si ya has conectado una fuente, aparece en la lista junto con su cuenta. Selecciónala para añadir otra junto a ella: su formulario lo indica y enlaza con la que ya tienes.

Rellena los datos necesarios, como una clave o una dirección, elige **Trabajo** con el nombre de la empresa o **Personal** (en el caso del correo y los calendarios, solo se pregunta si la dirección no lo deja claro) y pulsa **Conectar**. En sitios como LinkedIn o X, se abre el inicio de sesión en el navegador de tu Machine. El proceso continúa por sí solo cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir. Los chats de Telegram y Signal muestran un código QR que debes escanear.

Si se bloquea el inicio de sesión de LinkedIn, elige **Usa el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Abre **Conexiones** de nuevo, desde cualquier dispositivo, y el proceso continuará donde lo dejaste. Una vez conectada la fuente, tu Machine empieza a leerla de inmediato y muestra cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión permiten iniciarlo aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión, como **Iniciar sesión con Google**. Volverás a este formulario, donde verás cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X todavía espera a que inicies sesión, la otra conexión sigue mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente que también se configura en tu Machine, te pedirá que termines o detengas la que está pendiente.

En tu ordenador, estas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otro método, como usar tu propia aplicación o una clave.

**Reconectar**, tanto en una fuente como en **Te necesita**, abre el mismo formulario. En tu ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiar esta clasificación en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. «Deducido» significa que tu Machine lo ha determinado a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

En el correo y los calendarios de Google y Microsoft, la clasificación se determina a partir de la dirección cuando está claro: un proveedor de correo como Gmail o Outlook.com se considera personal; el dominio de tu equipo, de trabajo. Si la dirección incluye el nombre de una empresa que ya has conectado para el trabajo, como acme.io junto a acme.com, se asigna a esa empresa.

Si no está claro, se te pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegir la clasificación. Si más adelante los correos indican que debería ser la otra, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarla.

## Permisos

Una fuente puede recibir información (que se convierte en tareas), realizar acciones para tus tareas (leer un documento, enviar una respuesta o modificar algo después de que des tu visto bueno), o ambas cosas. **Detalles** incluye un interruptor para cada permiso, con el texto propio de cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**.
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los interruptores siempre está activado. Para detener ambos permisos, desconecta la fuente. Los chats, las aplicaciones de tareas y Obsidian solo tienen el segundo interruptor: siempre se recibe la información que recopilan.

Si desactivas el primer interruptor, la fuente deja de sincronizarse. Si desactivas el segundo, tu Machine no leerá, redactará ni modificará nada con esa fuente. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente y selecciona **Detalles** y luego **Desconectar**. Dejará de leer. Lo que ya había recopilado se conserva. En una Machine alojada, las fuentes cuyo inicio de sesión se gestiona desde la página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce) muestran **Desconectar ↗**, que abre esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece el estado Pendiente y se sigue intentando. Las cuentas de Google solo aparecen una vez, aunque Google Meet o Docs tuvieran su propio inicio de sesión. Cada cuenta aparece en su tipo: las de Google o Microsoft en **Correo**, y las de Slack en **Chat**.

## Inicios de sesión guardados

Para sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** muestra las cuentas guardadas. Si un sitio cierra la sesión de tu Machine, esta volverá a iniciarla con un solo toque. Las contraseñas se guardan cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza con la clasificación de la propia tarea, y **Otro nombre…** te permite elegir un nombre. Las tareas inician sesión con la cuenta que les corresponde. Si no está claro cuál usar, el cuadro de diálogo te pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su clasificación. Puedes cambiarla ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la clasificación de una cuenta que usó una tarea, la tarea volverá a preguntarte cuál usar.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: se abre la página de exportación en el navegador de tu Machine, directamente en el cuadro de diálogo, igual que cuando una tarea ejecuta **Hazlo**. Inicia sesión allí y tu Machine continuará con la exportación. Una línea te indica qué te queda por hacer, como introducir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine la inicia una vez y abre el enlace automáticamente cuando el correo llega a un buzón conectado en un plazo de 10 minutos. Si no, te pedirá que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el campo donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminar manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un archivo CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee desde allí (también con `lpass` de LastPass).
- **Desde un archivo exportado**: importa un archivo CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas, nunca escribe ni lee tu contraseña maestra y nunca muestra la página a la asistente. Introduce tú la contraseña en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
