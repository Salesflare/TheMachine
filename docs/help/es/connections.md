---
title: Conexiones
area: connections
summary: Tus fuentes en un mismo sitio: cómo funciona cada una, cómo añadir otra o desconectarla.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f100e11c54c5b6e7
---
## Cómo funcionan

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si una fuente necesita tu atención, su tipo aparece primero. Cada fuente tiene una fila con su estado (Conectada, Esperando la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha llegado hace poco. Tócala para ver su ficha y **Detalles**.

Si una sincronización falla pero una posterior lo soluciona, se muestra en gris. Solo se muestra como problema el fallo más reciente, junto con la hora del próximo intento.

Cuando una fuente necesita que vuelvas a iniciar sesión, tu Machine te avisa una vez, dentro de tu horario laboral: «Gmail (sam@acme.com) necesita que vuelvas a iniciar sesión. No llega correo nuevo desde el mar., 22 de dic. a las 14:10». Abre el aviso para ir a **Reconectar**. Si sigue esperando después de 3 días, recibirás un recordatorio. Gmail y Google Calendar comparten inicio de sesión, así que recibirás un único mensaje.

Si el problema no depende de ti, como cuando un servicio no funciona o se alcanza un límite, tu Machine vuelve a intentarlo automáticamente. Al cabo de un día, aparece un mensaje en **Te necesita**. Las fuentes que no han recibido nada en 60 días o que has pausado solo aparecen aquí.

Un conector creado por tu Machine espera al menos un minuto entre lecturas normales. Puede leer más rápido si tiene más información que importar, y vuelve a su ritmo habitual si varias lecturas no encuentran nada nuevo. Si su código deja de funcionar, por ejemplo, después de una actualización, solo se detiene ese conector. En su ficha aparece **Hay que actualizar su código**. Pídele a The Machine por chat que lo arregle y volverá a leer automáticamente.

Los recuentos muestran todo lo que ha importado, incluido su [historial](history.md), lo que ha llegado en las últimas 24 horas y lo que aún no se ha revisado. En un calendario se cuentan los eventos.

Cada fuente lleva el nombre de su cuenta, tal como la identifica el servicio: tu dirección, un perfil de X, un espacio de trabajo de Slack o de quién es la cuenta de Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no lo indica ya. Si hay dos fuentes del mismo tipo con el mismo nombre, también se muestra cómo distinguirlas, como Slack o X, o la dirección del espacio de trabajo.

Cada fuente también explica en una línea qué importa y, si puede hacer cosas, que solo actúa cuando pulsas **Enviar** o das el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Analítica**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparecen opciones generales: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server importa reuniones, así que aparece en Calendario.

Cada tipo solo ofrece sus propias fuentes. En una Machine alojada, **Correo** también ofrece **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**, y todos los tipos terminan con **¿Falta alguna fuente? Pídela.** Mientras está abierto el formulario de una fuente, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece en la parte superior de **Conexiones** cuando tu Machine detecta un motivo para añadir una fuente. El motivo se explica en una línea: correo de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no terminó. La fuente también aparece en su propio grupo, marcada como **Sugerido**. Estos recuentos se hacen en tu Machine; no se envía nada fuera de ella. Nunca se sugiere una fuente que ya esté conectada.

Microsoft Teams aparece dos veces: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambas usan el mismo inicio de sesión de Microsoft, así que al conectar una, se conecta la otra.

La lista indica si ya has conectado una fuente y muestra su cuenta. Selecciónala para añadir otra junto a ella: su formulario lo indica y enlaza con la que ya tienes.

Introduce los datos que necesite, como una clave o una dirección, elige **Trabajo** con el nombre de la empresa o **Personal** (el correo y los calendarios solo te lo preguntan cuando la dirección no lo deja claro) y pulsa **Conectar**. Si es un sitio como LinkedIn o X, se abrirá el inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que tienes que introducir. Para los chats de Telegram y Signal, aparece un código QR que tienes que escanear.

Si se atasca el inicio de sesión de LinkedIn, elige **Usar el navegador de tu Machine** para continuar donde lo dejaste.

**Cancelar** detiene el proceso. ¿Te fuiste antes de terminar? Abre **Conexiones** de nuevo desde cualquier dispositivo y continuarás en el mismo paso. Cuando se conecte, tu Machine empezará a leer la fuente de inmediato y te mostrará cómo va la primera sincronización.

En una Machine alojada, las fuentes con inicio de sesión propio te permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Pulsa el botón para iniciar sesión, como **Iniciar sesión con Google**. La dirección o el espacio de trabajo con el que inicies sesión determina si es **Trabajo** o **Personal**. El formulario indica cuál es y muestra **Cambiar** al lado.

Si el inicio de sesión no indica de quién es la cuenta, como en WhatsApp o GitHub, elige **Trabajo**, con el nombre de tu empresa, o **Personal**. WhatsApp empieza en **Personal**. Si no se completa el inicio de sesión, **Reintentar** conserva tu elección e inicia sesión en la misma cuenta.

Después de iniciar sesión, este formulario muestra el resultado. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí su código.

Si LinkedIn o X todavía está esperando a que inicies sesión, la otra conexión seguirá mostrando su propio código o resultado. Pulsa **Atrás** en ese formulario para continuar con el inicio de sesión pendiente. Si intentas añadir otra fuente cuyo proceso de configuración también se ejecuta en tu Machine, te pedirá que termines o canceles la que está pendiente.

En tu propio ordenador, las mismas fuentes permiten iniciar sesión cuando tu Machine está vinculada a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otro método, como usar tu propia app o una clave.

**Reconectar** en una fuente abre el mismo formulario. **Reconectar** y **Terminar** en **Te necesita** hacen lo mismo. En tu propio ordenador, `assistant connect` permite hacer lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Cámbialo en **Detalles**: el menú incluye cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Deducido** significa que tu Machine lo ha determinado a partir de la dirección. Las tareas de trabajo esperan a que llegue un día laborable. En un Fleet de trabajo, tu equipo ve el [trabajo de clientes que compartes](team-graph.md). Lo personal se queda contigo.

El correo y los calendarios de Google y Microsoft lo deducen de la dirección cuando está claro: un proveedor de correo como Gmail o Outlook.com indica que es personal, mientras que el dominio de tu equipo indica que es de trabajo. Si la dirección incluye el nombre de una empresa que ya has conectado para trabajar, como acme.io junto a acme.com, se asigna a esa empresa.

Si no está claro, te lo pregunta una vez, justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante sus correos indican lo contrario, la tarea **Saca más partido a The Machine** te preguntará una vez si quieres cambiarlo.

## Permisos

Una fuente puede importar información (que se convierte en tareas), hacer cosas para tus tareas (leer un documento, enviar o responder mensajes, o cambiar algo después de que des el visto bueno) o ambas cosas. En **Detalles** hay un interruptor para cada permiso, con el nombre que usa cada fuente:

- Correo: **Leer correo** y **Enviar correos que apruebes**.
- Google Calendar: **Leer eventos** y **Añadir y modificar eventos que apruebes**. El segundo solo funciona cuando [el inicio de sesión puede escribir](google-calendar.md#what-it-can-do).
- Chats: **Enviar mensajes que apruebes**. Intercom: **Enviar respuestas que apruebes**.
- Docs y Notion: **Leer comentarios y publicaciones compartidas** (Notion: **Leer páginas y comentarios**) y **Abrir documentos y hacer cambios que apruebes** (Notion: **Abrir páginas y hacer cambios que apruebes**).
- Linear: **Leer incidencias** y **Añadir y actualizar incidencias que apruebes**.
- Todoist, TickTick, Microsoft To Do y Google Tasks: **Añadir y cerrar tareas**.
- Obsidian: **Editar notas que apruebes**.

Uno de los permisos siempre está activado. Para detener ambos, desconecta la fuente. Los chats, las apps de tareas y Obsidian solo tienen el segundo interruptor: siempre importan lo que reciben.

Si desactivas el primer interruptor, la fuente deja de sincronizarse. Si desactivas el segundo, tu Machine no leerá, redactará ni cambiará nada en ella. En Obsidian, **Editar notas que apruebes** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente, **Detalles** y luego **Desconectar**. Dejará de leerla. Lo que ya haya importado se conserva. Hay dos excepciones, que también se indican en la ventana: las notas de una bóveda de Obsidian se eliminan de tu Machine, igual que la copia que guarda de tus chats de Telegram o Signal.

Para eliminar también esos datos, elige **Desconectar y eliminar sus datos** o, más adelante, **Eliminar datos** en **Desconectado hace poco**. Primero te indica cuántos mensajes y tareas se eliminarán. Una tarea que también dependa de otra conexión o que hayas creado tú conserva el título y los archivos que añadiste. Se eliminan el texto, el borrador y los resultados, pero se conserva un borrador que hayas modificado o aprobado.

Lo aprendido se conserva si también lo has dicho en otro sitio: en otra tarea, en un chat o en un mensaje que siga ahí. Google Docs que se lean con una cuenta de Gmail dejan de hacerlo al desconectarla, pero conservan lo que ya importaron hasta que elijas **Eliminar datos** también para ellos.

Nada cambia en la cuenta ni en lo que hayas compartido con un Fleet de trabajo. Una copia de seguridad se conserva en tu Machine durante 7 días y después también se elimina.

Las copias de seguridad anteriores aún contienen esos datos: si restauras una, vuelven a aparecer y se eliminan otra vez cuando se haga la siguiente copia de seguridad nocturna. Si vuelves a conectar la cuenta, se volverán a leer los últimos días.

Si hay muchos mensajes, puede tardar una hora. Tu Machine sigue trabajando y continúa después de reiniciarse.

En una Machine alojada, desconectar Google Meet, Google Tasks, Slack, Zoom, Stripe o Salesforce tarda uno o dos minutos. Para una cuenta de Google o Microsoft, que pueden compartir varias conexiones, aparece **Desconectar ↗**, que abre la página de configuración. Google Docs, Microsoft OneDrive, Teams y Microsoft To Do muestran **Quitar ↗**, que abre su propia fila en esa página.

**Desconectado hace poco** muestra las conexiones cuyos datos siguen aquí y las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que eliminaste en los últimos 30 días.

Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Una cuenta de Google aparece una sola vez, aunque Google Meet o Google Docs tuvieran un inicio de sesión propio. Cada una aparece bajo su propio tipo: una cuenta de Google o Microsoft en **Correo**, y Slack en **Chat**.

## Inicios de sesión guardados

Para sitios como LinkedIn o X, marca **Guardar para la próxima vez** cuando inicies sesión. Después, **Inicios de sesión** mostrará esas cuentas y, si un sitio cierra la sesión de tu Machine, podrás volver a iniciarla con un solo toque. Las contraseñas se guardan cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, como **Trabajo** y **Personal**. **Guardar como** empieza por el lado correspondiente a la tarea, y **Otro nombre…** te permite ponerle el nombre que quieras. Una tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, el cuadro de diálogo te preguntará una vez y lo recordará para esa tarea.

**Inicios de sesión** muestra cada sitio una vez, con sus cuentas debajo: el nombre de usuario y un menú con su tipo. Puedes cambiar el tipo cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias el tipo, una tarea que usaba ese inicio de sesión volverá a preguntarte cuál elegir.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Gestor de contraseñas de Google**: se abre su página de exportación en el navegador de tu Machine, dentro del cuadro de diálogo, como cuando haces una tarea con **Hazlo**. Inicia sesión ahí y tu Machine continuará hasta la exportación. Un mensaje te indicará qué tienes que hacer, como escribir tu contraseña maestra. LastPass envía por correo un enlace para confirmar la exportación: tu Machine inicia el proceso una vez, abre el enlace cuando llega a un buzón conectado dentro de los siguientes 10 minutos y, si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se acerca a la zona donde tienes que escribir. Si la página no tiene el aspecto esperado, se mostrarán los pasos para terminar manualmente. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la app de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene la sesión iniciada en tu Machine, lee desde ahí (y lo mismo con `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando hayas terminado.

Después, marca los inicios de sesión que quieras conservar. Tu Machine nunca inicia sesión por ti en tu gestor de contraseñas, nunca escribe ni lee tu contraseña maestra y nunca muestra la página a la asistente: tú escribes la contraseña en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y puerto. No se usa en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que recibe: las revisiones recientes y lo que encontró cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
