---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f1dbdf63ed6cd41e
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como la organización, no como una persona, incluso después de que escribas a esa dirección.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días", y el contacto anterior, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparece lo siguiente:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. También aparece aquí su **Cumpleaños**, junto con su procedencia (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: otros lugares donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, lo **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo de trabajo con su dirección personal en copia. También ocurre cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí, y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y comprueba cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición retirada.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha y muestran su número; tócalos para abrirlos.

**Editar** para expresarlo a tu manera. Si hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarlo en sus manos.

La preparación de reuniones también usa este resumen, pero solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen sus participantes, una vez cada persona. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros de equipo, e indica quién compartió cada elemento; **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el propio chat, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones similares.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

El asunto del hilo aparece en grande arriba y cada mensaje se muestra en una tarjeta, con el más reciente en la parte superior de la pantalla. Los mensajes anteriores se pliegan en una línea: toca uno para abrirlo. Los mensajes sin leer permanecen abiertos. En un hilo largo aparecen el primer y el último mensaje; haz clic en **más mensajes** para ver los demás. Toca **para…** debajo de quien lo envió para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas para abrirlos o descargarlos.

Toca la parte superior de un chat o correo, como en WhatsApp, para abrir **Información de la conversación**: con quién es, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), las fotos, los archivos y los enlaces de sus mensajes, sus personas y todas las organizaciones que Graph asocia con ellas, junto con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a Información de la conversación donde lo dejaste y, después, a la conversación. También puedes abrir a una persona haciendo clic en su nombre en un hilo de correo. Las personas que Graph aún no conoce aparecen sin enlace.

En los grupos, canales y correos dirigidos a varias personas, arriba aparece el grupo con su propio nombre (un canal de Slack aparece como #nombre), no el nombre ni la foto de quien escribió el último mensaje. Los grupos de Telegram muestran su propia foto. En la información del grupo aparecen primero, de más recientes a más antiguas, todas las personas que han escrito en él, seguidas por el resto de sus miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto de quien lo envió o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado; las flechas arriba y abajo te permiten cambiar de conversación. Las conversaciones a las que no puedes responder desde aquí también se abren para que las leas, con una nota abajo que explica por qué. Por ejemplo, tus propias publicaciones en un canal de Slack, ya que desde aquí solo puedes responder a una persona.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con los mensajes más recientes abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, los mensajes se abren en una pantalla propia. Toca la flecha de volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde la dejaste.

Las respuestas a correos tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir, con el cursor en el campo de texto. El icono que aparece antes de los nombres alterna entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o la × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo todavía arriba y tu foto al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite alternar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que muestra la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta, con la opción **Deshacer** durante unos segundos.

En el móvil, o después de **Abrir en ventana emergente**, la flecha de volver regresa al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp solo permite un archivo por mensaje y el texto que escribas aparecerá debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con la ×.

Pulsa la chispa (**Crea un borrador por mí**) para generar un borrador que puedes modificar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros de equipo no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran las personas según el Tipo indicado en su página. Prevalece la opción que eliges tú (**Editar**). Si no eliges ninguna, tu familia y tus amistades, así como quienes son familia o amigos tuyos (tu mujer, tu padre), aparecen como Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona** en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir esa página. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula con ella.

## Editar a alguien

**Editar**, en la parte superior de su página, te permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** aplica los cambios; **Cancelar** deja todo como estaba.

Los cambios que hagas se conservan, incluso cuando se vuelvan a consultar sus datos y al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si vacías el nombre, se recupera el de sus mensajes.

Para cambiar su foto, haz clic en ella: elige **Subir una imagen**, selecciona una de las fotos encontradas para esa persona o pulsa **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se giran en la dirección correcta. **Guardar** muestra la nueva foto en todas partes. Se queda en tu Machine.

## Fusionar a dos personas

Si es posible que dos personas sean la misma, en su página se pregunta si lo son, y en la parte superior de Personas aparece cuántos posibles duplicados hay. **Revisar** los muestra en **¿Misma persona?**. **Fusionar** los une, con todos sus mensajes, notas, roles y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta aparece un momento junto al par y, después, este desaparece de la lista. La lista desaparece cuando no queda nada que preguntar.

Nunca se propone como la misma persona a alguien cuya dirección solo se parece a una que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay algún otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no es tuya. En su lugar, añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila y las direcciones son de dominios distintos, como "Sam" y "Sam Lee", solo se proponen si tienen el mismo número de teléfono o el mismo perfil de LinkedIn.

Si solo coincide el nombre de pila con alguien de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, excepto los que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, los separa de nuevo.

Para unir a dos personas por tu cuenta, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada aparece el motivo en **Fusionada a partir de**, con la opción **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminarán esa persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo os conciernen a los dos y notas sobre ella.

Las tareas relacionadas se conservan, pero se quita su nombre. No volverá a añadirse, tampoco al importar datos ni al crear una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y las demás direcciones suyas aparecen primero. Los borradores nuevos no se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les buscan el cargo, la foto, LinkedIn y la ciudad, como se explica en [datos de organizaciones](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentran esos datos, en su página también aparecen su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también los consulta, pero solo muestra la descripción si no tiene una propia.

Tus conexiones se completan con datos que ya se habían consultado: cargos, teléfonos y zonas horarias de Slack; descripciones y ubicaciones de X; titulares y fotos de LinkedIn; cargos de Contactos de Google y Salesflare; y fotos de contactos de Salesflare cuando el propio servicio las tiene. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de empresa y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día en cada aplicación, solo para personas que ya estén en Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de las personas que no tienen foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el registro compartido de la persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos tus alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti** y se omite tu propia fila al importar datos.

En Sobre ti aparecen tus direcciones y su procedencia. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu propio contacto a un compañero de equipo o a un amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que muestran el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta que haya indicios por tu parte, como tus mensajes o reuniones con esa persona. No hace falta que confirmes nada. ¿No es correcto? **Editar** en su página lo corrige; también puedes usar **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Información conocida**; en **Aprendizaje** se guardan los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo modifica directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona: un rol, dónde trabaja, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea no es correcta, el menú **⋯** permite corregirla directamente: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su ubicación anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Las personas cuyos datos haya actualizado hoy tu Machine aparecen con un pequeño punto en la lista Personas, y **4 personas actualizadas hoy** aparece en la parte superior de la lista con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea** en el menú **⋯** de una persona, organización o proyecto crea una tarea sobre esa persona.
