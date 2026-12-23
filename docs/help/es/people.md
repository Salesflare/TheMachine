---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: machine/graph/core.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e92da05bf24038f
---
Todas las personas con las que estás en contacto, primero las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen debajo de la lista, en Remitentes ocultos: **Mostrar como persona** añade a alguien a la lista. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Búsqueda](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

Una persona aparece en la lista cuando llega su nombre. Un chat cuyo remitente aún no tiene nombre se queda en la bandeja de entrada y pasa a Personas cuando llega el nombre. Nunca se usa el nombre del servicio (LinkedIn, Slack) como nombre de la persona.

## Página de una persona

El enlace de arriba te lleva al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o **Personas** si la abriste desde la lista de Personas. Es igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo mantenéis el contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto anterior, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparece lo siguiente:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con el origen del dato (Google Contacts, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word de los que es propietario o que ha editado por última vez, ordenados del más reciente al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- Las personas y los proyectos de los que forma parte, **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo de trabajo tiene su propia dirección en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas pocas líneas al principio de la página de una persona que cuentan lo que se decidió, pidió, planeó o prometió, e indican quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día. Si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira, lo actualiza en unas horas.

Si una línea es imprecisa, no se incluye. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha y muestran cuántos son. Se abren todos juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** hace que vuelva a redactarlo.

La preparación de reuniones también usa el resumen, pero solo las líneas relacionadas con el tipo de tarea (Trabajo o Personal). Se queda en tu Machine. Tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de la más reciente a la más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las entradas anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen sus participantes, una sola vez cada persona. Las reuniones con notas o una transcripción indican **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros de equipo, e indica quién ha compartido cada elemento. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el propio chat desde la cronología, Búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y demás servicios.

Si puedes responder a un correo, se abre el hilo con el mensaje más reciente desplegado. Debajo aparecen **Responder**, **Responder a todos** y **Reenviar**. La respuesta se envía en ese mismo hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje, en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se contraen en una línea. Toca uno para abrirlo. Los mensajes sin leer permanecen abiertos. En un hilo largo se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen como tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En pantallas táctiles, solo el control que pulses se resalta brevemente.

En la bandeja de entrada, en una pantalla grande, la información de la conversación se abre al lado. En el móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar las completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones, con sus dominios.

Las entradas que tienen un perfil de Graph abren su propia página. El botón Atrás te devuelve a la conversación y a cualquier información que hayas abierto.

Los grupos, canales o correos dirigidos a varias personas muestran su propio nombre arriba, como #nombre en un canal de Slack. Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. La información de la conversación muestra primero, de más reciente a más antiguo, a quienes han escrito. Después aparecen los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo ha enviado.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla grande, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para pasar de una conversación a otra. Si no puedes responder, una línea de abajo explica por qué.

En un [canal de Slack o mensaje directo de grupo](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta del hilo con **×** para volver al canal. Al pulsar **Enviar**, tu mensaje aparece abajo.

Cuando se conoce el estado de tus mensajes de WhatsApp, aparecen [marcas de verificación junto a la hora](whatsapp.md#what-it-reads). Las demás aplicaciones no muestran estas marcas.

En la bandeja de entrada con paneles contiguos, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio suficiente para tres columnas, **Información de la conversación** permanece visible a la derecha y no aparece en el menú **⋮**. Si abres una conversación en una ventana aparte, **Información de la conversación** sigue apareciendo en su menú.

Si el único nombre disponible es el texto de una dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre para mostrar o Graph ya conoce un nombre, se muestra ese nombre.

Haz clic en el nombre o la foto del remitente encima de un mensaje de chat, en un nombre de la cabecera de un correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si hay un perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no hay ningún perfil, el nombre abre un menú que muestra su dirección o número, si está disponible. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no esté en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Esc para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a «Cargando…». Si no se puede conectar, aparece **Reintentar**.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, cada mensaje se abre en una pantalla aparte. Toca la flecha atrás, arriba a la izquierda, o usa el botón Atrás del móvil para volver a la lista, que se mantiene en el mismo sitio.

La respuesta a un correo tiene el mismo aspecto que en Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparecerá en el texto. El icono que aparece antes de los nombres cambia entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o la × para quitarlo. Tu firma y el correo citado, oculto detrás de **•••**, aparecen debajo del texto.

En el ordenador, la respuesta se abre como una tarjeta debajo del último mensaje. El hilo permanece encima y tu foto aparece al lado. Los nombres aparecen en una sola línea. Haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta. Durante unos segundos, puedes deshacerlo con **Deshacer**.

En el móvil, o después de elegir **Abrir en ventana emergente**, la flecha atrás te devuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta de correo. En el móvil, la cámara que aparece al lado hace una foto. En un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo.

WhatsApp permite un archivo por mensaje, y el texto que escribas aparece debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos, pero tienes que escribir algo.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con la ×.

Pulsa la chispa (**Crea un borrador por mí**) para obtener un borrador que puedas editar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha contiene **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y demás) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con el icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está allí. Se abre el mismo mensaje. El botón Atrás del navegador te devuelve a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, el botón Atrás te devuelve a la misma conversación y mantiene tu posición de lectura.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y tu mensaje aparece abajo. Elige **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si falla el envío, aparece **No enviado**. Pulsa **Reintentar** para intentarlo de nuevo. La respuesta enviada permanece en la conversación incluso antes de que la aplicación la sincronice.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Si envías un recordatorio, vuelve a **Esperando a otros**. Cuando tu Machine necesita leer qué ha pasado con la respuesta, la tarea indica que se ha enviado y que está comprobando qué queda pendiente.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Si no se ha podido guardar una respuesta después de que cambiaras de conversación, aparece un aviso para indicarlo. Abre la conversación original para encontrar de nuevo el borrador.

La respuesta enviada aparece en Actividad como cualquier mensaje que envíes. Si se guardó **Enviar más tarde** o un reenvío, pero no se pudo poner en cola, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que han compartido tus compañeros de equipo no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Se aplica la opción que elijas (**Editar**). Si no eliges ninguna, tu familia y tus amigos, y quienes son familia o amigos para ti (tu mujer, tu padre), se consideran contactos personales, independientemente de la dirección desde la que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

Elige **Nueva persona** en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir su ficha. **Añadir** abre la página nueva.

La persona que añadas seguirá en la lista aunque todavía no haya mensajes. Cuando llegue su primer mensaje, se unirá a su ficha.

## Editar a alguien

La opción **Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es de Trabajo o Personal. El campo **Notas** es para lo que quieras recordar. Las notas se mantienen después de fusionar fichas. **Guardar** conserva los cambios y **Cancelar** los descarta.

En el ordenador, si el nombre de la cabecera de edición es demasiado largo, termina con puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfono y correo dejan espacio para el botón de eliminar.

En **Contacto**, el enlace de LinkedIn muestra su identificador público cuando está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Los cambios que hagas se mantienen aunque se vuelvan a buscar sus datos, y también después de **Fusionar** y **Deshacer**. Si dejas un campo vacío, se vuelve a usar el valor encontrado. Si dejas vacío el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una foto encontrada para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen y se giran correctamente de forma automática. **Guardar** actualiza la foto en todas partes. Se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, su página te pregunta si lo son y, en la parte superior de Personas, se indica cuántas posibles duplicadas hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas para siempre. Tu respuesta aparece un momento en la pareja y luego esta desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se sugiere que una persona con una dirección que solo se parece a otra conocida sea la misma, por ejemplo, acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se ofrecen dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere que alguien que usa tu nombre con una dirección que no es tuya sea la misma persona. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se ofrecen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se une a las personas que escriben desde ella. Un contacto de trabajo externo a tu empresa y un chat personal que solo tienen un nombre en común no se unen automáticamente. Se muestran para que decidas.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que hayas marcado como **No es la misma**. Si eliges **Deshacer** justo después, se separan de nuevo.

Para unir tú mismo a dos personas, abre una de ellas, elige **⋯**, **Misma persona que…** y selecciona la otra. En la página de la persona unida, la sección **Fusionada desde** indica el motivo y ofrece **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. La persona y todo lo que tu Machine sabe sobre ella desaparecen: su ficha, direcciones, datos encontrados, los mensajes solo entre vosotros y las notas sobre ella.

Las tareas relacionadas con esa persona se mantienen, pero se quita su nombre. No volverá a añadirse, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Si se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y otra dirección suya aparece primero. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la ventana de envío te avisa, pero puedes enviar el correo igualmente.

Se considera que un correo se ha devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

Si un filtro oculta un informe de entrega, el correo sigue contando como devuelto. El informe no aparece en la bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón usando dos direcciones y una de ellas devuelve el correo, los mensajes de seguimiento se envían a la dirección que funciona y a su hilo de correo.
Aunque Personas no vincule esas direcciones, [al reenviar se puede mostrar qué dirección usar](follow-ups.md).

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad. Estos datos se buscan igual que los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo utiliza su nombre y el dominio de su empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad, con **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web. Consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings).

Cuando la búsqueda encuentra información, su página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación de reuniones también la consulta, pero solo muestra la descripción si no tiene una propia.

Tus contactos se completan con la información que ya han leído: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Google Contacts y Salesflare; y la foto de un contacto de Salesflare, si Salesflare tiene una. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 búsquedas al día por servicio, solo de personas que ya estén en Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga foto cuando la guardes ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, una copia pequeña de la foto de trabajo se incluye en la ficha compartida de la persona. Nunca se incluyen fotos de Google Contacts, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero de equipo o a un amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican esa relación, como un cargo. No basta con que alguien diga que es tu contable o tu cliente. Hace falta información tuya también, como tus propios mensajes o reuniones con esa persona. No tienes que confirmarlo. Si algo está mal, puedes corregirlo con **Editar** en su página o con **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Información conocida**. En Aprendizaje se guardan los datos generales. **Añadir** permite agregar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, que aparece plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: una relación, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde su menú **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas. **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas y, encima de la lista, se muestra el aviso **Hoy se han actualizado 4 personas**, con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre ese elemento. En un proyecto, **Encárgate de esto** lo convierte en un objetivo completo por el que trabaja tu Machine (consulta [Objetivos](dashboard.md)).
