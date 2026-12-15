---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8a3b40c9b8cc4b79
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) se cuenta para su organización, no como una persona, incluso después de escribirle.

## Página de una persona

Usa **‹ Bandeja de entrada** para volver a la conversación desde la que abriste la página. Si no, **‹ Personas** te lleva a la lista de personas. El mismo enlace aparece en el ordenador y en el móvil.

La página empieza con su foto, nombre, cargo, organización y localidad, y una línea sobre cómo tienes contacto con esa persona ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparecen:

- **Contacto**: sus teléfonos y direcciones de correo. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, con el origen del dato (Google contacts, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **Network** (en **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En el móvil, el botón para invitar aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que haya creado o editado más recientemente, del más nuevo al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros sitios donde hablas con esa persona. **Slack** la abre en Slack o abre el hilo más reciente que tengas con ella.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si se trata de una dirección de trabajo y aparece en copia su dirección personal. También se vinculan si alguien con quien tienes un chat reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, y quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es vaga, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

Pulsa **Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve esa tarea.

La preparación de reuniones usa este resumen, pero solo las líneas de la categoría de esa tarea, Trabajo o Personal. El resumen se queda en tu Machine; tu equipo no lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de lo más reciente a lo más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen sus participantes, una sola vez cada persona. Las reuniones con notas o una transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros. Cada elemento indica quién lo ha compartido. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como chat, desde la cronología, la búsqueda, la bandeja de entrada o una tarea. El cuadro para escribir aparece abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otras aplicaciones similares.

Un correo al que puedes responder se abre en su hilo, con el último mensaje desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** ya rellenados.

El asunto de un hilo de correo aparece en grande arriba y cada mensaje, en una tarjeta. El más reciente aparece en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver los campos De, Para y Cc, y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que pulses se resalta brevemente.

En la bandeja de entrada, si la pantalla es ancha, la información de la conversación se abre junto a ella. En el móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones, con sus dominios.

Las entradas con un perfil de Graph abren su propia página. El botón para volver te devuelve a la conversación y a la información que hayas abierto.

Los grupos, canales y correos enviados a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto si está disponible. La información de la conversación enumera primero a las personas que han escrito, empezando por la más reciente, y después al resto de miembros que indique el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. Si la pantalla es ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, una línea en la parte inferior explica por qué.

En un [canal de Slack o mensaje directo grupal](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. El mensaje aparece abajo cuando pulsas **Enviar**.

Los mensajes de WhatsApp muestran [marcas de verificación junto a la hora](whatsapp.md#what-it-reads) cuando se conoce su estado. Las demás aplicaciones no muestran estas marcas.

En la bandeja de entrada con paneles lado a lado, el hilo del correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en su propia ventana, encontrarás **Información de la conversación** en su menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre visible o Graph conoce el nombre, se muestra ese nombre.

Haz clic en el nombre o la foto del remitente encima de un mensaje de chat, en un nombre de la cabecera de un correo o de **Información de la conversación**, o en una mención con @ que The Machine reconozca. Si tiene un perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no tiene perfil, el nombre abre un menú con su dirección o número, si está disponible. **Mensaje** abre una conversación individual existente desde la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida con el mensaje Cargando… y la opción **Reintentar** si no se puede conectar.

El aspecto de un chat es similar al de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona, el icono de la aplicación, su nombre y, debajo, la aplicación. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón circular de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, cada mensaje se abre en una pantalla aparte. Toca la flecha para volver, arriba a la izquierda, o usa el botón para volver del móvil para regresar a la lista donde la dejaste.

Responder a un correo tiene un aspecto similar a Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparecerá en el texto. El icono que aparece antes de los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca su × para quitarlo. La firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En el ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo permanece arriba y tu foto aparece junto a la respuesta. Los nombres se muestran en una sola línea. Haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en una ventana a pantalla completa.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que escribiste como borrador. El icono de la papelera lo descarta, con la opción **Deshacer** durante unos segundos.

En el móvil, o después de pulsar **Abrir en ventana emergente**, la flecha para volver te devuelve al hilo y guarda como borrador, al final, lo que hayas escrito. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o Intercom, o en la parte superior de una respuesta de correo. En el móvil, la cámara que aparece al lado permite sacar una foto. En un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp, Intercom y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo.

WhatsApp permite un archivo por mensaje y el texto que escribas aparece debajo. En los correos y las respuestas de Intercom puedes adjuntar hasta cinco archivos, pero tienes que incluir texto.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con la ×.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes cambiar. No se envía nada hasta que pulses enviar. El menú **⋮** de la esquina superior derecha contiene **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también contiene **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está en ella. Se abrirá allí el mismo mensaje. El botón para volver del navegador te devuelve a la página desde la que abriste la conversación.

Si abres el perfil de una persona desde esa conversación, al volver regresarás a la misma conversación y conservarás el punto de lectura.

Después de pulsar enviar, la conversación permanece abierta y tu mensaje aparece enseguida abajo. Elige **Cancelar** junto a **Esperando para enviar** para [detener el envío](inbox.md#open-and-reply). Si el envío falla, aparece **No enviado**. Pulsa **Reintentar** para volver a intentarlo. La respuesta enviada permanece en la conversación cuando la abras más adelante, incluso antes de que la aplicación la sincronice.

Si cierras la ventana sin enviar, el texto se conserva para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede configurar **Enviar más tarde** o el reenvío, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según el tipo que aparece en su página. Se aplica primero la opción que hayas elegido (**Editar**). Si no has elegido ninguna, tu familia y amigos, y las personas que sean tu familia o tus amigos (tu esposa o tu padre, por ejemplo), se consideran contactos personales, escriban desde la dirección que escriban. Tu equipo nunca tiene acceso a tus contactos personales.

## Añadir a alguien

Usa **Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no tengas mensajes con ella. Su primer mensaje se vinculará a su perfil.

## Editar a alguien

La opción **Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, perfil de LinkedIn, teléfonos y correos, la relación que tiene contigo y si es una persona de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar. Las notas se conservan al fusionar perfiles. **Guardar** conserva los cambios y **Cancelar** los descarta.

En el ordenador, si el nombre de la cabecera de edición es demasiado largo, se muestra con puntos suspensivos al final. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfono y correo dejan espacio para el botón de eliminar.

En **Contacto**, el enlace de LinkedIn muestra el nombre público del perfil si está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Tus cambios se conservan aunque se vuelvan a buscar sus datos, y también al usar **Fusionar** y **Deshacer**. Deja un campo vacío para volver a usar el valor encontrado. Si dejas el nombre vacío, se recupera el que aparece en sus mensajes.

Para cambiar la foto, haz clic en ella y elige **Subir una imagen**, selecciona una de las imágenes encontradas para esa persona o elige **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para ajustar el zoom hasta que quepa toda la imagen. Las fotos grandes del móvil se reducen automáticamente y se giran para que queden del derecho. **Guardar** actualiza la foto en todas partes al momento. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, en sus páginas se pregunta si son la misma persona y, en la parte superior de Personas, se indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, con todos sus mensajes, notas, relaciones y proyectos. **No es la misma** las mantiene separadas para siempre. Tu respuesta aparece un momento en el par y después este desaparece de la lista. La lista desaparece cuando no queda nada por revisar.

Nunca se sugiere que una persona con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example, sea la misma. Solo tú puedes asignarle una relación.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se sugieren direcciones de distintos dominios cuando hay algún otro vínculo, como las mismas personas o un proyecto pequeño. Para unir un nombre de pila por sí solo («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere que alguien que use tu nombre en una dirección que no es tuya sea la misma persona. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Cuando solo coincide el nombre de pila en direcciones de distintos dominios, como «Sam» y «Sam Lee», solo se sugiere unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de alguien de una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula a las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente. Se muestran como una pregunta.

**Fusionar todo** fusiona todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, los separa de nuevo.

Para unir a dos personas manualmente, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona resultante se explica el motivo en **Fusionado desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminarán la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos encontrados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre esa persona.

Las tareas en las que participa se conservan, pero sin su nombre. No volverá a añadirse, tampoco al importarla ni mediante una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Mensajes devueltos

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y se muestra primero otra dirección suya, si tiene una. Si se conoce otra dirección, los borradores nuevos nunca se envían a la devuelta. Si es la única, la pantalla de envío te avisa, pero aún puedes enviar el correo.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe, o después de 3 fallos temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, un perfil de LinkedIn y una localidad, que se buscan como [los datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de su empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la búsqueda encuentra a alguien, su página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también usa estos datos, pero solo muestra la descripción cuando la persona no tiene una biografía propia.

La información de tus contactos se completa con datos que ya se han leído: un cargo, un teléfono y una zona horaria de Slack; una biografía y una localidad de X; un titular y una foto de LinkedIn; cargos de Google contacts y Salesflare; y la foto de un contacto de Salesflare, si Salesflare la guarda. Pasa el cursor por encima de la línea que aparece debajo de su nombre para ver de dónde procede la información.

Outlook añade fotos de tus compañeros de empresa y contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas llegan a través de la sincronización de WhatsApp y la conexión a chats de Telegram: hasta 50 búsquedas al día por servicio, solo para personas que ya estén en Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar los cumpleaños de Facebook, se añade la foto de perfil de las personas que no tienen una, si la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Las fotos de Google contacts, WhatsApp, Telegram o Facebook, y las fotos que hayas cambiado o quitado, nunca se comparten.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en la página de esa persona, en **Para ti**, con solo las palabras que indican la relación, como un cargo. No basta con que alguien diga que es tu contable o cliente: también hace falta información tuya, como tus propios mensajes o reuniones con esa persona. No tienes que confirmar nada. ¿Está mal? **Editar** en su página lo corrige. También puedes usar **⋯** en su línea de **Cambios recientes**. The Machine aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. Aprendizaje contiene los datos generales. **Añadir** permite guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, enumera lo que tu Machine ha cambiado o aprendido: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea es incorrecta, el menú **⋯** permite corregirla directamente: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas. **Mostrar más** muestra el resto.

Una persona cuyos datos haya actualizado tu Machine hoy aparece con un punto en la lista de Personas, y el aviso **Hoy se han actualizado 4 personas** en la parte superior de la lista indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.
