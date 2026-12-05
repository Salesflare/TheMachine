---
title: Conexiones
area: connections
summary: Tus fuentes, todas en un mismo sitio: consulta su estado, añade una nueva o desconecta una.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 4487bbfae48b07fc
---
## Cómo van

La pestaña **Conexiones** muestra tus fuentes por tipo, con **Inicios de sesión** y **Revisiones** debajo de una línea. En el móvil, toca un tipo para abrirlo y **Conexiones** para volver. Si un tipo tiene una fuente que te necesita, aparece primero. Cada fuente aparece en una fila con su estado (Conectada, A la espera de la primera sincronización, Reconectando automáticamente o Necesita tu ayuda) y lo que ha recibido últimamente. Tócala para ver su ficha y **Detalles**.

Si una sincronización posterior ha compensado un error, este aparece en gris. Solo se muestra como problema el error más reciente, junto con la fecha del próximo intento.

El recuento incluye todo lo que ha recibido, también su [historial](history.md), lo que ha llegado en las últimas 24 horas y lo que aún no se ha revisado. En el caso de un calendario, cuenta los eventos.

Cada fuente lleva el nombre que el servicio da a la cuenta: tu dirección, un perfil de X, un espacio de trabajo de Slack o la persona a la que pertenece Signal o Telegram. Debajo del nombre aparece primero **Trabajo** o **Personal**, además de la dirección o el nombre de usuario si el nombre no los incluye. Si hay dos fuentes del mismo tipo con el mismo nombre, también se indica cómo distinguirlas, por ejemplo, Slack o X, o la dirección del espacio de trabajo.

Cada fuente también indica en una línea qué trae y, si puede actuar, que solo lo hace cuando pulsas **Enviar** o das el visto bueno.

## Añadir una fuente

Abre un tipo (**Correo**, **Calendario**, **Chat**, **Reuniones**, **Documentos y archivos**, **Clientes**, **Proyectos y tareas**, **Código**, **Otras**) y elige una fuente en **Añadir otro**, o debajo de la lista si aún no hay ninguna conectada. Al final aparece una opción para cualquier otra fuente: **Otro correo** en Correo, y **Enlace de calendario (ICS)** y **Otro calendario** en Calendario. Exchange Server lee las reuniones, por eso está en Calendario.

Cada tipo solo ofrece sus propias fuentes. En una Machine alojada, **Correo** también incluye **Conectar Google**, **Conectar Microsoft** y **Conectar otro correo**. Al final de cada tipo aparece **¿Falta una fuente? Pídela.** Mientras el formulario de una fuente está abierto, solo se muestran el formulario y **Atrás**.

**Sugerido para ti** aparece al principio de **Conexiones** cuando tu Machine detecta un motivo para recomendarte una fuente. El motivo se indica en una línea: correos de Stripe, reuniones de Zoom en tu calendario, mensajes con enlaces a Google Docs o una configuración que no se completó. La fuente también sigue apareciendo en su grupo, marcada como **Sugerido**. El recuento se hace en tu Machine; no sale de ella. Una fuente conectada nunca aparece como sugerencia.

Microsoft Teams aparece en dos sitios: en **Chat**, para sus chats, y en **Reuniones**, como **Reuniones de Teams**, para las notas de sus reuniones. Ambos usan el mismo inicio de sesión de Microsoft, así que al conectar uno también se conecta el otro.

La lista indica si ya has conectado una fuente y muestra su cuenta. Selecciónala para añadir otra junto a ella: el formulario lo indica y enlaza con la que ya tienes.

Introduce los datos que necesite, como una clave o una dirección, elige **Trabajo** y el nombre de la empresa, o **Personal** (en el caso del correo y los calendarios, solo te lo pregunta si la dirección no lo deja claro) y pulsa **Conectar**. Si es un sitio como LinkedIn o X, se abrirá su inicio de sesión en el navegador de tu Machine y el proceso continuará automáticamente cuando hayas iniciado sesión. GitHub, WhatsApp y Codex muestran un código que debes introducir. Para los chats de Telegram y Signal, muestran un código QR que debes escanear.

**Cancelar** detiene el proceso. ¿Te has ido antes de terminar? Vuelve a abrir **Conexiones** en cualquier dispositivo para continuar desde el mismo paso. Una vez conectada, tu Machine empezará a leer la fuente enseguida y te mostrará cómo va la primera sincronización.

En una Machine alojada, las fuentes que tienen su propio inicio de sesión te permiten iniciar sesión aquí mismo: Google, Microsoft (Outlook, OneDrive y Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce y Trello.

Elige **Trabajo** o **Personal** y pulsa el botón de inicio de sesión correspondiente, como **Iniciar sesión con Google**. Volverás a este formulario, donde verás cómo ha ido. GitHub, WhatsApp, Codex, los chats de Telegram y tu móvil Android también muestran aquí sus códigos.

En tu propio ordenador, estas fuentes inician sesión cuando tu Machine está vinculada a tu cuenta. La primera vez, pulsa **Vincular esta Machine**. Algunas también ofrecen otra opción, como usar tu propia aplicación o una clave.

**Reconectar**, tanto en una fuente como en **Te necesita**, abre el mismo formulario. En tu propio ordenador, `assistant connect` hace lo mismo desde un terminal.

## Trabajo o personal

Cada fuente se clasifica como de trabajo (para una empresa que indiques) o personal. Puedes cambiarlo en **Detalles**: el menú muestra cada una de tus empresas, **Personal** y **Trabajo, otra empresa…**. **Estimado** indica que tu Machine lo ha deducido a partir de la dirección. Las tareas de trabajo esperan a tus días laborables.

El correo y los calendarios de Google y Microsoft toman esta categoría de la dirección cuando está claro: un proveedor de correo como Gmail u Outlook.com se considera personal; el dominio de tu empresa, de trabajo. Si no está claro, te pregunta una vez justo después de iniciar sesión. **Cambiar** te permite elegirlo. Si más adelante los correos indican que la categoría debería ser otra, la tarea de **Saca más partido a The Machine** te preguntará una vez si quieres cambiarla.

## Funciones

Una fuente puede traer señales (lo que llega se convierte en tareas), hacer cosas por tus tareas (leer un documento o enviar, responder o cambiar algo cuando des tu visto bueno), o ambas cosas. Si hace ambas, **Detalles** incluye un interruptor para cada opción: **Trae señales** y **Puede hacer cosas**. Una tiene que estar activada. Para desactivar ambas, desconecta la fuente. Los chats, Todoist, Microsoft To Do, Google Tasks y Obsidian solo tienen **Puede hacer cosas**.

Si desactivas **Trae señales**, la fuente no se sincroniza. Si desactivas **Puede hacer cosas**, tu Machine nunca lee, redacta ni cambia nada con ella. En Obsidian, **Puede hacer cosas** está desactivado hasta que lo actives.

## Quitar una fuente

Abre la fuente, pulsa **Detalles** y luego **Desconectar**. Dejará de leerla. Lo que ya haya recibido se conservará. En una Machine alojada, si el inicio de sesión de una fuente se gestiona desde tu página de configuración (Google, Microsoft, Google Meet, Slack, Zoom, Stripe y Salesforce), aparecerá **Desconectar ↗** para abrir esa página.

**Desconectado hace poco** muestra las cuentas de Google, Microsoft, Zoom, Slack, Stripe y Salesforce que has quitado en los últimos 30 días, y cuándo las quitaste. Hasta que el servicio lo confirme, aparece como Pendiente y se sigue intentando. Una cuenta de Google aparece una sola vez, aunque Google Meet o Docs tuvieran su propio inicio de sesión. Cada cuenta aparece en su tipo correspondiente: una cuenta de Google o Microsoft en **Correo**, y una de Slack en **Chat**.

## Inicios de sesión guardados

En sitios como LinkedIn o X, marca **Guardar para la próxima vez** al iniciar sesión. Después, **Inicios de sesión** muestra las cuentas guardadas y, si un sitio cierra la sesión de tu Machine, esta volverá a iniciarla con un toque. Las contraseñas se mantienen cifradas en tu Machine. **Olvidar** elimina una cuenta.

Un sitio puede tener varias cuentas, por ejemplo, **Trabajo** y **Personal**. **Guardar como** empieza por la categoría de la tarea, y **Otro nombre…** te permite asignarle un nombre. La tarea inicia sesión con la cuenta que le corresponde. Si no está claro cuál es, un cuadro de diálogo te lo pregunta una vez y lo recuerda para esa tarea.

**Inicios de sesión** muestra cada sitio una sola vez, con sus cuentas debajo: el nombre de usuario y un menú con su categoría. Puedes cambiarla desde ahí cuando quieras. Los inicios de sesión guardados antes de que existieran las cuentas muestran **¿Trabajo o personal?** hasta que elijas una opción. Si cambias la categoría de un inicio de sesión que ya usaba una tarea, tendrás que elegir de nuevo.

**Importar** añade inicios de sesión desde un gestor de contraseñas. Elige uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la página de exportación se abre en el navegador de tu Machine y aparece directamente en el cuadro de diálogo, igual que al pulsar Hazlo en una tarea. Inicia sesión ahí y tu Machine avanzará hasta la exportación. Una línea te indica qué te queda por hacer, como escribir la contraseña maestra. LastPass te envía un enlace por correo para confirmar la exportación: tu Machine la inicia una vez y abre el enlace cuando el correo llega a un buzón conectado en un plazo de 10 minutos. Si no, te pide que confirmes y vuelvas a exportar. En el móvil, la vista se amplía hasta el lugar donde tienes que escribir. Si la página no tiene el aspecto esperado, se muestran los pasos para terminarlo a mano. Tu Machine recoge el archivo, lo lee una vez y lo elimina.
- **1Password**: exporta un CSV desde la aplicación de 1Password en un ordenador y luego selecciona ese archivo. Si `op` de 1Password tiene una sesión iniciada en tu Machine, lo lee desde allí (también con `lpass` de LastPass).
- **Desde un archivo exportado**: un CSV de 1Password, LastPass, Bitwarden o Chrome. Elimínalo cuando termines.

Después, marca cuáles quieres conservar. Tu Machine nunca inicia sesión en tu gestor de contraseñas por ti, nunca escribe ni lee su contraseña maestra y nunca le muestra la página a la asistente: escribes la contraseña tú mismo en la página.

Un inicio de sesión guardado solo se usa en su propia dirección web: el mismo sitio, `https` y el mismo puerto. Nunca en una dirección parecida ni en otro subdominio.

## Revisiones

**Revisiones** muestra cómo lee tu Machine lo que llega: las revisiones recientes y lo que ha encontrado cada una. Consulta [Sin tareas nuevas](reviews-paused.md).

Cada conexión tiene su propio artículo en esta sección, donde se explica qué lee y qué puede enviar.
