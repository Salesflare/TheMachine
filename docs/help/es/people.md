---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: ff089df6609de7a5
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas e importaciones funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como organización, no como persona, incluso después de que le escribas.

Alguien aparece en la lista cuando recibimos su nombre. Un chat cuyo remitente todavía no tiene nombre permanece en **Bandeja de entrada** y se añade a Personas cuando llega el nombre. Nunca se usa como suyo el nombre de un servicio, como LinkedIn o Slack.

## Página de una persona

El enlace de arriba te lleva de vuelta a donde abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o a **Personas** si venías de la lista de Personas. Funciona igual en un ordenador y en un móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días", y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con su origen (Google Contacts, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y tu Family o Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En un móvil, el botón de invitación está debajo del estado.
- **Documentos**: los archivos y enlaces que os habéis enviado, y los documentos y notas suyos o sobre esa persona, ordenados de más recientes a más antiguos. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tenéis allí.
- **Personas** y **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecha** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo de trabajo con su propia dirección en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas pocas líneas al principio de la página de una persona que indican qué se decidió, pidió, planeó o prometió, y quién participó. The Machine las reescribe cuando hay novedades, solo para las personas con las que realmente tienes contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algún asunto relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza a su origen: los mensajes de un mismo día comparten una fecha y muestran el número de mensajes. Se abren juntos.

**Editar** el resumen para que diga lo que quieres. Cuando haya novedades, The Machine muestra una **Actualización sugerida**, con **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, pero solo las líneas relacionadas con Trabajo o Personal de esa tarea. Se queda en tu Machine. Tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Las fichas de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las reuniones próximas aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** enseña las demás. En cada reunión se indica quién asistió, y cada persona aparece una sola vez. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios.

Un correo al que puedes responder se abre en su hilo, con el más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía al hilo, con los campos **Para** y **Asunto** rellenados.

El asunto de un hilo de correo aparece destacado arriba y cada mensaje se muestra como una tarjeta, con el más reciente al principio de la pantalla. Los mensajes anteriores se contraen en una línea. Toca uno para abrirlo. Los que no has leído permanecen abiertos. En un hilo largo se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para…**, debajo del remitente, para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen como tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío en el encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En pantallas táctiles, solo se resalta brevemente el control que tocas.

En la bandeja de entrada, en una pantalla ancha, la información de la conversación se abre junto a ella. En un móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil en Graph abren su propia página. Al volver, regresas a la conversación y a cualquier información que hayas abierto.

En un grupo, canal o correo dirigido a varias personas, aparece arriba su propio nombre, como #nombre en un canal de Slack. Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. La información de la conversación incluye primero, por orden de más recientes, a las personas que han escrito. Después aparecen los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre al lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, abajo aparece el motivo.

En un [canal de Slack o mensaje directo en grupo](slack.md#what-it-can-send), escribe en el campo para enviar un mensaje a la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. Tu mensaje aparece abajo cuando pulsas **Enviar**.

Tus mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Otras aplicaciones no muestran estas marcas.

En la bandeja de entrada dividida, el hilo del correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en una ventana aparte, **Información de la conversación** seguirá en su menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre visible o hay un nombre conocido en Graph, se muestra ese nombre.

Haz clic en el nombre o la foto del remitente, encima de un mensaje de chat, en un nombre del encabezado de un correo o de **Información de la conversación**, o en una mención con @ que reconozca The Machine. Si tiene perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no tiene perfil, al hacer clic en el nombre se abre un menú con su dirección o número, si están disponibles. **Mensaje** abre una conversación individual que ya exista en la misma cuenta, aunque no esté en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto con Cargando… y **Reintentar** si no se puede acceder.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con el mensaje más reciente al final. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En un móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats se quedan en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En un móvil, el mensaje se abre en una pantalla aparte. Toca la flecha de atrás de arriba a la izquierda o usa el botón Atrás del móvil para volver a la lista donde lo abriste.

La respuesta a un correo tiene el aspecto de la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparecerá en el texto. El icono que hay antes de los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca la × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre como una tarjeta debajo del último mensaje, con el hilo aún visible encima y tu foto al lado. Los destinatarios aparecen en una sola línea. Haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También contiene **Editar asunto** y **Abrir en ventana emergente**, que muestra la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta y muestra **Deshacer** durante unos segundos.

En un móvil, o después de **Abrir en ventana emergente**, el asunto y las primeras palabras del correo al que respondes se quedan encima del texto. Tócalos para leerlo entero. La flecha de atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta por correo. En un móvil, la cámara que hay al lado hace una foto. En un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. En otros chats solo puedes enviar texto. Cada archivo aparece encima del campo, con una × para quitarlo.

WhatsApp permite un archivo por mensaje y el texto que escribes aparece debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos, pero tienes que escribir algo.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con la ×.

Pulsa la chispa (**Crea un borrador por mí**) para generar un borrador que puedes cambiar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha contiene **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, también encontrarás ahí **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con una i rodeada por un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está allí. Se abre el mismo mensaje. El botón Atrás del navegador te lleva a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, al volver regresas a la misma conversación y mantienes la posición de lectura.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y tu mensaje aparece abajo. Elige **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si falla el envío, aparece **No enviado**. Pulsa **Reintentar** para intentarlo de nuevo. La respuesta enviada permanece en la conversación aunque la aplicación aún no la haya sincronizado.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Un recordatorio la devuelve a **Esperando a otros**. Cuando tu Machine necesita leer qué ha conseguido la respuesta, la tarea indica que se envió y que está comprobando qué queda pendiente.

Si cierras la ventana sin enviar el mensaje, se guarda para la próxima vez. Si no se puede guardar una respuesta después de cambiar de conversación, aparece un aviso para indicar que no se ha enviado. Abre la conversación original para encontrar de nuevo el borrador.

Una respuesta enviada aparece en Actividad como cualquier mensaje que envías. Si se guardó **Enviar más tarde** o un reenvío, pero no se pudo poner en cola, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges una opción (**Editar**), prevalece tu elección. De lo contrario, tu familia y tus amigos, y las personas que son tu familia o tus amigos (tu mujer, tu padre), aparecen como contactos personales, independientemente de la dirección desde la que escriban. Tu equipo nunca recibe los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior de un móvil. Escribe un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas permanece, aunque todavía no haya mensajes. Su primer mensaje se añade a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, perfil de LinkedIn, teléfonos y correos, tu relación con esa persona y si es un contacto de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** aplica los cambios y **Cancelar** los descarta.

En un ordenador, si el nombre es demasiado largo para el encabezado de edición, termina en puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo entero.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfonos y correos dejan espacio para el botón de eliminación.

En **Contacto**, el enlace de LinkedIn muestra su nombre de usuario público si está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan, también cuando se vuelven a buscar sus datos y al usar **Fusionar** y **Deshacer**. Deja un campo vacío para volver a usar el valor encontrado. Si dejas vacío el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, selecciona una de las que se hayan encontrado o elige **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para colocarla dentro del círculo y usa el control deslizante, la rueda del ratón o un gesto de pellizco para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se giran correctamente. **Guardar** muestra la foto nueva en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, sus páginas preguntan si son la misma persona y, en la parte superior de Personas, aparece el número de posibles duplicados. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, junto con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece en la pareja durante un momento y luego esta desaparece de la lista. La lista desaparece cuando no queda nada por revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a dos personas de dominios distintos, porque cualquiera puede escribir cualquier nombre. Solo se proponen dos direcciones de dominios distintos cuando hay otra conexión, como las mismas personas o un proyecto pequeño. Para vincular un nombre de pila solo, como "Sam" y "Sam Lee", hace falta algo más: la misma empresa, número de teléfono o perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila entre distintos dominios, como "Sam" y "Sam Lee", solo se proponen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila en una reunión creada a partir de un chat, o la dirección es de alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula a las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente. Aparecen como una pregunta.

**Fusionar todo** fusiona de una vez todas las parejas de la lista, excepto las que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, se separan todas de nuevo.

Para unir a dos personas manualmente, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona resultante se indican los motivos en **Unida desde**, con **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminarán esa persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos encontrados, los mensajes que solo os implican a los dos y las notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook que incluya su nombre o dirección. No se puede deshacer.

## Mensaje devuelto

Si un correo que envías a alguien se devuelve, su dirección aparece como **Devuelto**, con la fecha, y se muestra primero otra de sus direcciones. Si se conoce otra dirección, los borradores nuevos no se enviarán a la que se ha devuelto. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Un correo cuenta como devuelto cuando el servidor indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

Si un filtro oculta un informe de entrega, el correo devuelto sigue contando. El informe no aparece en la bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón, usando dos direcciones distintas, y una devuelve el correo, el seguimiento usa la dirección que funciona y su hilo de correo. Aunque Personas no vincule esas direcciones, [al reenviar un mensaje se puede indicar qué dirección usar](follow-ups.md).

## Cargo y foto

A las personas con una dirección de empresa se les buscan el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que los [datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para encontrar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Esta opción también detiene la consulta del sitio web antes de una primera reunión y la búsqueda web. Consulta [Listo para tus reuniones](calendar.md#ready-for-your-meetings).

Cuando encuentra a alguien, la página también muestra su descripción, desde cuándo ocupa su cargo actual y sus dos cargos anteriores. La preparación también los consulta. Solo muestra la descripción cuando esa persona no tiene una biografía propia.

Tus contactos se completan con información que ya se ha consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Google Contacts y Salesflare; y la foto de un contacto de Salesflare, si Salesflare la tiene. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas llegan mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 búsquedas al día por servicio, solo de personas que ya estén en Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga una cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en la ficha compartida de una persona. Nunca se incluyen fotos de Google Contacts, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.

## Sobre ti

Tus direcciones y números, también los alias, siempre son tuyos, nunca de alguien en Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tus datos de contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Tu relación con alguien

Las funciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, solo con las palabras que indican esa función, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta que conste por tu parte, por ejemplo, en tus propios mensajes o en reuniones con esa persona. No espera a que lo confirmes. ¿Hay algo incorrecto? Puedes corregirlo con **Editar** en su página o con **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

También puedes encontrar a personas por su función en búsquedas y chats. Por ejemplo, pregunta: «¿Qué me pidió mi contable?». Si todavía nadie tiene esa función, la búsqueda pregunta quién es y guarda aquí tu elección. Consulta [Hacer una pregunta](keyboard.md#ask-a-question).

## Lo que sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. En Aprendizaje se guardan los datos generales. **Añadir** permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona: una función, dónde trabaja, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas. **Mostrar más** enseña el resto.

Las personas que tu Machine haya actualizado hoy tienen un punto pequeño en la lista de Personas. Encima de la lista aparecen sus nombres con el texto **4 personas actualizadas hoy**. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto. En un proyecto, **Encárgate de esto** lo convierte en un objetivo completo que tu Machine se ocupa de alcanzar. Consulta [Objetivos](dashboard.md).
