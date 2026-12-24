---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: bcce58e2784dc22c
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta para su organización, no como persona, también después de que escribas a esa dirección.

Alguien aparece en la lista cuando se conoce su nombre. Un chat cuyo remitente aún no tiene nombre se queda en **Bandeja de entrada** y aparece en **Personas** cuando se conoce el nombre; nunca se usa el nombre del propio servicio (LinkedIn, Slack) como si fuera el suyo.

## Página de una persona

El enlace de arriba te lleva al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o **Personas** si la abriste desde la lista de Personas. Es igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estás en contacto con esa persona ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que posee o editó por última vez, del más reciente al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros lugares donde hablas con esa persona. **Slack** la abre en Slack o abre el hilo más reciente que tienes con ella en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, lo **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de alguien se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo de trabajo incluye su propia dirección en copia. También si alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas pocas líneas al principio de la página de una persona: lo que se decidió, pidió, planeó o prometió, con todas las personas mencionadas. The Machine lo reescribe cuando hay novedades, solo para las personas con las que estás realmente en contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición retirada.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza al lugar del que procede: los mensajes de un mismo día comparten una fecha y su recuento, y se abren juntos.

Pulsa **Editar** para escribirlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarle esa tarea.

La preparación de reuniones usa este resumen, solo las líneas correspondientes a la categoría de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo no la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas asistentes, una sola vez cada una. Si hay notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son solo tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el propio chat, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otros servicios.

Un correo al que puedes responder se abre como un hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

El asunto del hilo aparece en grande arriba y cada mensaje, en una tarjeta. El más reciente aparece en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En un hilo largo se muestran el primer y el último mensaje; haz clic en **más mensajes** para ver el resto. Toca **para…** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío del encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que pulses se resalta brevemente.

En la bandeja de entrada de una pantalla ancha, Información de la conversación se abre junto a la conversación. En el móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

Información de la conversación muestra con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar hechas** para las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas que tienen un perfil en Graph abren su propia página. El botón Atrás te lleva de vuelta a la conversación y a la información que hayas abierto.

Los grupos, canales o correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. Información de la conversación muestra a las personas que han escrito, empezando por la más reciente, y luego a los demás miembros que indica el servicio, en orden alfabético. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma manera. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, aparece el motivo en una línea de la parte inferior.

En un [canal de Slack o mensaje directo de grupo](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o selecciona **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. Tu mensaje aparece abajo cuando pulsas **Enviar**.

Los mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Las demás aplicaciones no muestran estas marcas.

En la bandeja de entrada con paneles en paralelo, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio suficiente para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en una ventana aparte, **Información de la conversación** seguirá apareciendo en su menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación e **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre visible o Graph ya conoce el nombre, se muestra ese nombre.

Haz clic en el nombre o la foto de quien envió un mensaje de chat, en un nombre del encabezado de un correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si hay un perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no hay ningún perfil, el nombre abre un menú con su dirección o número, si están disponibles. **Mensaje** abre una conversación individual existente desde la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** inicia una tarea con su nombre. Si pulsas Intro o Espacio sobre el nombre, se activa la primera opción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto con «Cargando…» y **Reintentar** si no se puede acceder a ella.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa toda la pantalla, con los mensajes más recientes abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir abajo del todo.

En el móvil, un mensaje se abre en una pantalla aparte. Toca la flecha Atrás de la esquina superior izquierda o usa el botón Atrás del móvil para volver a la lista donde lo dejaste.

Responder a un correo funciona como en Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor queda en el texto. El icono que aparece antes de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo de tu texto.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo aún encima y tu foto a su lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite alternar entre Responder, Responder a todos y Reenviar, y contiene **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta y tienes unos segundos para **Deshacer**.

En el móvil o después de **Abrir en ventana emergente**, la flecha Atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, selecciona **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o arriba en una respuesta de correo. En el móvil, la cámara que aparece al lado te permite hacer una foto; en un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo; en los demás chats solo puedes enviar texto. Cada archivo aparece encima del cuadro con una × para quitarlo.

WhatsApp permite enviar un archivo por mensaje y el texto que escribas aparece debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos, pero tienes que incluir algo de texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el mensaje y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa la estrella (**Crea un borrador por mí**) para obtener un borrador que puedas editar. No se envía nada hasta que pulses enviar. El menú **⋮** de la esquina superior derecha contiene **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ahí también aparecen **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está en ella. Allí se abre el mismo mensaje. El botón Atrás del navegador te lleva a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, el botón Atrás te lleva a la misma conversación y mantiene la posición de lectura.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y tu mensaje aparece abajo. Selecciona **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si falla el envío, aparece **No enviado**: pulsa **Reintentar** para intentarlo de nuevo. La respuesta enviada permanece en la conversación aunque la aplicación todavía no se haya sincronizado.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Un recordatorio hace que vuelva a **Esperando a otros**. Cuando tu Machine necesita leer qué ha cambiado tras la respuesta, la tarea indica que se ha enviado la respuesta y que está comprobando qué queda por hacer.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Si no se pudo guardar una respuesta después de que cambiaras de conversación, aparece un aviso que indica que no se ha enviado. Abre la conversación original para encontrar de nuevo el borrador.

Una respuesta enviada aparece en Actividad, igual que cualquier mensaje que envíes. Si se guarda **Enviar más tarde** o un reenvío, pero no se puede programar, queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar una respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges una opción (**Editar**), prevalece tu elección. Si no, tu familia y tus amigos, y quienes son familia o amigos tuyos (tu esposa, tu padre), se consideran contactos personales, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se incorpora a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, perfil de LinkedIn, teléfonos y correos, la relación que tiene contigo y si es de Trabajo o Personal. El campo **Notas** es para lo que quieras recordar; las notas se conservan al fusionar perfiles. **Guardar** guarda los cambios y **Cancelar** los descarta.

En el ordenador, si un nombre largo no cabe en el encabezado de edición, aparece una elipsis al final. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. En las filas de teléfono y correo queda espacio para el botón de quitar.

En **Contacto**, el enlace de LinkedIn muestra el nombre de usuario público cuando está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Los cambios que hagas se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: selecciona **Subir una imagen**, elige una de las que se hayan encontrado para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para alejar el zoom hasta que quepa toda la imagen. Las fotos grandes del móvil se reducen y se giran automáticamente para que queden del derecho. **Guardar** muestra la nueva foto en todas partes enseguida. Se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, su página pregunta si lo son, y en la parte superior de Personas se indica cuántas posibles duplicaciones hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, incluidos todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando no queda nada por preguntar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, ya que cualquiera puede escribirlo. Solo se propone unir dos direcciones de dominios diferentes si hay otro vínculo, como las mismas personas o un proyecto pequeño. Para un nombre de pila solo («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone unir a alguien que use tu mismo nombre en una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en distintos dominios, como «Sam» y «Sam Lee», solo se propone unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con alguien de una reunión creada desde un chat, o si la dirección es de alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se une a las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común tampoco se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, los vuelve a separar.

Para unir dos personas por tu cuenta, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra. La página de la persona fusionada indica el motivo en **Fusionada desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…** y luego **Eliminar**. Se elimina a esa persona y lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, mensajes solo entre los dos y notas sobre ella.

Las tareas en las que participe se conservan, pero se elimina su nombre. No volverá a añadirse, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. No se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que ha devuelto el correo. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera que un correo se ha devuelto cuando el servidor de correo indica que la dirección no existe o tras 3 errores temporales a lo largo de una semana. El estado desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

Si un filtro oculta un informe de entrega, el correo devuelto se sigue teniendo en cuenta. El informe no aparece en la bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón usando dos direcciones y una de ellas devuelve el correo, el mensaje de seguimiento usa la dirección que funciona y su hilo de correo.
Aunque Personas no vincule esas direcciones, [al reenviar puede aparecer qué dirección usar](follow-ups.md).

## Cargo y foto

A las personas con una dirección de empresa se les busca el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que se buscan los [datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo usa su nombre y el dominio de su empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivarlo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la búsqueda encuentra sus datos, su página también muestra su biografía, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también los consulta, pero solo usa la biografía si esa persona no tiene una propia.

Tus contactos se completan con información que ya han consultado otros servicios: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare cuando el propio servicio la guarda. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya estén en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una pequeña copia de la foto de trabajo junto con el perfil de una persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas a ti mismo o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en la página de esa persona, en **Para ti**, solo con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No tienes que confirmar nada. ¿Hay algún error? **Editar** en su página lo corrige, o usa **⋯** en su línea de **Cambios recientes**. Aprende de los cambios que haces.

La búsqueda y el chat también permiten encontrar personas por su relación contigo: pregunta «¿qué me pidió mi contable?». Si aún no hay nadie con esa relación, la búsqueda pregunta quién es y guarda aquí tu respuesta. Consulta [Hacer una pregunta](keyboard.md#ask-a-question).

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**; los datos generales están en Aprendizaje. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio en un proyecto. Cada línea muestra la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde su menú **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas, y en la parte superior se indica cuántas personas ha actualizado, por ejemplo, **4 personas actualizadas hoy**. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto. En un proyecto, **Encárgate de esto** lo convierte en un objetivo que tu Machine persigue por ti (consulta [Objetivos](dashboard.md)).
