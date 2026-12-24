---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 3908f68c3b8eb6cb
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a la lista a quien elijas. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que escribas a esa dirección.

Alguien aparece en la lista cuando recibimos su nombre. Si quien envía un chat aún no tiene nombre, el chat se queda en Bandeja de entrada y se añade a Personas cuando llega el nombre. Nunca se usa como nombre el de un servicio (LinkedIn, Slack).

## Página de una persona

El enlace de arriba te lleva de vuelta al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o Calendario, o **Personas** si la abriste desde la lista de Personas. Funciona igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre el contacto que tenéis ("Habláis a diario · último contacto ayer · próxima reunión mar, 27 oct"). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y tu familia o Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón de invitación aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que tenga o haya editado más recientemente, del más nuevo al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros lugares donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo incluye su dirección personal en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se pudo cargar esta página.**, toca **Reintentar**. Si vuelve a aparecer, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente tienes contacto, y revisa cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición retirada.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza al lugar del que procede: los mensajes de un mismo día comparten una fecha y muestran su cantidad. Se abren todos juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo vuelve a encargar.

La preparación de reuniones usa el resumen, solo las líneas de la parte correspondiente de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo no la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de lo más reciente a lo más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Las opciones de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra el resto. En cada reunión aparecen las personas asistentes, una sola vez cada una. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que hayan compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedas responder se abre como el propio chat desde la cronología, Buscar, la Bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otros servicios.

Un correo al que puedas responder se abre como un hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** completados.

El asunto del hilo de correo aparece en grande en la parte superior, y cada mensaje, en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo de quien lo envió para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío en el encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que toques se resalta brevemente.

En la Bandeja de entrada, en una pantalla ancha, la información de la conversación se abre junto a la conversación. En el móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil de Graph abren su propia página. Al volver, regresas a la conversación y a cualquier información que hayas abierto.

Los grupos, canales o correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto si está disponible. La información de la conversación muestra primero, de más reciente a más antiguo, a quienes han escrito. Después aparecen los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la Bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla de la misma manera. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para moverte entre conversaciones. Si no puedes responder, una línea de abajo explica por qué.

En un [canal de Slack o mensaje directo grupal](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. El mensaje aparece abajo después de pulsar **Enviar**.

Los mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Otras aplicaciones no muestran esas marcas.

En la Bandeja de entrada con vista en paralelo, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha y no la verás en el menú **⋮**. Si abres una conversación en su propia ventana, encontrarás **Información de la conversación** en su menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la Bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre visible o Graph conoce su nombre, se muestra ese nombre.

Haz clic en el nombre o la foto de quien envió un mensaje de chat, en un nombre del encabezado del correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si tiene perfil, se abre en Graph. Vuelve para seguir leyendo donde lo dejaste.

Si no tiene perfil, al hacer clic en el nombre se abre un menú con su dirección o número, si están disponibles. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no aparezca en la lista actual de la Bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto con Cargando… y **Reintentar** si no se puede acceder.

Un chat se muestra como en una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de enviar para enviar el mensaje, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats permanecen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, cada mensaje se abre en su propia pantalla. Toca la flecha de volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde la dejaste.

La respuesta a un correo se parece a la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir, con el cursor en el campo de texto. El icono que aparece antes de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo queda encima y tu foto aparece junto a la respuesta. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta, con la opción **Deshacer** durante unos segundos.

En el móvil, o después de elegir **Abrir en ventana emergente**, el asunto y las primeras palabras del correo al que respondes se quedan encima del texto. Tócalos para leer el correo completo. La flecha de volver te lleva al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta de correo. En el móvil, la cámara que aparece al lado permite hacer una foto. En un chat, deja espacio mientras escribes. Los archivos se envían por WhatsApp, Intercom y correo. En los demás chats solo se envía texto. Cada archivo aparece encima del cuadro, con una × para quitarlo.

WhatsApp admite un archivo por mensaje y el texto que escribas aparece debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos y tienes que incluir algo de texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo de tu texto. Toca la × de un archivo adjunto para quitarlo.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

En la Bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con una «i» dentro de un círculo. Fuera de la Bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está en ella. Abre el mismo mensaje. El botón Atrás del navegador te lleva a la página desde la que llegaste a la conversación.

Si abres el perfil de una persona desde esa conversación, Atrás te devuelve a la misma conversación y conserva el punto de lectura.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y tu mensaje aparece abajo. Elige **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si el envío falla, aparece **No enviado**. Pulsa **Reintentar** para volver a intentarlo. La respuesta enviada permanece en la conversación aunque la aplicación todavía no se haya sincronizado.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Si envías un recordatorio, vuelve a **Esperando a otros**. Cuando tu Machine necesita leer qué ha pasado con la respuesta, la tarea indica que se ha enviado y que está comprobando qué queda pendiente.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Si no se pudo guardar una respuesta después de cambiar de conversación, aparece un aviso que indica que no se ha enviado. Abre la conversación original para recuperar el borrador.

Una respuesta enviada aparece en Actividad como cualquier mensaje que envías. Si se guarda una opción de **Enviar más tarde** o un reenvío, pero no se puede poner en cola, queda pendiente en una tarea para que puedas enviarla desde ahí.

**Responder** solo aparece donde The Machine puede enviar una respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. La opción que elijas (**Editar**) tiene prioridad. Si no eliges ninguna, tu familia y tus amigos, y quienes sean familia o amigos para ti (tu mujer, tu padre), se consideran contactos personales, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se añade a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es un contacto de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar. Las notas se conservan al fusionar perfiles. **Guardar** conserva los cambios; **Cancelar** los descarta.

En el ordenador, si el nombre largo del encabezado de edición no cabe, termina en puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfonos y correos dejan espacio para el botón de quitar.

En **Contacto**, el enlace de LinkedIn muestra el nombre público del perfil, si está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan aunque se vuelvan a consultar sus datos y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si vacías el nombre, vuelve a aparecer el que figura en sus mensajes.

Para cambiar la foto, haz clic en ella y elige **Subir una imagen**, una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se orientan correctamente. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Cuando dos personas podrían ser la misma, su página pregunta si lo son y en la parte superior de Personas se indica cuántos posibles duplicados hay. **Revisar** los muestra en **¿Misma persona?**. **Fusionar** los une con todos sus mensajes, notas, roles y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta aparece un momento en el par y luego este desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se propone que alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se propone unir dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Para unir nombres que solo coinciden en el nombre de pila ("Sam" y "Sam Lee") hace falta más información: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone unir a alguien que use tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se propone unirlos si comparten el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila en una reunión creada a partir de un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se une a las personas que escriben desde ella. Un contacto de trabajo ajeno a tu empresa y un chat personal que solo comparten un nombre no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, los vuelve a separar.

Para unir dos personas manualmente, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra. En la página de la persona unificada, **Unido desde** indica el motivo. Pulsa **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Luego, pulsa **Eliminar**. Así se eliminan esa persona y todo lo que tu Machine sabe de ella: su entrada, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y las notas relacionadas.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que envías a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra primero otra dirección suya, si la hay. Los nuevos borradores no se envían a esa dirección si se conoce otra. Si es la única, una advertencia aparece en la pantalla de envío, pero puedes enviarlo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales en el transcurso de una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

Si un filtro oculta un informe de entrega, el correo devuelto se registra igualmente. El informe no aparece en la Bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón, usando dos direcciones, y una de ellas devuelve el correo, el mensaje de seguimiento usa la dirección que funciona y su hilo de correo.
Aunque Personas no vincule esas direcciones, [al volver a enviar puedes ver qué dirección usar](follow-ups.md).

## Cargo y foto

A las personas con una dirección de empresa se les buscan el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que los [datos de organizaciones](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Para desactivarlo, ve a **Ajustes** y, en Seguridad, elige **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también detiene la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la búsqueda encuentra información, la página también muestra su descripción, desde cuándo ocupa su puesto actual y sus dos puestos anteriores. La preparación también la consulta, pero solo usa la descripción si la persona no tiene una biografía propia.

Tus contactos se completan con información que ya han consultado otros servicios: el cargo, el teléfono y la zona horaria de Slack; la biografía y la ubicación de X; el titular y la foto de LinkedIn; los cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si el servicio la conserva. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión con los chats de Telegram: se pueden hacer hasta 50 consultas al día en cada servicio, solo para personas que ya estén en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto de perfil de quien no tenga foto cuando la guardes ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto del trabajo en el perfil compartido de la persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien en tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine identifica en tus mensajes aparecen en su página, bajo **Para ti**, junto con las palabras que indican el rol, como un cargo. No basta con que alguien diga que es tu contable o cliente: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No tienes que confirmarlo. ¿Es incorrecto? **Editar** en su página lo corrige. También puedes usar **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

La búsqueda y el chat también permiten encontrar personas por su relación contigo. Por ejemplo, puedes preguntar: «¿Qué me pidió mi contable?». Si todavía no hay nadie con esa relación, Buscar te pregunta quién es y guarda aquí la persona que elijas. Consulta [Hacer una pregunta](keyboard.md#ask-a-question).

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, bajo **Datos conocidos**. En Aprendizaje se guardan los datos generales. **Añadir** agrega otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el momento.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y su fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde **⋯**: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas. **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas y **Hoy se han actualizado 4 personas** en la parte superior de la lista indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto. En un proyecto, **Encárgate de esto** se encarga de todo el proyecto como un objetivo que tu Machine intenta alcanzar (consulta [Objetivos](dashboard.md)).
