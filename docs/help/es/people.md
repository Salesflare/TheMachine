---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 39bca55947d5458d
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** los añade. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [El Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta para su organización, no como una persona, incluso después de que le escribas.

Alguien aparece en la lista cuando recibes su nombre. Un chat cuyo remitente aún no tiene nombre se queda en Bandeja de entrada y pasa a Personas cuando llega el nombre. Nunca se usa como nombre el de un servicio (LinkedIn, Slack).

## Página de una persona

El enlace de arriba te lleva al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o **Personas** si venías de la lista de Personas. Funciona igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días". El contacto anterior se muestra con una fecha; pasa el cursor por encima para ver la fecha exacta. Debajo aparece lo siguiente:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con la fuente (Google Contacts, Google Calendar, Facebook, tus notas o tú): consulta [El Graph](graph.md#birthday).
- **Contigo**: quién es para ti, si es un contacto de Trabajo o Personal y si forma parte de tu familia o Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que ha creado o editado más recientemente, ordenados del más nuevo al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros lugares donde hablas con esa persona. **Slack** la abre en Slack o abre el hilo más reciente que tienes con ella en Slack.
- **Personas** y **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo incluye su propia dirección en CC. También se vinculan si alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide el nombre de su empresa o su apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas líneas breves en la parte superior de la página de una persona. Indican qué se decidió, pidió, planeó o prometió, y mencionan a todos por su nombre. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día. Si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira, lo actualiza en unas horas.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no se muestra ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

Pulsa **Editar** para expresarlo a tu manera. Cuando haya novedades, The Machine mostrará una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve el resumen.

La preparación de reuniones usa este resumen, pero solo las líneas del ámbito de esa tarea, Trabajo o Personal. Se queda en tu Machine. Tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología ordenada de lo más nuevo a lo más antiguo, con correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Los filtros de la parte superior muestran una fuente cada vez. **Mostrar más** carga entradas anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, ordenadas de la más cercana a la más lejana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que participaron, una sola vez cada una. Las reuniones con notas o una transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat, tanto si vienes de la cronología, Buscar, la Bandeja de entrada o una tarea. El campo para escribir aparece abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y servicios similares.

Si puedes responder a un correo, se abre el hilo con el mensaje más reciente desplegado. Debajo aparecen **Responder**, **Responder a todos** y **Reenviar**. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece en grande en la parte superior y cada mensaje se muestra en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se contraen en una línea. Toca uno para abrirlo. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, CC y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío en el encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En pantallas táctiles, solo se resalta brevemente el control que pulsas.

En la Bandeja de entrada, si la pantalla es ancha, Información de la conversación aparece junto a la conversación. En el móvil, se abre en una pantalla propia. Desplázate hacia abajo para ver las secciones siguientes.

Información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil de Graph abren su propia página. Al volver, regresarás a la conversación y a la información que hayas abierto.

Los grupos, canales o correos dirigidos a varias personas muestran arriba su propio nombre, por ejemplo, un canal de Slack como #nombre. Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. Información de la conversación incluye primero a las personas a las que se ha visto escribir, de más recientes a más antiguas. Después, muestra por nombre a los demás miembros que indica el servicio. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la Bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla de la misma manera. Si la pantalla es ancha, la lista se queda a la izquierda y la conversación se abre al lado. Las flechas arriba y abajo te permiten pasar de una conversación a otra. Si no puedes responder, una línea en la parte inferior explica el motivo.

En un [canal de Slack o un mensaje directo de grupo](slack.md#what-it-can-send), escribe en el campo para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. El mensaje aparece abajo cuando pulsas **Enviar**.

Tus mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Otras aplicaciones no las muestran.

En la Bandeja de entrada con paneles uno al lado del otro, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en su propia ventana, **Información de la conversación** sigue apareciendo en el menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la Bandeja de entrada, el encabezado de la conversación e **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre para mostrar o Graph ya conoce el nombre, se muestra ese nombre.

Haz clic en el nombre o la foto de quien envió un mensaje de chat, en un nombre del encabezado de un correo o de **Información de la conversación**, o en una mención con @ que reconozca The Machine. Si tiene perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no tiene perfil, al hacer clic en el nombre se abre un menú con su dirección o número, si está disponible. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no aparezca en la lista actual de la Bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Esc para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida con Cargando… y, si no se puede acceder, aparece **Reintentar**.

Los chats se muestran como en una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de enviar para enviar el mensaje, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, los mensajes se abren en una pantalla propia. Toca la flecha de volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista, en el mismo punto donde la dejaste.

La respuesta a un correo se parece a la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparecerá en el campo de texto. El icono que aparece antes de los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra CCO y el asunto. Toca un nombre para ver su dirección o toca × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo permanece encima y tu foto aparece junto a la respuesta. Los nombres se muestran en una sola línea. Haz clic en ella para cambiar Para, CC y CCO.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que muestra la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta, con la opción **Deshacer** durante unos segundos.

En el móvil o después de pulsar **Abrir en ventana emergente**, la flecha de volver te lleva al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta por correo. En el móvil, la cámara que aparece al lado te permite hacer una foto. En un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. Los demás chats solo envían texto. Cada archivo aparece encima del campo con una × para quitarlo.

WhatsApp permite enviar un archivo por mensaje, y el texto que escribas aparece debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos y tienes que incluir algo de texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se enviará como un correo nuevo, no en el mismo hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con la ×.

Pulsa el icono de destellos (**Crea un borrador por mí**) para generar un borrador que puedes modificar. No se envía nada hasta que pulses el botón de enviar. El menú **⋮** de la parte superior derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

En la Bandeja de entrada y en una ventana de conversación, **Información de la conversación** se indica con una i dentro de un círculo. Fuera de la Bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está en tu Bandeja de entrada. Abre ahí el mismo mensaje. El botón Atrás del navegador te devuelve a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, el botón Atrás te devuelve a la misma conversación y mantiene el punto de lectura.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y el mensaje aparece abajo. Elige **Cancelar** junto a **Esperando para enviar** para [detener el envío](inbox.md#open-and-reply). Si el envío falla, aparece **No enviado**. Pulsa **Reintentar** para intentarlo de nuevo. La respuesta enviada permanece en la conversación incluso antes de que la aplicación la sincronice.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Un recordatorio la devuelve a **Esperando a otros**. Cuando tu Machine necesita leer lo que ha ocurrido con la respuesta, la tarea indica que se ha enviado y que está comprobando qué queda pendiente.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Si no se ha podido guardar una respuesta después de cambiar de conversación, aparecerá un aviso para indicarlo. Abre la conversación original para encontrar el borrador.

Las respuestas enviadas aparecen en Actividad como cualquier mensaje que envías. Si un mensaje con **Enviar más tarde** o un reenvío se guardó, pero no se pudo poner en cola, queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar una respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges uno (**Editar**), prevalece tu elección. Si no, tu familia y tus amistades, y los familiares o amigos para ti (como tu mujer o tu padre), se consideran Personal, sin importar desde qué dirección escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil en su lugar. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su perfil.

## Editar a alguien

Pulsa **Editar**, en la parte superior de su página, para cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, quién es para ti y si es Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar perfiles. Pulsa **Guardar** para conservar los cambios o **Cancelar** para dejarlos como estaban.

En el ordenador, si el nombre de la cabecera de edición es demasiado largo, termina en puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfono y correo dejan espacio para el botón de eliminar.

En **Contacto**, el enlace de LinkedIn muestra el nombre público del perfil, si está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan aunque se vuelvan a buscar sus datos, y también al usar **Fusionar** y **Deshacer**. Deja un campo vacío para volver a usar el valor encontrado. Si dejas el nombre vacío, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella. Puedes **Subir una imagen**, elegir una de las encontradas para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrastra la imagen dentro del círculo para moverla y usa el control deslizante, la rueda del ratón o un gesto de pellizco para reducirla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se giran en la dirección correcta. **Guardar** actualiza la foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Cuando dos perfiles podrían ser de la misma persona, su página pregunta si se trata de la misma persona y la parte superior de Personas indica cuántos posibles duplicados hay. **Revisar** los muestra en **¿Misma persona?**. **Fusionar** los une, con todos sus mensajes, notas, roles y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se propone fusionar a alguien cuya dirección solo se parece a una que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para vincular dos dominios, porque cualquiera puede escribirlo. Solo se propone fusionar dos direcciones de dominios distintos si hay otro vínculo, como las mismas personas o un proyecto pequeño. Para vincular solo un nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone fusionar a alguien que use tu mismo nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone fusionarlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo esa persona en el chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o la de una lista de correo, nunca se vincula a las personas que escriben desde ella. Un contacto de trabajo ajeno a tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente. Aparecen como posibles coincidencias.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que marcaste como **No es la misma**. Pulsa **Deshacer** justo después para separarlos de nuevo.

Para unir dos perfiles por tu cuenta, abre uno y luego pulsa **⋯**, **Misma persona que…** y elige el otro. En la página del perfil fusionado, **Fusionado desde** indica el motivo y **Deshacer** permite separarlos de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminarán esa persona y lo que tu Machine sabe sobre ella: su perfil, direcciones, datos encontrados, los mensajes que solo intercambiasteis entre ambos y las notas sobre esa persona.

Las tareas en las que participa se conservan, pero se quita su nombre. No volverá a añadirse, tampoco mediante una importación o una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Mensajes devueltos

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, con la fecha. Si tiene otra dirección, esta aparece primero. Los borradores nuevos nunca se envían a la dirección devuelta si se conoce otra. Si es su única dirección, la hoja de envío te avisa, pero puedes enviarlo igualmente.

Un correo cuenta como devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales durante una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a esa dirección.

Si un filtro oculta un informe de entrega, el aviso de devolución sigue contando. El informe no aparece en la Bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón a dos direcciones y una de ellas devuelve el correo, el mensaje de seguimiento usa su dirección válida y el hilo de correo correspondiente. Aunque Personas no vincule las dos direcciones, [al reenviar puede mostrarse qué dirección usar](follow-ups.md).

## Cargo y foto

Las personas con una dirección de empresa reciben un cargo, una foto, un perfil de LinkedIn y una ciudad, que se buscan igual que los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo usa su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta función en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también detiene la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentra a alguien, su página también muestra su descripción, desde cuándo ocupa el cargo actual y los dos cargos anteriores. La preparación de reuniones también consulta estos datos, pero solo muestra la descripción si la persona no tiene una biografía propia.

Tus contactos se completan con los datos que ya han consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Google Contacts y Salesflare; y la foto de un contacto de Salesflare, si Salesflare la guarda. Pasa el cursor por encima de la línea debajo del nombre para ver de dónde procede.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión con los chats de Telegram: se pueden consultar hasta 50 perfiles al día en cada servicio, solo de personas que ya estén en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto de perfil de quien no tenga una cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el perfil compartido de una persona. Nunca se comparten las fotos de Google Contacts, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos y nunca corresponden a otra persona de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Para cambiarlas, ve a **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Quién es para ti

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, solo con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta. También hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que confirmes nada. Si se equivoca, **Editar** en su página lo corrige. También puedes pulsar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. En Aprendizaje se guardan los datos generales. Pulsa **Añadir** para guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabajan, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde su menú **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas. **Mostrar más** muestra el resto.

La lista de Personas marca con un punto pequeño a quienes tu Machine ha actualizado hoy. En la parte superior de la lista, **4 personas actualizadas hoy** indica quiénes son. Consulta [El Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre ellos. En un proyecto, **Encárgate de esto** lo convierte en un objetivo para que tu Machine trabaje en él (consulta [Objetivos](dashboard.md)).
