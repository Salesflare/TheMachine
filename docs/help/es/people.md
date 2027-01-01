---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e73fb79d8a2d995
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien a la lista. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como organización, no como persona, incluso después de escribirle.

Alguien aparece en la lista cuando llega su nombre. Un chat cuyo remitente aún no tiene nombre se queda en **Bandeja de entrada** y pasa a **Personas** cuando llega el nombre. Nunca se usa como nombre el de un servicio (LinkedIn, Slack).

## Página de una persona

El enlace de la parte superior te lleva de vuelta al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o **Personas** si venías de la lista de Personas. Funciona igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestra relación («Habláis a diario · último contacto ayer · próxima reunión el mar., 27 oct.»). El contacto reciente se muestra como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días». El contacto anterior se muestra con una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparece lo siguiente:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Si tiene más de tres números de teléfono, **Mostrar todo** muestra los demás. Aquí también aparece su **Cumpleaños**, junto con el origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tienes con esa persona, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos y enlaces que os habéis enviado, y los documentos y las notas que son suyos o tratan sobre esa persona, empezando por los más recientes. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengáis allí.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **No va a pasar**, y tareas pendientes que tengáis en común o sobre esa persona; si has pospuesto una, se indica cuándo volverá a aparecer) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si se trata de un correo de trabajo que lleva su propia dirección en copia. También se vinculan si alguien con quien chateas reserva una llamada mediante el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y, después, **Informar de un error**.

## Resumen

Unas pocas líneas al principio de la página de una persona que indican qué se decidió, pidió, planeó o prometió, y quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y comprueba cada línea primero. Suele hacerlo una vez al día, o en unas horas cuando cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha que indica cuántos son y se abren juntos.

Pulsa **Editar** para escribirlo a tu manera. Cuando haya novedades, The Machine mostrará una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve a The Machine.

La preparación de reuniones usa este resumen, pero solo las líneas relacionadas con Trabajo o Personal de esa tarea. Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Las opciones de la parte superior muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que participaron, una sola vez cada una. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que hayan compartido tus compañeros, e indica el autor de cada elemento. **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat en sí, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir en la parte inferior. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otros servicios.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

El asunto de un hilo de correo aparece en grande en la parte superior y cada mensaje aparece en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los que no has leído permanecen abiertos. En los hilos largos se muestran el primer mensaje y el último. Haz clic en **más mensajes** para ver el resto. Toca **para…** debajo de un remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o el espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que toques se resalta brevemente.

En la bandeja de entrada de una pantalla grande, la información de la conversación se abre junto a la conversación. En el móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar hechas** para las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas que tienen un perfil en Graph abren su propia página. Al volver, regresas a la conversación y a cualquier información que hubieras abierto.

Los grupos, canales o correos enviados a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. La información de la conversación muestra primero a las personas a las que se ha visto escribir, empezando por la más reciente, y luego a los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo ha enviado.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla grande, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para moverte entre conversaciones. Si no puedes responder, una línea de la parte inferior explica el motivo.

En un [canal de Slack o un mensaje directo grupal](slack.md#what-it-can-send), escribe en el cuadro para enviar un mensaje a la conversación o selecciona **Responder en el hilo** en un mensaje. Las respuestas a un hilo empiezan en ese mismo hilo. Cierra la respuesta con **×** para volver a la conversación. Al pulsar **Enviar**, tu mensaje aparece abajo o en el hilo correspondiente.

Los mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Otras aplicaciones no muestran estas marcas.

En la bandeja de entrada con paneles en paralelo, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Una conversación abierta en su propia ventana sigue teniendo **Información de la conversación** en el menú.

Si el único nombre disponible es el texto de la dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si el servicio proporciona un nombre para mostrar o Graph tiene un nombre conocido, se muestra ese nombre.

Haz clic en el nombre o la foto de quien ha enviado un mensaje de chat, en un nombre de la cabecera del correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si tiene un perfil, se abre en Graph. Vuelve para seguir leyendo donde lo dejaste.

Si no tiene un perfil, al hacer clic en su nombre se abre un menú con su dirección o número, si está disponible. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no esté en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Si pulsas Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida con «Cargando…» y **Reintentar** si no se puede acceder.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y el mensaje más reciente aparece abajo. Desplázate hacia arriba para ver mensajes anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para empezar una línea nueva. En el móvil, Intro añade una línea nueva y el teclado solo aparece al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, un mensaje se abre en una pantalla aparte. Toca la flecha para volver, arriba a la izquierda, o usa el botón Atrás del móvil para regresar a la lista donde estabas.

La respuesta a un correo tiene el aspecto de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir, con el cursor en el texto. El icono que aparece delante de los nombres cambia entre las tres opciones. Selecciona **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección, o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

Se conservan todas las personas incluidas en el correo, sean cuantas sean. Un correo puede enviarse a un máximo de 500 personas. Si hay más, The Machine te lo indica al enviarlo y no se envía nada.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo sigue encima y tu foto aparece al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar, y contiene **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Enter o ⌘Enter para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta y tienes unos segundos para **Deshacer**.

En el móvil, o después de pulsar **Abrir en ventana emergente**, el asunto y las primeras palabras del correo al que respondes permanecen encima del texto. Tócalos para leer el correo completo. La flecha para volver te lleva al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, selecciona **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta de correo. En el móvil, la cámara de al lado hace una foto. En un chat, deja de mostrarse mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo.

WhatsApp permite enviar un archivo por mensaje y el texto que escribas aparecerá debajo. En un correo o una respuesta de Intercom puedes incluir hasta cinco archivos y tienes que añadir algo de texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el mismo hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa la chispa (**Crea un borrador por mí**) para generar un borrador que puedes editar. Sustituye lo que hayas escrito. **Deshacer** lo recupera. No se envía nada hasta que pulses **Enviar**. El menú **⋮**, arriba a la derecha, incluye **Información de la conversación**, **Abrir en** la aplicación correspondiente (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con el icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está en ella. Abre el mismo mensaje. El botón Atrás del navegador te lleva a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, al volver regresas a la misma conversación y al punto donde la dejaste.

El botón muestra **Enviando…** en cuanto lo pulsas. La conversación permanece abierta y el mensaje aparece abajo. Selecciona **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si el envío falla, aparece **No enviado**. Pulsa **Reintentar** para volver a intentarlo. La respuesta enviada permanece en la conversación, aunque la aplicación todavía no se haya sincronizado.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Un recordatorio la devuelve a **Esperando a otros**. Cuando tu Machine necesita leer qué efecto ha tenido la respuesta, la tarea indica que se ha enviado y que está comprobando qué queda pendiente.

Si cierras la ventana sin enviar el mensaje, se guarda para la próxima vez como borrador de correo, con los destinatarios, el asunto y el campo **De** que hayas cambiado. Si no se pudo guardar una respuesta después de cambiar de conversación, aparecerá un aviso que indica que no se ha enviado. Abre la conversación original para encontrar de nuevo el borrador.

Una respuesta enviada aparece en Actividad como cualquier mensaje que envías. Si se guarda una respuesta para **Enviar más tarde** o un reenvío, pero no se puede poner en cola, se guarda en una tarea para que puedas enviarla desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Se aplica la opción que elijas (**Editar**). Si no eliges ninguna, tu familia y tus amistades, y quienes sean familia o amigos tuyos (tu mujer, tu padre), se consideran contactos personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca verá los contactos personales.

## Añadir a alguien

Selecciona **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Introduce un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añades se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a ella.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tienes con esa persona y si es un contacto de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** conserva los cambios y **Cancelar** los descarta.

En el ordenador, si el nombre es demasiado largo para la cabecera de edición, aparece una elipsis al final. Pasa el cursor por encima o mira el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. **Editar** muestra todos los números de teléfono de su página, cada uno con su origen. Si quitas uno, solo se elimina ese número. Si añades uno, los demás no cambian.

En **Contacto**, el enlace de LinkedIn muestra su identificador público, si está disponible. Si no, aparece **Perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si puedes pulsar un dato para ver de dónde procede, el valor encontrado que borres no volverá a aparecer. Si vacías el nombre, se recuperará el que aparece en sus mensajes.

Para cambiar la foto, haz clic en ella: selecciona **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o un gesto de pellizco para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen y se giran correctamente. **Guardar** muestra la foto nueva en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, en su página se pregunta si lo son y, en la parte superior de Personas, aparece cuántos posibles duplicados hay. **Revisar** los muestra en **¿Misma persona?**. **Fusionar** los combina, incluidos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja y, después, desaparece de la lista. La lista desaparece cuando ya no queda nada que consultar.

Nunca se ofrece como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a alguien de dos dominios, porque cualquiera puede escribirlo. Solo se ofrecen dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Para vincular un nombre de pila («Sam» y «Sam Lee») se necesita algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se ofrece a alguien que usa tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila entre dominios distintos, como «Sam» y «Sam Lee», solo se ofrecen para fusionar cuando tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila en una reunión creada a partir de un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para comprobarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben desde ella. Un contacto de trabajo ajeno a tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** combina de una vez todas las parejas de la lista, excepto las que marcaste como **No es la misma**. **Deshacer** las separa todas de nuevo si lo haces justo después.

Para unir a dos personas, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona unida, **Fusionada desde** indica el motivo. Selecciona **Deshacer** para separarlas de nuevo: cada una recupera los números, las notas y los datos que escribiste en su página antes de unirlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…** y, después, **Eliminar**. Se elimina a esa persona y lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo intercambiasteis entre los dos y notas sobre ella.

Las tareas relacionadas se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la devuelta. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Un correo cuenta como devuelto cuando el servidor de correo indica que la dirección no existe, o después de 3 errores temporales durante una semana. Deja de aparecer como devuelto si esa persona vuelve a escribir desde esa dirección o si se envía correctamente un correo a ella.

Si un filtro oculta un informe de entrega, el correo sigue contando como devuelto. El informe no aparece en la bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón a dos direcciones y una devuelve el correo, el seguimiento usa la dirección que funciona y su hilo de correo.
Aunque Personas no vincule esas direcciones, [al reenviar un correo puede aparecer qué dirección usar](follow-ups.md).

## Ha dejado una organización

Estamos probando esta función, así que puede que aún no la veas. Cuando la respuesta automática de alguien indica que ya no trabaja allí, aparece debajo de su nombre en su página: **Ha dejado Oak Ltd, último día: 12 de diciembre**. Pulsa el aviso para ver de dónde procede y leer la respuesta, o para indicar que **No es correcto**. Si la respuesta indica a quién escribir en su lugar, aparece un enlace a esa persona junto al aviso.

Si vas a enviar un correo a esa dirección, aparece el mismo aviso en la tarea, encima del correo en la pantalla de envío y en una respuesta si la persona dejó la organización después de enviar ese mensaje. Aun así, puedes enviarlo. Cuando la persona te escriba desde una dirección nueva, los borradores nuevos se enviarán a esa dirección. Las conversaciones que ya tengas conservarán la dirección anterior.

Las vacaciones y los permisos no cuentan y nunca crean una tarea. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección.

## Cargo y foto

A las personas con una dirección de empresa se les puede consultar el cargo, la foto, LinkedIn y la ciudad, igual que los [datos de la organización](organization-data.md). En una Machine alojada, solo se consultan su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Ese ajuste también impide consultar el sitio web y buscar en la web antes de una primera reunión (consulta [Prepararte para las reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentran esos datos, la página de la persona también muestra su texto de presentación, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también los consulta. El texto de presentación solo se usa si la persona no tiene una biografía propia.

Tus contactos incluyen más datos que ya han consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare tiene una. Pasa el cursor por la línea debajo del nombre para ver de dónde procede.

## ¿Cómo lo sabes?

Pulsa un dato en la página de alguien: su nombre, cargo, ubicación, cumpleaños o dirección. Para un teléfono, correo o enlace, pulsa la palabra que aparece delante. En un ordenador, una línea debajo indica que se puede pulsar. Una línea indica de dónde procede, quién más lo confirma y cuál era su valor anterior.

**Todas las fuentes** muestra cada valor una sola vez e indica quién lo ha proporcionado. **Leer** abre el mensaje del que se obtuvo. Si dos fuentes no coinciden y no hay forma de determinar cuál es correcta, aparecen las dos con su origen. Pulsa la que sea correcta.

**No es correcto** elimina definitivamente un valor, aunque otra fuente lo repita. Puede aparecer un valor nuevo, pero no un cargo, una organización o una ubicación anteriores. Pulsa **Editar** y, después, **Todas las fuentes** para verlos. **Deshacer** o volver a escribir el dato en **Editar** lo recupera. También funciona en la página de una organización.

La firma de los propios correos de alguien completa su cargo, teléfonos, sitio web, LinkedIn y dirección. The Machine lee hasta 250 firmas al mes, empezando por las personas más cercanas a ti. Cuenta la más reciente, y lo que hayas escrito tú siempre tiene prioridad. Lo que tus compañeros tienen en común, como la dirección de la oficina y el número principal, aparece en la página de su organización.

Outlook añade fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: se consultan hasta 50 perfiles al día en cada servicio, solo de personas que ya están en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el registro compartido de cada persona. No se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas a ti o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para compartir tus propios datos de contacto con un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tienen contigo

Las funciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, solo con las palabras que indican la relación, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿Hay un error? **Editar** en su página lo corrige. También puedes usar **⋯** en su línea de **Cambios recientes**. La Machine aprende de tus cambios.

La búsqueda y el chat también encuentran personas según su relación contigo. Puedes preguntar: «¿Qué me pidió mi contable?». Si todavía no hay nadie con esa relación, la búsqueda te pregunta quién es y guarda aquí tu elección. Consulta [Hacer una pregunta](keyboard.md#ask-a-question).

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**. Aprendizaje contiene los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo modifica directamente.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

Los cambios que hagas se mantienen. Debajo de cada dato aparece su origen. Pulsa **De tus notas** para cambiarlo.

Estamos probando esta función, así que puede que aún no la veas. Salud y alimentación aparecen primero. La forma de escribirle a esa persona tiene su propio grupo, **Al escribirle**. Si dos datos no pueden ser ciertos a la vez, el segundo aparece debajo del primero. Pulsa **Conservar el primero**, **Usar este** o **Los dos son correctos**.

El número de cuenta bancaria aparece en **Contacto**, en **Banco**. Solo se muestran los últimos dígitos y **Copiar** copia el número completo. Para quitar uno incorrecto, selecciona **⋯** y **Quitar**.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ese elemento: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea es incorrecta, puedes corregirla directamente con **⋯**: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas. **Mostrar más** enseña el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas y, en la parte superior, el aviso **4 personas actualizadas hoy** las indica. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto. En un proyecto, **Encárgate de esto** convierte todo el proyecto en un objetivo que tu Machine persigue (consulta [Objetivos](dashboard.md)).
