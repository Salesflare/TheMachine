---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2780d2176bc1fe20
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

Una persona aparece en la lista cuando se identifica su nombre. Un chat cuyo remitente aún no tiene nombre se queda en Bandeja de entrada y pasa a Personas cuando llega el nombre. Nunca se usa como nombre el de un servicio (LinkedIn, Slack).

## Página de una persona

El enlace de arriba te lleva al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o **Personas** si venías de la lista de Personas. Es igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestra relación ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que tenga o haya editado más recientemente, empezando por los más nuevos. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: otros lugares donde hablas con esa persona. **Slack** la abre en Slack o abre el hilo más reciente que tengas con ella en Slack.
- **Personas** y **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo incluye su propia dirección en CC. También se unen si alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas pocas líneas al principio de la página de una persona que recogen lo que se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es ambigua, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza a su fuente: los mensajes de un mismo día comparten una fecha y muestran su número. Al abrirlos, aparecen juntos.

**Editar** te permite escribirlo a tu manera. Si hay novedades, The Machine muestra una **Actualización sugerida** con **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, solo las líneas relacionadas con Trabajo o Personal de esa tarea. Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Las etiquetas de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En una reunión aparecen las personas que asistieron, cada una una sola vez. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que hayan compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como chat, desde la cronología, Buscar, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y demás.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente abierto y **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece grande arriba y cada mensaje, en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se pliegan en una línea. Toca uno para abrirlo. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas para abrirlos o descargarlos.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que toques se resalta brevemente.

En la bandeja de entrada, si la pantalla es ancha, la información de la conversación se abre junto a ella. En el móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar tareas completadas** para las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil en Graph abren su propia página. Al volver, regresarás a la conversación y a la información que hayas abierto.

Los grupos, canales o correos dirigidos a varias personas muestran su propio nombre arriba (los canales de Slack aparecen como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto si está disponible. La información de la conversación incluye a las personas que han escrito, empezando por las más recientes, y después al resto de miembros que aparecen en el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma manera. Si la pantalla es ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para moverte entre conversaciones. Si no puedes responder, una línea abajo te indica el motivo.

En un [canal de Slack o un mensaje directo de grupo](slack.md#what-it-can-send), escribe en el campo para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. El mensaje aparece abajo cuando pulsas **Enviar**.

Tus mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Otras aplicaciones no muestran estas marcas.

En la bandeja de entrada con vista en paralelo, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en una ventana aparte, **Información de la conversación** sigue apareciendo en su menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre para mostrar o Graph conoce el nombre, se muestra ese nombre.

Haz clic en el nombre o la foto del remitente encima de un mensaje de chat, en un nombre de la cabecera de un correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si tiene perfil, se abre en Graph. Vuelve para seguir leyendo donde lo dejaste.

Si no tiene perfil, al hacer clic en el nombre se abre un menú con su dirección o número, si están disponibles. **Mensaje** abre una conversación individual existente desde la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Si pulsas Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a «Cargando…» y **Reintentar** si no se puede acceder a ella.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona con el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con los mensajes más recientes abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir abajo.

En el móvil, un mensaje se abre en una pantalla aparte. Toca la flecha atrás de la esquina superior izquierda o usa el botón de volver del móvil para regresar a la lista donde estabas.

La respuesta a un correo tiene el aspecto de la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparece en el texto. El icono que aparece antes de los nombres cambia entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo permanece arriba y tu foto aparece al lado. Los nombres aparecen en una sola línea. Haz clic para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta, con **Deshacer** disponible durante unos segundos.

En el móvil o después de **Abrir en ventana emergente**, la flecha atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta de correo. En el móvil, la cámara que aparece a su lado hace una foto. En un chat, deja sitio mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. En los demás chats solo se envía texto. Cada archivo aparece encima del campo, con una × para quitarlo.

WhatsApp permite un archivo por mensaje y lo que escribas aparece debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos, pero tienes que añadir algo de texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa la chispa (**Crea un borrador por mí**) para obtener un borrador que puedes modificar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y demás) y **Enviar más tarde**. Si no puedes responder a un mensaje, también aparecen **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece marcada con una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está allí. Abre el mismo mensaje. El botón Atrás del navegador vuelve a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, el botón Atrás vuelve a la misma conversación y conserva el punto por el que ibas leyendo.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y tu mensaje aparece abajo. Elige **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si no se envía, aparece **No enviado**. Pulsa **Reintentar** para volver a intentarlo. La respuesta enviada permanece en la conversación aunque la aplicación aún no se haya sincronizado.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Un recordatorio la devuelve a **Esperando a otros**. Cuando tu Machine necesita leer qué efecto tuvo la respuesta, la tarea indica que se envió y que está comprobando qué queda pendiente.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Si no se ha podido guardar la respuesta después de cambiar de conversación, aparece un aviso indicando que no se ha enviado. Abre la conversación original para encontrar el borrador.

La respuesta enviada aparece en Actividad como cualquier otro mensaje que envíes. Si se guarda **Enviar más tarde** o un reenvío, pero no se puede poner en cola, queda pendiente en una tarea para que lo envíes desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que hayan compartido tus compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges una opción (**Editar**), esa elección tiene prioridad. Si no, tus familiares y amigos, y quienes son familiares o amigos tuyos (una esposa, un padre), aparecen como Personal, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, arriba de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir ese perfil en vez de crear otro. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se añade a su perfil.

## Editar a alguien

**Editar**, arriba de su página, te permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es un contacto de Trabajo o Personal. El campo **Notas** sirve para recordar lo que quieras. Las notas se conservan al fusionar perfiles. **Guardar** aplica los cambios y **Cancelar** los descarta.

En el ordenador, si un nombre largo no cabe en la cabecera de edición, termina en puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfono y correo dejan espacio para el botón de quitar.

En **Contacto**, el enlace de LinkedIn muestra el nombre público de su perfil, si está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también después de **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y ajusta el zoom con el control deslizante, la rueda del ratón o pellizcando, hasta que quepa toda la foto. Las fotos grandes del móvil se reducen automáticamente y se orientan correctamente. **Guardar** muestra la nueva foto en todas partes al momento. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página pregunta si se trata de la misma persona y, en la parte superior de Personas, aparece cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las combina, con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no quedan casos por revisar.

Nunca se propone que alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para asociar a alguien de otro dominio, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone la coincidencia si también tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de alguien de una reunión creada a partir de un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se combina una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre tampoco se combinan automáticamente: aparecen como una pregunta.

**Fusionar todo** combina de una vez todos los pares de la lista, excepto los que hayas marcado como **No es la misma**. **Deshacer** los separa de nuevo si lo pulsas justo después.

Para unir a dos personas por tu cuenta, abre una y luego elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada aparece el motivo debajo de **Fusionada desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminará a esa persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, mensajes solo entre los dos y notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. No se puede deshacer.

## Correo devuelto

Si se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y cualquier otra dirección suya aparece primero. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que se ha devuelto. Si es la única, la hoja de envío te avisa, pero puedes enviar el correo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a esa dirección.

Si un filtro oculta un informe de entrega, el correo sigue contando como devuelto. El informe no aparece en la bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón en dos direcciones y una se ha devuelto, el seguimiento usa su dirección válida y el hilo de correo correspondiente.
Aunque Personas no vincule esas direcciones, [al volver a enviar puede aparecer qué dirección usar](follow-ups.md).

## Cargo y foto

Las personas con una dirección de empresa obtienen un cargo, una foto, LinkedIn y ciudad, consultados igual que los [datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo obtiene su nombre y el dominio de la empresa. Para encontrar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también detiene la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparativos para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentra a alguien, su página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también los consulta. La descripción solo aparece si la persona no tiene una biografía propia.

Tus conexiones incluyen más datos de los que ya conocen: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare si el servicio tiene una. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas llegan a través de la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya están en Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto del perfil de una persona que no tenga foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, una copia pequeña de la foto de trabajo se incluye en la ficha compartida de la persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, también los alias, siempre son tuyos y nunca corresponden a alguien de Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

En Sobre ti aparecen tus direcciones y su procedencia. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, debajo de **Para ti**, con solo las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o cliente no basta. También hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. ¿Hay un error? **Editar** en su página lo corrige, o toca **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe de alguien

Los datos sobre esa persona aparecen en su página, en **Información conocida**. En Aprendizaje se guardan los datos generales. **Añadir** te permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo modifica ahí mismo.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla ahí mismo desde **⋯**: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas. **Mostrar más** enseña el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un pequeño punto junto a su nombre en la lista de Personas y el aviso **4 personas actualizadas hoy** las muestra en la parte superior. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa entidad. En un proyecto, **Encárgate de esto** lo convierte en un objetivo que tu Machine intentará cumplir (consulta [Objetivos](dashboard.md)).
