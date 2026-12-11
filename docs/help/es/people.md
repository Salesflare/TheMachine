---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 6302a1ab5a791381
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** la añade. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto anterior, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con el lugar del que procede (Google Contacts, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si pertenece a tu familia o Fleet, con **Ver en Fleet**.
- **También en**: otros lugares donde habláis. **Slack** lo abre en Slack o muestra el hilo más reciente que tenéis allí.
- **Personas** y **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si se trata de un correo de trabajo y su dirección personal está en copia. También ocurre si alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si una página muestra **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas en la parte superior de la página de una persona: qué se decidió, pidió, planificó o prometió, y quiénes participaron. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea primero. Normalmente, una vez al día; en unas horas si cambia algún asunto relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es vaga, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha y muestran cuántos hay. Ábrelos todos a la vez.

**Editar** para escribirlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, pero solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo no la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En una reunión aparecen las personas que asistieron, una vez cada una. Si tiene notas o transcripción, muestra **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros; cada elemento indica quién lo ha compartido. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedas responder se abre como chat desde la cronología, Search, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones similares.

Un correo al que puedas responder se abre como hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje, en una tarjeta. El más reciente queda en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo de quien envía el mensaje para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío en el encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que pulsas se resalta brevemente.

En la bandeja de entrada, si la pantalla es ancha, Información de la conversación se abre junto a la conversación. En un móvil, se abre en una pantalla independiente. Desplázate hacia abajo para ver las secciones posteriores.

Información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil de Graph abren su propia página. Atrás te devuelve a la conversación y a la información que habías abierto.

Los grupos, canales y correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. Información de la conversación muestra las personas a las que se ha visto escribir, empezando por las más recientes, y después los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envía.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla del mismo modo. Si la pantalla es ancha, la lista permanece a la izquierda y la conversación se abre a su lado. Las flechas arriba y abajo te permiten cambiar de conversación. Si no puedes responder, una línea al final explica el motivo.

En un [canal de Slack o un mensaje directo de grupo](slack.md#what-it-can-send), escribe en el campo para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. Tu mensaje aparece abajo cuando pulsas **Enviar**.

Tus mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Las demás aplicaciones no muestran estas marcas.

En la bandeja de entrada dividida, el hilo de correo y la respuesta aparecen en el centro del panel de conversación. Si hay espacio suficiente para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Una conversación abierta en su propia ventana sigue teniendo **Información de la conversación** en el menú.

Si el único nombre procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre visible o Graph ya conoce el nombre, se muestra ese nombre.

Haz clic en el nombre o la foto de quien envía un mensaje de chat, en un nombre del encabezado de un correo o de **Información de la conversación**, o en una mención con @ que reconozca The Machine. Si tiene perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no tiene perfil, el nombre abre un menú con su dirección o número, si están disponibles. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Esc para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a «Cargando…» y, si no se puede acceder, **Reintentar**.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y el mensaje más reciente queda abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para empezar una nueva línea. En un móvil, Intro añade una nueva línea y el teclado solo se abre al tocar el campo.

Los chats permanecen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir abajo.

En un móvil, un mensaje se abre en una pantalla independiente. Toca la flecha hacia atrás, arriba a la izquierda, o usa el botón Atrás del móvil para volver a la lista donde estabas.

La respuesta a un correo tiene el aspecto de la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparece en el texto. El icono que aparece antes de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo encima y tu foto al lado. Los nombres aparecen en una sola línea. Haz clic en ella para cambiar Para, Cc y Cco.

El menú inicial permite alternar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Enter o ⌘Enter para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta, con la opción **Deshacer** durante unos segundos.

En un móvil, o después de **Abrir en ventana emergente**, la flecha hacia atrás te devuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En un móvil, la cámara que aparece al lado permite hacer una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo. En los demás chats solo se envía texto. Cada archivo aparece encima del campo, con una × para quitarlo. WhatsApp permite un archivo por mensaje y lo que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con su ×.

Pulsa la estrella (**Crea un borrador por mí**) para obtener un borrador que puedes modificar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. En un mensaje al que no puedas responder, también aparecen **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con un icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está en tu bandeja de entrada. Se abre allí el mismo mensaje. El botón Atrás del navegador te devuelve a la página desde la que abriste la conversación.

Después de pulsar Enviar, la conversación permanece abierta y tu mensaje aparece enseguida abajo a la derecha, con «Enviando…» hasta que se envía. Si no se envía, aparece **No enviado**. Pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando la abres más tarde, antes de que la aplicación lo sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier otro mensaje que envíes. Si no se puede programar **Enviar más tarde** o preparar un reenvío, queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, el que aparece en su página. La opción que elijas (**Editar**) tiene prioridad. De lo contrario, tu familia y tus amigos, y tus familiares o amigos (tu mujer, tu padre), son contactos personales, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en Graph, el formulario te lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar el nombre, el cargo, la organización, la ubicación, LinkedIn, los teléfonos y los correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** aplica los cambios y **Cancelar** deja todo como estaba.

Tus cambios se conservan cuando se vuelven a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar la foto, haz clic en ella: **Subir una imagen**, elige una encontrada para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o un gesto de pellizco para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se giran en la dirección correcta. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página pregunta si son la misma persona y la parte superior de Personas indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no queda nada por preguntar.

Nunca se ofrece como la misma persona a alguien cuya dirección solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir personas de dos dominios distintos, ya que cualquiera puede escribirlo. Solo se ofrecen dos direcciones de dominios diferentes si hay algún otro vínculo entre ellas, como las mismas personas o un proyecto pequeño. Para unir solo por el nombre de pila («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el número de teléfono o el perfil de LinkedIn.

Nunca se ofrece a alguien que use tu mismo nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se ofrecen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se une a las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** fusiona todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. **Deshacer** los separa todos de nuevo si lo haces justo después.

Para unir dos personas manualmente, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. La página de la persona fusionada indica el motivo en **Fusionadas desde**, con **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, **Eliminar**. Se elimina a la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo os habéis enviado entre vosotros y notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No volverá a añadirse, tampoco mediante una importación o una tarea de cumpleaños de Facebook que incluya su nombre o dirección. No se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra primero otra dirección suya. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o tras 3 fallos temporales en una semana. Se quita esta indicación cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, consultados como los [datos de una organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Eso también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra sus datos, su página también muestra su texto «Acerca de», desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación también los consulta, pero solo muestra el texto «Acerca de» si no tiene una biografía propia.

Tus contactos se completan con más datos que ya han consultado otras aplicaciones: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Google Contacts y Salesflare; y la foto de un contacto de Salesflare si Salesflare la conserva. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de las personas en WhatsApp y Telegram proceden de la sincronización de WhatsApp y de la conexión de tus chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya están en Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de las personas que no tengan foto al guardarlas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo en la ficha de la persona. Nunca se comparten las fotos de Google Contacts, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tus datos de contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta información de tu lado, como tus propios mensajes o reuniones con esa persona. No espera a que lo confirmes. ¿Es incorrecto? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Lo que sabe**. Aprendizaje guarda los datos generales. **Añadir** permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia en el momento.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona: un rol, dónde trabaja, la relación entre dos personas, un dato o el cambio de un proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde **⋯**: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a su ubicación anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas y la parte superior de la lista indica **4 personas actualizadas hoy**. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.
