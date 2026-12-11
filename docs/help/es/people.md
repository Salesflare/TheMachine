---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1e0a27f5153e6248
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión el mar, 27 oct"). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; el contacto más antiguo aparece con una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparecen:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo del trabajo con su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se pudo cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, toca **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, y quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

**Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a darle el control.

La preparación de reuniones utiliza este resumen, pero solo las líneas del tipo de tarea correspondiente (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las entradas anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, de la más cercana a la más lejana; **Mostrar todos los próximos** muestra el resto. En cada reunión aparece quién asistió, con cada persona una sola vez. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo** encima de la cronología añade lo que han compartido tus compañeros, indicando quién compartió cada elemento; **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Los chats a los que puedes responder se abren como el chat en sí, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios.

Los correos a los que puedes responder se abren como un hilo, con el más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje en una tarjeta; el más reciente aparece arriba de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje; haz clic en **más mensajes** para ver el resto. Toca **para…** debajo de un remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o el espacio vacío en el encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que pulses se resalta brevemente.

En la bandeja de entrada, en una pantalla grande, la información de la conversación se abre junto a la conversación. En un móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es la conversación, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar hechas** para las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Cada elemento abre su propia página. El botón Atrás vuelve a la información de la conversación en el punto donde la dejaste y, después, a la conversación. También puedes abrir a un remitente desde su nombre en un hilo de correo. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, canal o correo enviado a varias personas, arriba aparece su nombre (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto si está disponible. La información de la conversación enumera a las personas que han escrito, empezando por la más reciente, y después a los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma forma. En una pantalla grande, la lista permanece a la izquierda y la conversación se abre al lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, una línea en la parte inferior explica el motivo.

En un [canal de Slack o mensaje directo grupal](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta al hilo con **×** para volver al canal. Tu mensaje aparece abajo después de pulsar **Enviar**.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre para mostrar o Graph ya conoce el nombre, se muestra ese nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a Cargando… y, si no se puede acceder a ella, aparece **Reintentar**.

Los chats tienen el aspecto de una app de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la app, su nombre y la app debajo. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En un móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats permanecen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En un móvil, un mensaje se abre en una pantalla aparte. Toca la flecha atrás de la esquina superior izquierda o usa el botón Atrás del móvil para volver a la lista, al punto donde la dejaste.

Las respuestas de correo tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor aparecerá en el texto. El icono que aparece antes de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca su × para quitarlo. Tu firma y el correo citado, que aparece detrás de **•••**, quedan debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje; el hilo sigue apareciendo arriba y tu foto aparece al lado. Los nombres aparecen en una sola línea: haz clic para cambiar Para, Cc y Cco.

El menú del principio permite alternar entre Responder, Responder a todos y Reenviar, y contiene **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta y permite **Deshacer** durante unos segundos.

En un móvil, o después de **Abrir en ventana emergente**, la flecha atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En un móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite enviar un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviarlo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con su ×.

Pulsa el icono de destellos (**Crea un borrador por mí**) para crear un borrador que puedes editar. No se envía nada hasta que pulses enviar. El menú **⋮** de la parte superior derecha incluye **Información de la conversación**, **Abrir en** la app (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece junto a una i rodeada por un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está allí. Se abre el mismo mensaje. El botón Atrás del navegador te devuelve a la página desde la que abriste la conversación.

Después de pulsar enviar, la conversación permanece abierta y tu mensaje aparece enseguida abajo a la derecha, con el estado "Enviando…" hasta que se envíe. Si no se envía, aparece **No enviado**: pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando la vuelves a abrir, antes de que la app lo sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad, como cualquier otro mensaje que envíes. Si no se puede configurar **Enviar más tarde** o un reenvío, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si has elegido uno tú (**Editar**), esa opción tiene prioridad. Si no, tu familia y amigos, y las personas que son tu familia o tus amigos (tu esposa, tu padre), se clasifican como Personal, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, aparecerá primero para que puedas abrir ese registro. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su página.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar cualquier cosa que quieras recordar; las notas se conservan al fusionar personas. **Guardar** aplica los cambios; **Cancelar** los deja como estaban.

Los cambios que hagas se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si vacías el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para colocarla en el círculo y ajusta el zoom con el control deslizante, la rueda del ratón o un gesto de pinza, hasta que quepa toda la imagen. Las fotos grandes del móvil se reducen automáticamente y se colocan en la orientación correcta. **Guardar** muestra la foto nueva en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página pregunta si lo son y, en la parte superior de Personas, aparece cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par, y después este desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se sugiere que alguien con una dirección que solo se parece a una que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Además, solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a personas de dos dominios distintos, porque cualquiera puede escribirlo. Solo se sugiere que dos direcciones de dominios distintos pertenecen a la misma persona si hay otro dato que las vincule, como las mismas personas o un proyecto pequeño. Para vincular solo por el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere que alguien con tu mismo nombre y una dirección que no es tuya sea la misma persona. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se sugiere que son la misma persona cuando tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada a partir de un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o la de una lista de correo, nunca se vincula con las personas que escriben desde ella. Un contacto de trabajo ajeno a tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. **Deshacer** los separa a todos de nuevo, si lo haces justo después.

Para unir dos personas manualmente, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona unida se indica el motivo debajo de **Fusionada desde**, con **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a esa persona y todo lo que tu Machine sabe sobre ella: su registro, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo rechazado

Cuando se rechaza un correo que has enviado a alguien, su dirección aparece como **Rechazado** junto con la fecha, y otra de sus direcciones pasa a ocupar el primer lugar. Si se conoce otra dirección, los borradores nuevos nunca se envían a la rechazada. Si es la única que tiene, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Una dirección se considera rechazada cuando el servidor de correo indica que no existe o tras 3 fallos temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les busca el cargo, la foto, LinkedIn y la ciudad, igual que los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Para revisar tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la búsqueda encuentra información, la página también muestra su descripción, desde cuándo ocupa su cargo actual y sus dos cargos anteriores. La preparación de reuniones también consulta esta información, pero solo muestra la descripción si la persona no tiene una biografía propia.

La información de tus contactos se completa con datos que ya han consultado otros servicios: cargo, teléfono y zona horaria de Slack; biografía y ubicación de X; titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare tiene una. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya estén en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto del perfil de una persona que no tenga foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto del trabajo junto con el registro de la persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos y nunca se consideran otra persona en Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propio registro.

Sobre ti muestra tus direcciones y el origen de cada una; cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las funciones que tu Machine detecta en tus mensajes aparecen en su página, bajo **Para ti**, junto con las palabras que indican la relación, como un cargo. Decir que alguien es tu contable o tu cliente no basta: también hacen falta datos tuyos, como tus propios mensajes o reuniones con esa persona. No tienes que esperar a que te lo pregunte. ¿No es correcto? **Editar** en su página lo corrige, o bien usa **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de los cambios que haces.

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, bajo **Datos conocidos**; en Aprendizaje se guardan los datos generales. **Añadir** permite añadir otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo directamente.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ese elemento: una función, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen; toca el origen para leer el mensaje.

Si una línea es incorrecta, usa **⋯** para corregirla directamente: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas y, en la parte superior, **Hoy se han actualizado 4 personas**. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre ese elemento.
