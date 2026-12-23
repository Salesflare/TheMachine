---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 04d108ab276957d6
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Busca un nombre o describe a quién buscas, por ejemplo, *abogados en Londres*: consulta [Buscar](graph.md#search).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta para su organización, no como persona, incluso después de que le escribas.

Una persona aparece en la lista cuando llega su nombre. Un chat cuyo remitente aún no tiene nombre permanece en **Bandeja de entrada** y se añade a **Personas** cuando llega el nombre. Nunca se usa como suyo el nombre de un servicio (LinkedIn, Slack).

## Página de una persona

El enlace de la parte superior te lleva al lugar desde el que abriste la página: **Bandeja de entrada**, **Tareas** o **Calendario**, o **Personas** si venías de la lista de Personas. Es igual en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días». Si es más antiguo, aparece la fecha; pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. También aparece su **Cumpleaños**, junto con su origen (contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y tu familia o tu Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que tenga o haya editado por última vez, ordenados del más reciente al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: otros lugares donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengáis allí.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo de trabajo con su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada con el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, abre **Ayuda** y luego **Informar de un error**.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: lo que se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algún asunto con esa persona, por ejemplo, si hay una nueva fecha límite o se retira una petición.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza al lugar del que procede: los mensajes de un mismo día comparten fecha y muestran su número, y se abren juntos.

**Editar** te permite redactarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejar que lo redacte.

La preparación de reuniones usa el resumen, pero solo las líneas del tipo de tarea correspondiente, Trabajo o Personal. Se queda en tu Machine. Tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los chips de la parte superior muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Si tiene notas o transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, con el nombre de quién lo compartió en cada elemento. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat, tanto si vienes de la cronología como de Buscar, de la bandeja de entrada o de una tarea. El cuadro para escribir aparece abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios.

Si puedes responder a un correo, se abre el hilo con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece destacado arriba y cada mensaje, en una tarjeta. El más reciente aparece en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: toca uno para abrirlo. Los que no hayas leído permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo de un remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que pulsas se resalta brevemente.

En la bandeja de entrada, si la pantalla es ancha, la información de la conversación aparece junto a ella. En el móvil, se abre en una pantalla propia. Desplázate hacia abajo para ver las secciones posteriores.

La información de la conversación muestra con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (con **Mostrar completadas** para las que ya se han terminado), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil de Graph abren su propia página. Al volver, regresarás a la conversación y a la información que hayas abierto.

En un grupo, canal o correo dirigido a varias personas, arriba aparece su propio nombre (un canal de Slack como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. La información de la conversación incluye primero a las personas a las que se ha visto escribir, de más recientes a más antiguas; después, al resto de miembros que muestra el servicio, por nombre. Cada mensaje incluye la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla de la misma manera. Si la pantalla es ancha, la lista se queda a la izquierda y la conversación se abre al lado. Las flechas arriba y abajo te permiten cambiar de conversación. Si no puedes responder, abajo aparece el motivo.

En un [canal de Slack o mensaje directo de grupo](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta del hilo con **×** para volver al canal. Tu mensaje aparecerá abajo al pulsar **Enviar**.

Cuando se conoce el estado de tus mensajes de WhatsApp, aparecen [marcas de verificación junto a la hora](whatsapp.md#what-it-reads). Las demás aplicaciones no muestran estas marcas.

En la bandeja de entrada con paneles en paralelo, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en una ventana propia, **Información de la conversación** sigue estando en su menú.

Si el único nombre procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre visible o hay un nombre conocido en Graph, se sigue mostrando ese nombre.

Haz clic en el nombre o la foto de quien envió un mensaje de chat, en un nombre de la cabecera de un correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si tiene perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no tiene perfil, el nombre abre un menú con su dirección o número, si está disponible. **Mensaje** abre una conversación individual que ya exista desde la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Si pulsas Intro o la barra espaciadora sobre el nombre, se selecciona la primera acción. Pulsa Esc para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a «Cargando…» y, si no se puede acceder a ella, aparece **Reintentar**.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y, debajo, la aplicación. La conversación ocupa la pantalla y el mensaje más reciente aparece abajo. Desplázate hacia arriba para ver los mensajes anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, un mensaje se abre en una pantalla propia. Toca la flecha atrás de la parte superior izquierda o usa el botón Atrás del móvil para volver a la lista donde la dejaste.

Las respuestas de correo tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparecerá en el texto. El icono que aparece antes de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección, o toca su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo encima y tu foto al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite alternar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta y permite **Deshacer** durante unos segundos.

En el móvil, o después de **Abrir en ventana emergente**, la flecha atrás te lleva al hilo y guarda al final lo que has escrito como borrador. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de la respuesta a un correo. En el móvil, puedes usar la cámara de al lado para hacer una foto. En un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece sobre el cuadro con una × para quitarlo.

WhatsApp permite enviar un archivo por mensaje, y el texto que escribas aparecerá debajo. En un correo o una respuesta de Intercom puedes adjuntar hasta cinco archivos, pero debes incluir texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no como parte del hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con su ×.

Pulsa la chispa (**Crea un borrador por mí**) para generar un borrador que puedes editar. No se envía nada hasta que pulses el botón de envío. El menú **⋮** de la parte superior derecha incluye **Información de la conversación**, **Abrir en** la aplicación correspondiente (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, allí también aparecen **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con el icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también incluye **Abrir en la bandeja de entrada** si la conversación está allí. Así se abre el mismo mensaje en la bandeja de entrada. El botón Atrás del navegador te lleva a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, al volver regresarás a la misma conversación y conservarás la posición de lectura.

Al pulsar el botón, aparece **Enviando…** de inmediato. La conversación permanece abierta y tu mensaje aparece abajo. Selecciona **Cancelar**, junto a **Esperando para enviar**, para [detener el envío](inbox.md#open-and-reply). Si falla el envío, aparece **No enviado**. Pulsa **Reintentar** para intentarlo de nuevo. La respuesta enviada permanece en la conversación incluso antes de que se sincronice en la propia aplicación.

Si abres la conversación desde una [tarea](cards.md), la respuesta enviada cuenta para esa tarea. Un recordatorio la devuelve a **Esperando a otros**. Cuando tu Machine necesite leer lo que ha hecho la respuesta, la tarea indicará que se ha enviado y que está comprobando qué queda por hacer.

Si cierras la ventana sin enviar, el texto se guardará para la próxima vez. Si no se ha podido guardar una respuesta después de cambiar de conversación, aparecerá un aviso indicando que no se ha enviado. Abre la conversación original para encontrar el borrador.

Una respuesta enviada aparece en Actividad, como cualquier mensaje que envíes. Si se ha guardado un mensaje con **Enviar más tarde** o un reenvío, pero no se ha podido poner en cola, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran las personas según el tipo que aparece en su página. Si eliges una opción (**Editar**), prevalece sobre las demás. Si no, tu familia y tus amigos, y las personas que son familia o amigas tuyas (tu mujer, tu padre), se consideran Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir esa página. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje se le asociará.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** conserva los cambios. **Cancelar** los descarta.

En el ordenador, si el nombre es demasiado largo para la cabecera de edición, termina con puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo entero.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfono y correo dejan espacio para el botón de eliminar.

En **Contacto**, el enlace de LinkedIn muestra el nombre de usuario público si está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan cuando se vuelven a consultar sus datos y también al usar **Fusionar** y **Deshacer**. Si dejas un campo vacío, se vuelve a usar el valor consultado. Si dejas vacío el nombre, vuelve a aparecer el de sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una de las fotos encontradas para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o un gesto de pellizco para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se giran para que queden del derecho. **Guardar** actualiza la foto en todas partes de inmediato. Se queda en tu Machine.

## Fusionar dos personas

Cuando dos personas podrían ser la misma, en su página se pregunta si lo son y, en la parte superior de Personas, se indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, junto con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. La respuesta aparece un momento en el par, que luego desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribir cualquier nombre. Solo se proponen dos direcciones de dominios distintos cuando hay algún otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se proponen como la misma persona si también coincide el número de teléfono o el perfil de LinkedIn.

Si solo coincide el nombre de pila en una reunión creada desde un chat, o si la dirección es de alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal con solo un nombre en común no se vinculan automáticamente. Se muestran como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, se vuelven a separar todos.

Para unir a dos personas por tu cuenta, abre una de ellas, pulsa **⋯**, elige **Misma persona que…** y selecciona la otra. En la página de la persona fusionada aparece el motivo en **Fusionada desde**, junto con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminará a esa persona y lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes solo entre vosotros y las notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra antes otra dirección suya. Los nuevos borradores no se envían a esa dirección si se conoce otra. Si es la única, la ventana de envío te avisa, pero puedes enviar el correo de todas formas.

Un correo cuenta como devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales a lo largo de una semana. El estado se borra cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

Si un filtro oculta un informe de entrega, el correo devuelto sigue contando. El informe no aparece en la bandeja de entrada ni crea una tarea o envía una notificación.

Si has escrito a la misma persona desde el mismo buzón usando dos direcciones y una se devuelve, el mensaje de seguimiento usa su dirección válida y el hilo correspondiente.
Aunque Personas no vincule esas direcciones, [al reenviar se puede mostrar qué dirección usar](follow-ups.md).

## Cargo y foto

A las personas con una dirección de empresa se les buscan el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que se consultan los [datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad, con **Buscar contactos de trabajo**.

Así también se detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Esta opción también detiene la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentra información, la página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación también usa estos datos. Solo muestra la descripción si la persona no tiene una biografía propia.

Tus conexiones se completan con la información que ya han leído: el cargo, el teléfono y la zona horaria de Slack; la biografía y la ubicación de X; el titular y la foto de LinkedIn; los cargos de los contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si la guarda. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión de chats de Telegram: se pueden consultar hasta 50 personas al día en cada servicio, y solo si ya están en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de las personas que no tengan una cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el registro compartido de una persona. No se incluyen fotos de contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos y nunca pertenecen a alguien de tu Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti**. Al importar contactos, se omite tu propio registro.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviarle tu propio contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las funciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que muestran la relación, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No se espera a que lo confirmes. ¿Hay algún error? **Editar** en su página lo corrige. También puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. La Machine aprende de tus cambios.

También puedes encontrar personas así en las búsquedas y los chats. Por ejemplo, pregunta: «¿Qué me ha pedido mi contable?». Consulta [Hacer una pregunta](keyboard.md#ask-a-question).

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. El aprendizaje conserva los datos generales. Pulsa **Añadir** para guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia en el momento.
- **No es sobre esta persona** vuelve a convertirlo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: una función, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde su **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas. **Mostrar más** muestra las demás.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas. En la parte superior de la lista, **4 personas actualizadas hoy** indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre ella. En un proyecto, **Encárgate de esto** lo convierte en un objetivo que tu Machine intentará alcanzar (consulta [Objetivos](dashboard.md)).
