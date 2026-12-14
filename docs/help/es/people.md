---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4cfd598a41c54a87
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que escribas a esa dirección.

## Página de una persona

Usa **‹ Bandeja de entrada** para volver a la conversación desde la que abriste la página. Si no, **‹ Personas** te lleva a la lista de personas. El mismo enlace aparece tanto en un ordenador como en un móvil.

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestro contacto («Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct.»). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; para los contactos más antiguos, aparece la fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **Network** (debajo de **Contigo**): si no se encuentra ninguna Machine, **Invitar a The Machine** te permite preparar una invitación. En un móvil, el botón de invitación aparece debajo del estado.
- **Documentos**: los archivos de Google Docs y Word que tiene o que editó por última vez, del más reciente al más antiguo. Consulta [Documentos](docs.md#on-people-and-projects).
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tenéis allí.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo tiene su dirección personal en copia. También si alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si vuelve a aparecer, toca **¿Algo va mal?** en la parte inferior de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: lo que se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes un contacto real, y comprueba cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha con el número de mensajes, y se abren juntos.

Pulsa **Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve el resumen.

La preparación de reuniones usa este resumen, pero solo las líneas relacionadas con el lado de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de lo más reciente a lo más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Las opciones de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra el resto. En cada reunión aparecen sus asistentes, una sola vez por persona. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat directamente desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otras aplicaciones similares.

Si puedes responder a un correo, se abre el hilo con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje aparece en una tarjeta, con el más reciente en la parte superior de la pantalla. Los mensajes anteriores se pliegan en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. Si el hilo es largo, se muestran el primer y el último mensaje; haz clic en **más mensajes** para ver el resto. Toca **para …** debajo de un remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En pantallas táctiles, solo el control que pulses se resalta brevemente.

En la bandeja de entrada, en una pantalla ancha, la información de la conversación se abre junto a ella. En un móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (pulsa **Mostrar completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil en Graph abren su propia página. Al volver, regresas a la conversación y a la información que hayas abierto.

Los grupos, canales y correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. La información de la conversación incluye a las personas que han escrito, empezando por la más reciente, y luego al resto de integrantes que indica el servicio, en orden alfabético. Cada mensaje muestra la foto o las iniciales de quien lo ha enviado.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma forma. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, abajo aparece el motivo.

En un [canal de Slack o un mensaje directo de grupo](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. Tu mensaje aparece abajo al pulsar **Enviar**.

Cuando se conoce el estado de tus mensajes de WhatsApp, aparecen [marcas de verificación junto a la hora](whatsapp.md#what-it-reads). Las otras aplicaciones no muestran estas marcas.

En la bandeja de entrada en vista dividida, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio suficiente para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en una ventana propia, la opción **Información de la conversación** sigue apareciendo en el menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a la @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre para mostrar o aparece un nombre conocido en Graph, se muestra ese nombre.

Haz clic en el nombre o la foto de quien ha enviado un mensaje de chat, en un nombre de la cabecera de un correo o de **Información de la conversación**, o en una mención con @ que reconozca The Machine. Si tiene un perfil, se abre en Graph. Vuelve para seguir leyendo donde lo dejaste.

Si no tiene perfil, el nombre abre un menú con su dirección o número, cuando esté disponible. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera opción. Pulsa Esc para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto con Cargando… y la opción **Reintentar** si no se puede acceder.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con el mensaje más reciente abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para crear una línea nueva. En un móvil, Intro crea una línea nueva y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En un móvil, los mensajes se abren en una pantalla aparte. Toca la flecha de volver de la parte superior izquierda o usa el botón Atrás del móvil para volver a la lista donde la dejaste.

Responder a un correo funciona como en Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor se coloca en el texto. El icono que aparece antes de los nombres cambia entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca la × para quitarlo. Tu firma y el correo citado, ocultos tras **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo aún visible encima y tu foto a su lado. Los nombres aparecen en una sola línea: haz clic para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que muestra la respuesta en toda la ventana.

Pulsa Ctrl+Enter o ⌘Enter para enviar. Esc cierra la tarjeta y guarda lo que hayas escrito como borrador. El icono de la papelera lo descarta, con la opción **Deshacer** durante unos segundos.

En un móvil o después de pulsar **Abrir en ventana emergente**, la flecha de volver te lleva al hilo y guarda lo que hayas escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En un móvil, la cámara que aparece al lado hace una foto. En un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite enviar un archivo por mensaje y lo que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se enviará como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo de tu texto. Pulsa la × de un archivo adjunto para quitarlo.

Pulsa el icono de destellos (**Crea un borrador por mí**) para crear un borrador que puedes editar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con el icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está ahí. Se abre el mismo mensaje. El botón Atrás del navegador te devuelve a la página desde la que abriste la conversación.

Si abres el perfil de alguien desde esa conversación, Atrás te devuelve a la misma conversación y conserva el punto de lectura.

Al pulsar enviar, la conversación permanece abierta y tu mensaje aparece abajo de inmediato. Elige **Cancelar** junto a **Esperando para enviar** para [detener el envío](inbox.md#open-and-reply). Si no se puede enviar, aparece **No enviado**: pulsa **Reintentar** para intentarlo de nuevo. Una respuesta enviada permanece en la conversación cuando vuelves a abrirla, incluso antes de que la aplicación se sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede configurar **Enviar más tarde** o reenviar un mensaje, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran las personas según el tipo que aparece en su página. La opción que elijas (**Editar**) tiene prioridad. Si no eliges ninguna, tu familia y tus amigos, y quienes sean familia o amigos tuyos (tu mujer, tu padre), se consideran contactos personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** arriba en Personas o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página de la persona nueva.

La persona que añadas se queda en tu Graph, aunque todavía no haya mensajes. Su primer mensaje se vincula a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, perfil de LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar perfiles. **Guardar** aplica los cambios y **Cancelar** los descarta.

En un ordenador, si un nombre largo no cabe en la cabecera de edición, termina en puntos suspensivos. Pasa el cursor por encima o consulta el campo **Nombre** para verlo completo.

Los campos de edición ocupan todo el ancho del contenido de la página. Las filas de teléfono y correo dejan espacio para el botón de quitar.

En **Contacto**, el enlace de LinkedIn muestra su nombre público cuando está disponible. Si no, aparece **perfil de LinkedIn**. Ambos abren el perfil guardado.

Los cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una foto que se haya encontrado para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o pellizca para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se giran para que queden del derecho. **Guardar** muestra la nueva foto en todas partes al momento. Se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, su página te pregunta si lo son y, en la parte superior de Personas, aparece el número de posibles duplicados. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, junto con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja y luego la quita de la lista. La lista desaparece cuando no queda nada por resolver.

Nunca se propone fusionar a alguien que use una dirección parecida a una que ya conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para unir a dos personas de dominios diferentes, porque cualquiera puede escribirlo. Solo se ofrecen dos direcciones de distintos dominios cuando hay otro vínculo, como las mismas personas en común o un proyecto pequeño. Si solo coincide el nombre de pila («Sam» y «Sam Lee»), también hace falta que coincida la empresa, el teléfono o el perfil de LinkedIn.

Nunca se propone fusionar a alguien que use tu nombre en una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila y los dominios son distintos, como «Sam» y «Sam Lee», solo se proponen para fusionar si coincide el número de teléfono o el perfil de LinkedIn.

Si solo coincide el nombre de pila con alguien de una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, te preguntamos. The Machine nunca abre un enlace para averiguarlo.

Nunca se une una dirección compartida, como info@ o una lista de correo, a las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparte un nombre no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, se separan todas de nuevo.

Para unir dos personas por tu cuenta, abre una de ellas, pulsa **⋯**, elige **Misma persona que…** y selecciona la otra. En la página de la persona fusionada, **Unida desde** explica el motivo y ofrece **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminará a la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo intercambiáis vosotros y notas sobre esa persona.

Las tareas que la incluyen se mantienen, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y otra dirección suya pasa a ocupar el primer lugar. Si se conoce otra dirección, los borradores nuevos nunca se envían a la devuelta. Si es la única, la hoja de envío te avisa y puedes enviar el correo igualmente.

Un correo cuenta como devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece si la persona vuelve a escribir desde esa dirección o si se consigue enviar un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les busca el cargo, la foto, el perfil de LinkedIn y la ciudad, como se hace con los [datos de organizaciones](organization-data.md). En una Machine alojada, la búsqueda solo usa su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección del trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando encuentra información, la página también muestra su biografía, desde cuándo ocupa el cargo actual y los dos cargos anteriores. La preparación de reuniones también la consulta; solo usa la biografía si la persona no tiene una propia.

Tus contactos se completan con la información que ya tienen otras fuentes: el cargo, el teléfono y la zona horaria de Slack; una biografía y una ubicación de X; un titular y una foto de LinkedIn; los cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare tiene una. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se añaden mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya están en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar los cumpleaños de Facebook, se añade la foto del perfil de las personas que no tienen una cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto del trabajo junto con la ficha de una persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en su página, debajo de **Para ti**, junto con las palabras que muestran esa relación, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿Hay algún error? Pulsa **Editar** en su página o **⋯** en la línea correspondiente de **Cambios recientes**. La Machine aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, debajo de **Datos conocidos**. Aprendizaje contiene los datos generales. Pulsa **Añadir** para guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: una relación, dónde trabajan, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, pulsa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; pulsa **Mostrar más** para ver el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un pequeño punto junto a su nombre en la lista de Personas, y **4 personas actualizadas hoy** indica sus nombres en la parte superior de la lista. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.
