---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: edd8dfe2d33fc455
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; los contactos anteriores, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparecen:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con el origen del dato (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tienes con esa persona en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, lo **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de alguien se vinculan automáticamente cuando está claro que son de la misma persona, por ejemplo, un correo de trabajo con su dirección personal en copia. También se vinculan si alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todas las personas implicadas. The Machine lo reescribe cuando hay novedades, solo para personas con las que estás realmente en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite; si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha y muestran cuántos hay; se abren juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones también usa el resumen, pero solo las líneas de la parte correspondiente a esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Las páginas de personas y organizaciones tienen una cronología, en orden de más reciente a más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran un origen cada vez. **Mostrar más** carga entradas anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra el resto. En cada reunión se indica quién asistió, sin repetir a nadie. Las que tienen notas o una transcripción muestran **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros de equipo y cada elemento indica quién lo compartió; **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat directamente desde la cronología, Buscar, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones.

Si puedes responder a un correo, se abre el hilo con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece arriba en grande y cada mensaje, en una tarjeta; el más reciente aparece arriba en pantalla. Los mensajes anteriores se pliegan en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje; haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o correo, como en WhatsApp, para abrir **Información de la conversación**: con quién es, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (usa **Mostrar completadas** para ver las terminadas), las fotos, los archivos y los enlaces incluidos en sus mensajes, sus personas y todas las organizaciones que Graph les atribuye, con sus dominios.

Cada elemento abre su propia página. Al volver, regresarás a Información de la conversación, justo donde la dejaste, y luego a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

En un grupo, un canal o un correo dirigido a varias personas, arriba aparece el grupo con su propio nombre (un canal de Slack aparece como #nombre), no el nombre ni la foto de quien escribió el último mensaje. Los grupos de Telegram muestran allí su propia foto. En su información aparecen primero, de más recientes a más antiguos, todos los que han escrito en él y, después, el resto de sus miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto del remitente o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado; usa las flechas arriba y abajo para cambiar de conversación. Las conversaciones a las que no puedes responder desde aquí también se abren para que las leas, con una línea abajo que explica por qué. Por ejemplo, una publicación tuya en un canal de Slack, ya que desde aquí las respuestas se envían a una sola persona.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla; los mensajes más recientes están abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para empezar otra línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

En el móvil, cada mensaje se abre en su propia pantalla. Toca la flecha de volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde lo dejaste.

Las respuestas a correos tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor aparecerá en el texto. El icono que aparece delante de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo permanece arriba y tu foto aparece al lado de la respuesta. Los destinatarios aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar, y tiene las opciones **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta y puedes **Deshacer** durante unos segundos.

En el móvil o después de usar **Abrir en ventana emergente**, la flecha de volver regresa al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; en los demás chats solo se envía texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo de un hilo de correo para enviárselo a otra persona. Se envía como un correo nuevo, fuera del hilo, con el mensaje y sus archivos adjuntos debajo de tu texto. Toca la × de un archivo adjunto para quitarlo.

Pulsa el icono de destellos (**Crea un borrador por mí**) para generar un borrador que puedes modificar. No se envía nada hasta que pulses el botón de envío. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros de equipo no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Se usa la opción que elijas (**Editar**). Si no eliges ninguna, tu familia y tus amigos, y las personas que son de tu familia o tus amigos (tu mujer, tu padre), aparecen como Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Usa **Nueva persona**, arriba en Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** conserva los cambios y **Cancelar** los descarta.

Los cambios que hagas se conservan aunque se vuelvan a consultar sus datos, así como al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una de las fotos encontradas para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala dentro del círculo para moverla y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para alejarla hasta que se vea entera. Las fotos grandes del móvil se reducen y se giran automáticamente para que queden del derecho. **Guardar** muestra la foto nueva en todas partes. Se queda en tu Machine.

## Fusionar dos personas

Cuando dos personas podrían ser la misma, su página pregunta si lo son y, arriba en Personas, se indica cuántos posibles duplicados hay. **Revisar** las abre bajo **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no queda nada que revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a la de una persona conocida, como acme-corp.example frente a acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a alguien de otro dominio, porque cualquiera puede escribirlo. Solo se propone unir dos direcciones de dominios distintos si hay otro vínculo entre ellas, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el número de teléfono o el perfil de LinkedIn.

Nunca se propone unir a alguien que usa tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de alguien de una reunión creada desde un chat, o si la dirección es de alguien a quien ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, excepto los que marcaste como **No es la misma**. Pulsa **Deshacer** justo después para volver a separarlos todos.

Para unir dos personas por tu cuenta, abre una de sus páginas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada, **Unida desde** indica el motivo y **Deshacer** permite separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**; después, pulsa **Eliminar**. Se eliminarán esa persona y los datos que tu Machine conoce sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo rechazado

Si se rechaza un correo que has enviado a alguien, su dirección muestra **Rechazado** junto con la fecha, y se usa primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la rechazada. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo de todos modos.

Se considera que un correo se ha rechazado cuando el servidor de correo indica que la dirección no existe o tras 3 fallos temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribirte desde esa dirección o cuando se consigue enviar un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa pueden tener un cargo, una foto, LinkedIn y una ciudad consultados como los [datos de una organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de su empresa. Para obtener una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivarlo en **Ajustes**, dentro de Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también detiene la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentran esos datos, la página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también los consulta, pero solo usa la descripción cuando no tiene una propia.

La información de tus contactos se completa con lo que ya se ha consultado: un cargo, teléfono y zona horaria de Slack; una descripción y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare cuando Salesflare la guarda. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede cada dato.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 al día de cada servicio, solo para personas que ya están en tu Graph. No se envía nada a esas personas. Al importar los cumpleaños de Facebook, se añade la foto de perfil de las personas que no tienen foto cuando guardas la importación ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de una persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos y nunca pertenecen a alguien de tu Graph. Si te buscas a ti o añades a alguien con una de tus direcciones, se abre **Sobre ti** y las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Puedes cambiarlas en **Ajustes**, dentro de Cuenta. Para enviar tu contacto a un compañero de equipo o a un amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, con solo las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hacen falta indicios de tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. ¿Hay algún error? **Editar** en su página lo corrige, o puedes usar **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**; los datos generales se guardan en Aprendizaje. Usa **Añadir** para agregar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, que aparece plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona: un rol, dónde trabaja, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea muestra la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea es incorrecta, usa **⋯** para corregirla directamente: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista Personas y, arriba, **4 personas actualizadas hoy** indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.
